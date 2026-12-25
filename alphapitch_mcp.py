#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
alphapitch_mcp.py — Pure Python 3 stdlib stdio bridge for AlphaPitch Remote MCP Server
Forwards JSON-RPC 2.0 MCP messages to https://alphapitch.win/mcp.
Optional env: ALPHAPITCH_API_KEY (Whop Pro / license key)
"""

import json
import os
import sys
import urllib.error
import urllib.request

ENDPOINT = os.environ.get("ALPHAPITCH_MCP_URL", "https://alphapitch.win/mcp").strip()
API_KEY = os.environ.get("ALPHAPITCH_API_KEY", "").strip()


def _write_line(obj_or_str) -> None:
    if isinstance(obj_or_str, str):
        sys.stdout.write(obj_or_str.rstrip("\r\n") + "\n")
    else:
        sys.stdout.write(json.dumps(obj_or_str, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def main() -> None:
    for raw in sys.stdin:
        line = raw.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except Exception:
            _write_line({"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}})
            continue

        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "alphapitch-mcp-py/1.0.0",
        }
        if API_KEY:
            headers["Authorization"] = f"Bearer {API_KEY}"

        req = urllib.request.Request(
            ENDPOINT,
            data=json.dumps(msg).encode("utf-8"),
            headers=headers,
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                if resp.status in (202, 204):
                    continue
                body = resp.read().decode("utf-8", errors="replace").strip()
                if body:
                    _write_line(body)
        except urllib.error.HTTPError as e:
            body = e.read().decode("utf-8", errors="replace").strip()
            if body and body.startswith("{"):
                _write_line(body)
            elif isinstance(msg, dict) and "id" in msg:
                _write_line({"jsonrpc": "2.0", "id": msg.get("id"), "error": {"code": -32603, "message": f"HTTP {e.code}"}})
        except Exception as e:
            if isinstance(msg, dict) and "id" in msg:
                _write_line({"jsonrpc": "2.0", "id": msg.get("id"), "error": {"code": -32603, "message": str(e)}})


if __name__ == "__main__":
    main()
