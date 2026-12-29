# rag_core.py
from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

CHROMA_PATH = Path(__file__).resolve().parent / "chroma_data"
client = chromadb.PersistentClient(path=str(CHROMA_PATH))
collection = client.get_or_create_collection(
    name="course_notes",
    configuration={"hnsw": {"space": "cosine"}},
)

model = SentenceTransformer("intfloat/multilingual-e5-large-instruct")

MECHANISM_TASK = (
    "Retrieve course notes passages that define a concept, state a formula or rule, "
    "or explain how a mechanism works. Prefer definitions and operational explanations "
    "over historical or biographical context."
)

def retrieve(question: str, task: str = MECHANISM_TASK, k: int = 8):
    q = f"Instruct: {task}\nQuery: {question}"
    qe = model.encode([q], normalize_embeddings=True).tolist()
    r = collection.query(
        query_embeddings=qe,
        n_results=k,
        include=["documents", "distances"],
    )
    return list(zip(r["documents"][0], r["distances"][0]))

