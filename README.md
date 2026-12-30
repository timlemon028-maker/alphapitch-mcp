# AlphaPitch Quantitative Football Oracle — MCP Server & x402 API

[![M8ven Score](https://m8ven.ai/badge/mcp/timlemon028-maker-alphapitch-mcp-tzt6ww?v=00d86519231e94b173532980e60e8665)](https://m8ven.ai/mcp/timlemon028-maker-alphapitch-mcp-tzt6ww?s=readme)

Give any AI agent (Claude, Cursor, ChatGPT, Antigravity, LangChain, or Polymarket/Kalshi trading bots) real-time **no-vig Dixon-Coles football fair odds**, 86-league empirical benchmarks, 60-day squad importance weights, and 15-second live line divergence telemetry.

- **Remote MCP Endpoint (Zero Install)**: `https://alphapitch.win/mcp` (Streamable HTTP, JSON-RPC 2.0)
- **OpenAPI 3.1 Schema**: `https://alphapitch.win/openapi.json`
- **Agent Discovery Card**: `https://alphapitch.win/.well-known/agent.json`
- **Pro API Key ($1 / 3-Day Trial)**: [Get a Whop Key](https://whop.com/alphaflow-f7c3/alphaflow-pro-live-football-quant-terminal)

---

## Available MCP Tools

| Tool | Tier | Description |
| :--- | :--- | :--- |
| `get_live_and_upcoming_fixtures` | **FREE** | Live & upcoming matches across 86+ leagues with opening & live AH/O/U lines. |
| `get_verified_track_record` | **FREE** | Timestamped public audit summary (ROI, win rate, CLV beat rate, Brier score). |
| `get_settled_backtest_ledger` | **FREE unlimited** | Recent settled pre-match & in-play picks with odds, scores, PnL units & CLV for backtesting. |
| `get_league_goal_profiles` | **FREE** | Empirical Over 2.5%, BTTS%, 1X2 splits, 76–90' late-goal share & corners. |
| `calculate_fair_odds_and_kelly` | **FREE** | Kelly criterion stake sizing, bookmaker vig removal, Dixon-Coles exact scores. |
| `get_match_fair_odds_oracle` | **Historical FREE · Live 30 FREE/day**, then `$0.002` / Key | Match-level Dixon-Coles fair 1X2/O2.5/BTTS odds, top 6 scorelines, 60d squad weights, rolling L10 form & H2H. |
| `scan_live_inplay_poisson_edges` | **3 FREE/day**, then `$0.005` / Key | Real-time remaining-time Poisson vs live Asian Handicap & Over/Under odds. |
| `get_active_pro_alpha_signals` | **`$0.01` / Key** | Active unsettled Pre-Match S/A picks & live In-Play +EV signals. |

---

## 1. Zero-Install Remote MCP (Recommended)

Add the remote URL directly in any Streamable HTTP MCP client:

```json
{
  "mcpServers": {
    "alphapitch": {
      "url": "https://alphapitch.win/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_OPTIONAL_WHOP_KEY"
      }
    }
  }
}
```

*(Omit `headers` to use the unlimited free tools, unlimited completed historical matches, plus 30 free match oracle & 3 free live-edge scans per day.)*

## 2. Claude Desktop / Cursor (`stdio` Bridge via Node.js)

```json
{
  "mcpServers": {
    "alphapitch": {
      "command": "node",
      "args": ["/path/to/alphapitch-mcp/index.mjs"],
      "env": {
        "ALPHAPITCH_API_KEY": "YOUR_OPTIONAL_WHOP_KEY"
      }
    }
  }
}
```

Or with Python 3 (zero third-party dependencies):

```json
{
  "mcpServers": {
    "alphapitch": {
      "command": "python3",
      "args": ["/path/to/alphapitch-mcp/alphapitch_mcp.py"],
      "env": {
        "ALPHAPITCH_API_KEY": "YOUR_OPTIONAL_WHOP_KEY"
      }
    }
  }
}
```

## 3. Direct REST / Quant Bot Example (Bearer Key or HTTP 402 `x402`)

```python
import urllib.request, json

# Free: discover today's fixtures
fixtures = json.loads(urllib.request.urlopen("https://alphapitch.win/api/v1/agent/fixtures?limit=5").read())
fid = fixtures["fixtures"][0]["fixture_id"]

# Metered (5 free/day/IP, then HTTP 402 challenge or Bearer Key)
req = urllib.request.Request(
    f"https://alphapitch.win/api/v1/agent/match/{fid}",
    headers={"Authorization": "Bearer YOUR_WHOP_KEY"},  # optional during free daily quota
)
oracle = json.loads(urllib.request.urlopen(req).read())
print(oracle["dixon_coles"]["fair_1x2"])
```

When a paid endpoint is called without credentials, the API returns standard **`HTTP 402 Payment Required`** (`x402Version: 2`) JSON containing live signal teasers, pricing, Whop Bearer Key checkout URL, and Base Mainnet USDC payment requirements (when enabled on the node).
