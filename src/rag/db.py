import chromadb
from sentence_transformers import SentenceTransformer
from . import seed_docs
from config import settings

_chroma_client = chromadb.PersistentClient(path=settings.rag_db_path)
_collection = _chroma_client.get_or_create_collection("docs")
_embedder = SentenceTransformer(settings.embed_model)

def add_docs(docs):
    embeddings = _embedder.encode(docs).tolist()
    ids = [f"doc_{i}" for i in range(len(docs))]
    _collection.add(embeddings=embeddings, documents=docs, ids=ids)

def seed_if_empty():
    if _collection.count() == 0:
        add_docs(seed_docs.SEED_DOCS)

def query(query_text: str, n: int = 2):
    emb = _embedder.encode([query_text]).tolist()
    res = _collection.query(query_embeddings=emb, n_results=n)
    return res["documents"][0]
