from pathlib import Path


BACKEND_ROOT = Path(__file__).resolve().parent.parent

KNOWLEDGE_DIR = BACKEND_ROOT / "knowledge"

METADATA_FILE = KNOWLEDGE_DIR / "documents_metadata.json"


DB_URL = (
    "postgresql+psycopg://"
    "rag_user:rag_password"
    "@localhost:5432/"
    "rag_course"
)


EMBEDDING_MODEL = "embeddinggemma"
EMBEDDING_DIMENSION = 768

CHAT_MODEL = "gemma3:4b"

COLLECTION_NAME = "company_knowledge"

CHUNK_SIZE = 600
CHUNK_OVERLAP = 100

TOP_K = 3


ALLOWED_EXTENSIONS = {
    ".md",
    ".txt",
}

DOCUMENT_CATEGORIES = {
    "HR",
    "Security",
    "Travel",
    "Technical",
}

INITIAL_DOCUMENT_CATEGORIES = {
    "employee_handbook.md": "HR",
    "it_security_policy.md": "Security",
    "travel_policy.md": "Travel",
    "technical_policy.md": "Technical",
}

MAX_UPLOAD_BYTES = 1_000_000


CORS_ORIGINS = [
    "http://localhost:5173",
]

