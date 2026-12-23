#!/usr/bin/env python3
"""Minimal zero-dependency Python client for QuSou Remote MCP (Streamable HTTP).

Free Beta: 1,000 free calls/day/IP — no API key, no Telegram login required.
Endpoint: https://qusou.app/mcp (14 read-only tools)
Docs:     https://qusou.app/developers
"""

from __future__ import annotations

import json
import sys
import urllib.request

MCP_URL = "https://qusou.app/mcp"


def mcp_call(payload: dict) -> dict:
    req = urllib.request.Request(
        MCP_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
    # Handle either plain JSON or SSE "data: {...}" lines
    for line in raw.splitlines():
        if line.startswith("data: "):
            return json.loads(line[6:])
    return json.loads(raw)


def main() -> None:
    query = " ".join(sys.argv[1:]).strip() or "OSINT"
    result = mcp_call(
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "tools/call",
            "params": {
                "name": "search_telegram_posts",
                "arguments": {"query": query, "limit": 5},
            },
        }
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
