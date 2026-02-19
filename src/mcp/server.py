from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="MCP Tool Server")

class ToolCall(BaseModel):
    name: str
    arguments: dict

@app.post("/tools")
async def list_tools():
    return {
        "tools": [
            {
                "name": "create_snow_ticket",
                "description": "Create ServiceNow ticket",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "desc": {"type": "string"},
                        "priority": {"type": "string"}
                    },
                    "required": ["desc", "priority"]
                }
            }
        ]
    }

@app.post("/call_tool")
async def call_tool(call: ToolCall):
    if call.name == "create_snow_ticket":
        return {
            "result": f"Ticket INC{1234 + len(call.arguments)} created: {call.arguments}"
        }
    raise HTTPException(status_code=400, detail="Unknown tool")

# Run with: uvicorn mcp.server:app --port 8001
