import re, unicodedata, logging
from pathlib import Path
from langchain_text_splitters import CharacterTextSplitter
import chromadb
from sentence_transformers import SentenceTransformer

def clean(markdown: str, source: str) -> str:
    markdown = unicodedata.normalize("NFC", markdown)              # hygiene
    leaked = len(re.findall(r"<\|[^|]*\|>", markdown))
    if leaked:
        logging.warning(f"{source}: {leaked} leaked region tokens")
    markdown = re.sub(r"<\|[^|]*\|>", "", markdown)                # Marker leak
    markdown = re.sub(r"!\[.*?\]\(.*?\)", "", markdown)            # image refs
    markdown = re.sub(r"<!--\s*image\s*-->", "", markdown)         # belt-and-suspenders
    markdown = re.sub(r"\n{3,}", "\n\n", markdown)
    return markdown


md_path = Path("marker_full/notes-funs/notes-funs.md")  # path Marker wrote
raw = md_path.read_text(encoding="utf-8")
cleaned = clean(raw, md_path.name)
md_path.write_text(cleaned, encoding="utf-8")


text_splitter = CharacterTextSplitter(
    separator=r"\{\d+\}-{3,}",
    is_separator_regex=True,
    chunk_size=1,
    chunk_overlap=0
)

chunks = text_splitter.split_text(cleaned)
# chunks: list[str] — your plain list
print(chunks)

model = SentenceTransformer("intfloat/multilingual-e5-large-instruct")
doc_texts = [f"passage: {c}" for c in chunks]
doc_embeddings = model.encode(doc_texts, normalize_embeddings=True).tolist()

client = chromadb.PersistentClient(path="./chroma_data")
collection = client.get_or_create_collection(
    name="course_notes",
    configuration={"hnsw": {"space": "cosine"}},
)

collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks))],
    documents=chunks,              # plain strings, fine
    embeddings=doc_embeddings,
)

