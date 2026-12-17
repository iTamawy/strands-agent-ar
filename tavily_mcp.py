"""بحث ويب اختياري عبر Tavily (MCP مستضاف — من غير تثبيت محلي).

Optional Tavily web-search tools via Tavily's hosted remote MCP
server (https://mcp.tavily.com/mcp/) over Streamable HTTP — nothing
to install locally, no Node.js, no third-party MCP code on your
machine.

The key is read ONLY from the TAVILY_API_KEY environment variable and
sent as an Authorization header (never in the URL, never in chat,
never hard-coded). If it is not set, make_tavily_client() returns
None and the agent runs with fetch_url only.

Free tier: 1,000 credits/month, no credit card. A basic search costs
1 credit, advanced 2 — prefer basic.

Wire it in agent.py:

    from tavily_mcp import make_tavily_client

    tavily = make_tavily_client()
    tools = [fetch_url] + ([tavily] if tavily else [])
    agent = Agent(model=model, tools=tools, system_prompt=...)
"""

import os

TAVILY_MCP_URL = "https://mcp.tavily.com/mcp/"

try:  # mcp 2.x: headers go on an http_client, not on the transport call
    from mcp.client.streamable_http import (
        create_mcp_http_client,
        streamable_http_client,
    )

    def _transport(api_key):
        return streamable_http_client(
            TAVILY_MCP_URL,
            http_client=create_mcp_http_client(
                headers={"Authorization": f"Bearer {api_key}"}
            ),
        )

except ImportError:  # mcp 1.x: headers is a keyword on the transport call
    from mcp.client.streamable_http import streamablehttp_client

    def _transport(api_key):
        return streamablehttp_client(
            TAVILY_MCP_URL,
            headers={"Authorization": f"Bearer {api_key}"},
        )

from strands.tools.mcp import MCPClient


def make_tavily_client():
    """Return an MCPClient for Tavily, or None if no key is set."""
    api_key = os.environ.get("TAVILY_API_KEY")
    if not api_key:
        return None
    return MCPClient(lambda: _transport(api_key))
