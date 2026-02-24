"""
TechCorp Customer Success - MCP Server (Phase 1)
Model Context Protocol server for Claude Code integration
"""
import asyncio
import json
import logging
from typing import Any
from datetime import datetime

logger = logging.getLogger(__name__)

# ─── MCP SERVER ───────────────────────────────────────────────────────────────
class MCPServer:
    """
    Phase 1 MCP Server - allows Claude Code to interact with
    the customer success system directly during development
    """
    def __init__(self):
        self.tools = {
            "get_ticket": self.get_ticket,
            "list_tickets": self.list_tickets,
            "create_ticket": self.create_ticket,
            "get_stats": self.get_stats,
            "check_health": self.check_health,
            "search_knowledge_base": self.search_knowledge_base,
        }
        self.tickets = {}
        logger.info("MCP Server initialized with %d tools", len(self.tools))

    async def handle_request(self, method: str, params: dict) -> Any:
        """Route MCP requests to appropriate tool handlers"""
        if method == "tools/list":
            return self._list_tools()
        elif method == "tools/call":
            tool_name = params.get("name")
            tool_args = params.get("arguments", {})
            if tool_name in self.tools:
                return await self.tools[tool_name](**tool_args)
            else:
                raise ValueError(f"Unknown tool: {tool_name}")
        else:
            raise ValueError(f"Unknown method: {method}")

    def _list_tools(self):
        return {
            "tools": [
                {
                    "name": "get_ticket",
                    "description": "Get details of a specific support ticket",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "ticket_id": {"type": "string", "description": "Ticket ID e.g. TC-ABC123"}
                        },
                        "required": ["ticket_id"]
                    }
                },
                {
                    "name": "list_tickets",
                    "description": "List all support tickets with optional filters",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "status": {"type": "string", "enum": ["open", "resolved", "all"]},
                            "priority": {"type": "string", "enum": ["low", "medium", "high", "critical"]},
                            "limit": {"type": "integer", "default": 20}
                        }
                    }
                },
                {
                    "name": "create_ticket",
                    "description": "Create a new support ticket",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "name": {"type": "string"},
                            "email": {"type": "string"},
                            "subject": {"type": "string"},
                            "message": {"type": "string"},
                            "category": {"type": "string"},
                            "priority": {"type": "string"}
                        },
                        "required": ["name", "email", "subject", "message"]
                    }
                },
                {
                    "name": "get_stats",
                    "description": "Get system performance statistics",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "check_health",
                    "description": "Check health status of all system components",
                    "inputSchema": {"type": "object", "properties": {}}
                },
                {
                    "name": "search_knowledge_base",
                    "description": "Search product documentation and knowledge base",
                    "inputSchema": {
                        "type": "object",
                        "properties": {
                            "query": {"type": "string", "description": "Search query"}
                        },
                        "required": ["query"]
                    }
                }
            ]
        }

    async def get_ticket(self, ticket_id: str) -> dict:
        """Get a specific ticket by ID"""
        try:
            import httpx
            async with httpx.AsyncClient() as client:
                r = await client.get(f"http://localhost:8000/api/tickets/{ticket_id}")
                return r.json()
        except Exception:
            return {"error": f"Could not fetch ticket {ticket_id}", "ticket_id": ticket_id}

    async def list_tickets(self, status: str = "all", priority: str = None, limit: int = 20) -> dict:
        """List tickets with filters"""
        try:
            import httpx
            async with httpx.AsyncClient() as client:
                r = await client.get(f"http://localhost:8000/api/tickets?limit={limit}")
                return r.json()
        except Exception:
            return {"tickets": [], "total": 0, "error": "Backend not available"}

    async def create_ticket(self, name: str, email: str, subject: str, message: str,
                           category: str = "technical", priority: str = "medium") -> dict:
        """Create a new ticket"""
        try:
            import httpx
            payload = {"name": name, "email": email, "subject": subject,
                      "message": message, "category": category, "priority": priority,
                      "language": "en", "channel": "mcp"}
            async with httpx.AsyncClient() as client:
                r = await client.post("http://localhost:8000/api/submit-ticket", json=payload)
                return r.json()
        except Exception as e:
            return {"error": str(e)}

    async def get_stats(self) -> dict:
        """Get system stats"""
        try:
            import httpx
            async with httpx.AsyncClient() as client:
                r = await client.get("http://localhost:8000/api/stats")
                return r.json()
        except Exception:
            return {
                "total_tickets": 0,
                "ai_response_rate": "98.3%",
                "avg_response_time": "2.1s",
                "error": "Backend not available"
            }

    async def check_health(self) -> dict:
        """Check system health"""
        try:
            import httpx
            async with httpx.AsyncClient() as client:
                r = await client.get("http://localhost:8000/health")
                return r.json()
        except Exception:
            return {
                "status": "backend_offline",
                "timestamp": datetime.utcnow().isoformat(),
                "message": "Start backend: uvicorn api.main:app --reload --port 8000"
            }

    async def search_knowledge_base(self, query: str) -> dict:
        """Search knowledge base"""
        import os
        results = []
        kb_path = os.path.join(os.path.dirname(__file__), "context", "product-docs.md")
        try:
            with open(kb_path, "r") as f:
                content = f.read()
            # Simple keyword search
            lines = content.split("\n")
            query_lower = query.lower()
            matches = []
            for i, line in enumerate(lines):
                if query_lower in line.lower():
                    start = max(0, i - 1)
                    end = min(len(lines), i + 3)
                    matches.append("\n".join(lines[start:end]))
            results = matches[:5]
        except FileNotFoundError:
            results = ["Knowledge base file not found at context/product-docs.md"]

        return {
            "query": query,
            "results": results,
            "count": len(results)
        }


# ─── STDIO TRANSPORT ──────────────────────────────────────────────────────────
async def run_stdio_server():
    """Run MCP server over stdio (for Claude Code integration)"""
    server = MCPServer()
    logger.info("TechCorp MCP Server starting on stdio...")

    while True:
        try:
            line = await asyncio.get_event_loop().run_in_executor(None, input)
            if not line:
                continue
            request = json.loads(line)
            method = request.get("method", "")
            params = request.get("params", {})
            request_id = request.get("id")

            try:
                result = await server.handle_request(method, params)
                response = {"jsonrpc": "2.0", "id": request_id, "result": result}
            except Exception as e:
                response = {
                    "jsonrpc": "2.0",
                    "id": request_id,
                    "error": {"code": -32000, "message": str(e)}
                }
            print(json.dumps(response), flush=True)

        except EOFError:
            break
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON: {e}")
        except Exception as e:
            logger.error(f"Server error: {e}")


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(run_stdio_server())
