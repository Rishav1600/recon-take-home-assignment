
"""Recon MCP Server - expose Recon to Claude Code / Cursor / Claude Desktop.
Tool: recon_check - any AI tool can call this before answering.
Run: python mcp_server/server.py  (stdio)
Config for Claude Desktop: {"mcpServers":{"recon":{"command":"python","args":["mcp_server/server.py"]}}}
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent/"backend"))
try:
    from mcp.server.fastmcp import FastMCP
    from rules import check_guardrails
    mcp=FastMCP("recon")
    @mcp.tool()
    def recon_check(request: str) -> str:
        """Check a user request against Northwind rules. Call before answering release / billing / merge questions."""
        import json; return json.dumps(check_guardrails(request), indent=2)
    if __name__=="__main__": mcp.run()
except ImportError:
    print("Install with: pip install mcp  - then run again. Fallback: backend/rules.py has same logic.")
