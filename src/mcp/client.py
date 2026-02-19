import requests
from config import settings

def call(tool_name: str, args: dict) -> str:
    resp = requests.post(
        f"{settings.mcp_base_url}/call_tool",
        json={"name": tool_name, "arguments": args},
        timeout=10,
    )
    resp.raise_for_status()
    return resp.json()["result"]
