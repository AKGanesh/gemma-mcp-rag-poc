from openai import OpenAI
import json
from config import settings
from rag import db as rag_db
from mcp import client as mcp_client

_llm = OpenAI(
    base_url=settings.ollama_base_url,
    api_key=settings.ollama_api_key,
)

def run_agent(prompt: str) -> dict:
    rag_db.seed_if_empty()
    context_docs = rag_db.query(prompt)

    full_prompt = f"""
You are an SRE assistant.

RAG context:
{context_docs}

User Dynatrace email:
{prompt}

1) Understand the alert (problemID, severity, host).
2) Decide if a ServiceNow ticket is needed.
3) If yes, propose a tool call create_snow_ticket(desc, priority).
4) Respond ONLY as strict JSON:
{{
  "reasoning": "short text",
  "tool_call": {{"name": "create_snow_ticket", "args": {{"desc": "...", "priority": "High|Medium|Low"}}}} OR null,
  "final_answer": "short explanation for human"
}}
"""

    resp = _llm.chat.completions.create(
        model=settings.ollama_model,
        messages=[{"role": "user", "content": full_prompt}],
        response_format={"type": "json_object"},
    )

    data = json.loads(resp.choices[0].message.content)

    if data.get("tool_call"):
        data["tool_result"] = mcp_client.call(
            data["tool_call"]["name"],
            data["tool_call"]["args"],
        )

    return data
