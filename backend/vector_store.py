import chromadb
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

load_dotenv()

# ── Config ───────────────────────────────────────────────────────────────────

EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
CHROMA_PERSIST_DIR = "./chroma_db"

# ── Singletons ────────────────────────────────────────────────────────────────

embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
chroma_client = chromadb.PersistentClient(path=CHROMA_PERSIST_DIR)


# ── Collection ───────────────────────────────────────────────────────────────

def get_collection_name(session_id: str) -> str:
    return f"papeer_{session_id.replace('-', '_')}"


def get_vectorstore(session_id: str) -> Chroma:
    collection_name = get_collection_name(session_id)
    return Chroma(
        client=chroma_client,
        collection_name=collection_name,
        embedding_function=embeddings,
    )


# ── Public API ───────────────────────────────────────────────────────────────

def add_paper(docs: list[Document], session_id: str) -> None:
    get_vectorstore(session_id).add_documents(docs)


def list_papers(session_id: str) -> list[str]:
    collection_name = get_collection_name(session_id)
    try:
        collection = chroma_client.get_collection(collection_name)
    except Exception:
        return []
    results = collection.get(include=["metadatas"])
    titles: set[str] = set()
    for meta in results.get("metadatas") or []:
        title = meta.get("title")
        if title:
            titles.add(title)
    return sorted(titles)


def search(query: str, session_id: str, k: int = 4) -> list[Document]:
    return get_vectorstore(session_id).similarity_search(query, k=k)
