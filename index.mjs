#!/usr/bin/env node
/**
 * alphapitch-mcp — Zero-dependency stdio bridge to the AlphaPitch Remote MCP Server
 * Forwards JSON-RPC 2.0 MCP messages over HTTPS to https://alphapitch.win/mcp.
 * Optional env: ALPHAPITCH_API_KEY (Whop Pro / license key)
 */

import readline from "node:readline";

const ENDPOINT = process.env.ALPHAPITCH_MCP_URL || "https://alphapitch.win/mcp";
const API_KEY = (process.env.ALPHAPITCH_API_KEY || "").trim();

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });

async function forward(rawLine) {
  const line = rawLine.trim();
  if (!line) return;

  let msg;
  try {
    msg = JSON.parse(line);
  } catch {
    process.stdout.write(JSON.stringify({
      jsonrpc: "2.0",
      id: null,
      error: { code: -32700, message: "Parse error" },
    }) + "\n");
    return;
  }

  const headers = {
    "Content-Type": "application/json",
    "Accept": "application/json, text/event-stream",
    "User-Agent": "alphapitch-mcp-stdio/1.0.0",
  };
  if (API_KEY) {
    headers["Authorization"] = `Bearer ${API_KEY}`;
  }

  try {
    const res = await fetch(ENDPOINT, {
      method: "POST",
      headers,
      body: JSON.stringify(msg),
    });
    if (res.status === 202 || res.status === 204) return;
    const text = (await res.text()).trim();
    if (text) {
      process.stdout.write(text + "\n");
    }
  } catch (err) {
    if (msg && Object.prototype.hasOwnProperty.call(msg, "id") && msg.id !== null) {
      process.stdout.write(JSON.stringify({
        jsonrpc: "2.0",
        id: msg.id,
        error: { code: -32603, message: `Upstream AlphaPitch MCP error: ${err.message}` },
      }) + "\n");
    }
  }
}

rl.on("line", (line) => {
  void forward(line);
});
