from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434/v1")
    ollama_api_key: str = os.getenv("OLLAMA_API_KEY", "ollama")
    ollama_model: str = os.getenv("OLLAMA_MODEL", "gemma3:4b")

    mcp_base_url: str = os.getenv("MCP_BASE_URL", "http://127.0.0.1:8001")

    rag_db_path: str = os.getenv("RAG_DB_PATH", "./rag_db")
    embed_model: str = os.getenv("EMBED_MODEL", "all-MiniLM-L6-v2")

settings = Settings()
