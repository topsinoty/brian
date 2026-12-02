import secrets
import time
from dataclasses import dataclass, field
from urllib.parse import urlencode

import httpx2
from mcp.server.auth.provider import (
    AccessToken,
    AuthorizationCode,
    AuthorizationParams,
    IdentityAssertionParams,
    RefreshToken,
    TokenError,
    construct_redirect_uri,
)
from mcp.shared.auth import OAuthClientInformationFull, OAuthToken
from starlette.requests import Request
from starlette.responses import PlainTextResponse, RedirectResponse, Response

from brian.protocol.api.authenticator import Authenticator

GITHUB_AUTHORIZE = "https://github.com/login/oauth/authorize"
GITHUB_TOKEN = "https://github.com/login/oauth/access_token"
GITHUB_USER = "https://api.github.com/user"
CODE_LIFETIME = 300
ACCESS_LIFETIME = 3600


@dataclass(frozen=True)
class GithubAuthorization(Authenticator[str]):
    url: str
    client_id: str
    client_secret: str
    owner: str
    _clients: dict[str, OAuthClientInformationFull] = field(default_factory=dict, init=False, repr=False)
    _signing_in: dict[str, str] = field(default_factory=dict, init=False, repr=False)
    _requests: dict[str, AuthorizationParams] = field(default_factory=dict, init=False, repr=False)
    _codes: dict[str, AuthorizationCode] = field(default_factory=dict, init=False, repr=False)
    _access: dict[str, AccessToken] = field(default_factory=dict, init=False, repr=False)
    _refresh: dict[str, RefreshToken] = field(default_factory=dict, init=False, repr=False)

    async def get_client(self, client_id: str) -> OAuthClientInformationFull | None:
        return self._clients.get(client_id)

    async def register_client(self, client_info: OAuthClientInformationFull) -> None:
        self._clients[client_info.client_id] = client_info

    async def authorize(self, client: OAuthClientInformationFull, params: AuthorizationParams) -> str:
        state = secrets.token_urlsafe(32)
        self._signing_in[state] = client.client_id
        self._requests[state] = params

        query = urlencode(
            {
                "client_id": self.client_id,
                "redirect_uri": f"{self.url}/callback",
                "state": state,
            }
        )
        return f"{GITHUB_AUTHORIZE}?{query}"

    async def callback(self, request: Request) -> Response:
        state = request.query_params.get("state", "")
        code = request.query_params.get("code", "")

        if state not in self._requests or not code:
            return PlainTextResponse("Sign-in expired. Start again from your app.", status_code=400)

        client_id = self._signing_in.pop(state)
        params = self._requests.pop(state)

        login = await self._github_login(code)

        if login != self.owner:
            return PlainTextResponse("This GitHub account may not use this Brian.", status_code=403)

        issued = AuthorizationCode(
            code=secrets.token_urlsafe(32),
            scopes=params.scopes or [],
            expires_at=time.time() + CODE_LIFETIME,
            client_id=client_id,
            code_challenge=params.code_challenge,
            redirect_uri=params.redirect_uri,
            redirect_uri_provided_explicitly=params.redirect_uri_provided_explicitly,
            resource=params.resource,
            subject=self.owner,
        )
        self._codes[issued.code] = issued

        target = construct_redirect_uri(str(params.redirect_uri), code=issued.code, state=params.state)
        return RedirectResponse(target, status_code=302)

    async def load_authorization_code(
        self, client: OAuthClientInformationFull, authorization_code: str
    ) -> AuthorizationCode | None:
        code = self._codes.get(authorization_code)

        if code is None or code.client_id != client.client_id:
            return None

        return code

    async def exchange_authorization_code(
        self, client: OAuthClientInformationFull, authorization_code: AuthorizationCode
    ) -> OAuthToken:
        self._codes.pop(authorization_code.code, None)
        return self._issue(client.client_id, authorization_code.scopes, authorization_code.resource)

    async def load_refresh_token(self, client: OAuthClientInformationFull, refresh_token: str) -> RefreshToken | None:
        token = self._refresh.get(refresh_token)

        if token is None or token.client_id != client.client_id:
            return None

        return token

    async def exchange_refresh_token(
        self, client: OAuthClientInformationFull, refresh_token: RefreshToken, scopes: list[str]
    ) -> OAuthToken:
        self._refresh.pop(refresh_token.token, None)
        granted = scopes or refresh_token.scopes
        return self._issue(client.client_id, granted, refresh_token.resource)

    def authenticate(self, credential: str) -> bool:
        access = self._access.get(credential)

        if access is None:
            return False

        if access.expires_at is not None and access.expires_at < time.time():
            self._access.pop(credential, None)
            return False

        return True

    async def load_access_token(self, token: str) -> AccessToken | None:
        if not self.authenticate(token):
            return None

        return self._access[token]

    async def exchange_identity_assertion(
        self, client: OAuthClientInformationFull, params: IdentityAssertionParams
    ) -> OAuthToken:
        raise TokenError(
            error="unsupported_grant_type",
            error_description="Brian signs in through GitHub, not through identity assertions",
        )

    async def revoke_token(self, token: AccessToken | RefreshToken) -> None:
        self._access.pop(token.token, None)
        self._refresh.pop(token.token, None)

    def _issue(self, client_id: str, scopes: list[str], resource: str | None) -> OAuthToken:
        access = AccessToken(
            token=secrets.token_urlsafe(32),
            client_id=client_id,
            scopes=scopes,
            expires_at=int(time.time()) + ACCESS_LIFETIME,
            resource=resource,
            subject=self.owner,
        )
        refresh = RefreshToken(
            token=secrets.token_urlsafe(32),
            client_id=client_id,
            scopes=scopes,
            resource=resource,
            subject=self.owner,
        )
        self._access[access.token] = access
        self._refresh[refresh.token] = refresh

        return OAuthToken(
            access_token=access.token,
            expires_in=ACCESS_LIFETIME,
            scope=" ".join(scopes),
            refresh_token=refresh.token,
        )

    async def _github_login(self, code: str) -> str:
        exchange = {
            "client_id": self.client_id,
            "client_secret": self.client_secret,
            "code": code,
            "redirect_uri": f"{self.url}/callback",
        }

        async with httpx2.AsyncClient(timeout=30) as http:
            granted = await http.post(GITHUB_TOKEN, data=exchange, headers={"Accept": "application/json"})
            granted.raise_for_status()
            github_token = granted.json().get("access_token", "")

            if not github_token:
                return ""

            user = await http.get(GITHUB_USER, headers={"Authorization": f"Bearer {github_token}"})
            user.raise_for_status()

        return user.json()["login"]
