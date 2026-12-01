from dataclasses import dataclass

import anyio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
from mcp_types import CallToolResult, TextContent

from brian.protocol.client import Client


@dataclass(frozen=True)
class McpToolClient(Client[str, str]):
    url: str
    tool: str
    argument: str

    @property
    def name(self) -> str:
        return self.tool

    def ask(self, request: str) -> str:
        result = anyio.run(self._call, request)
        texts = [block.text for block in result.content if isinstance(block, TextContent)]
        answer = "\n".join(texts)

        if result.is_error:
            raise RuntimeError(answer)

        return answer

    async def _call(self, request: str) -> CallToolResult:
        async with streamable_http_client(self.url) as streams:
            async with ClientSession(streams[0], streams[1]) as session:
                await session.initialize()
                return await session.call_tool(self.tool, {self.argument: request})
