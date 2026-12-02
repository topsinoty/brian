from dataclasses import dataclass
from urllib.parse import urlparse

import uvicorn
from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

from brian.protocol.api.server import Server


@dataclass(frozen=True)
class McpServer(Server):
    server: MCPServer
    url: str
    host: str
    port: int

    def serve(self) -> None:
        public_host = urlparse(self.url).netloc
        security = TransportSecuritySettings(allowed_hosts=[public_host])
        app = self.server.streamable_http_app(host=self.host, transport_security=security)
        config = uvicorn.Config(app, host=self.host, port=self.port, timeout_graceful_shutdown=5)
        uvicorn.Server(config).run()
