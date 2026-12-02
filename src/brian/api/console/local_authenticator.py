from dataclasses import dataclass

from brian.protocol.api.authenticator import Authenticator


@dataclass(frozen=True)
class LocalAuthenticator(Authenticator[str]):
    user: str

    def authenticate(self, credential: str) -> bool:
        return credential == self.user
