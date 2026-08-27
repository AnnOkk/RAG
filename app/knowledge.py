import json
from uuid import uuid4

from langchain_core.documents import Document
from langchain_text_splitters import (
    RecursiveCharacterTextSplitter,
)

from .config import (
    ALLOWED_EXTENSIONS,
    CHUNK_OVERLAP,
    CHUNK_SIZE,
    KNOWLEDGE_DIR,
    METADATA_FILE,
    INITIAL_DOCUMENT_CATEGORIES
)

def initialize_existing_metadata() -> None: #
    metadata = load_metadata()
    changed = False

    for path in get_knowledge_files():
        if path.name in metadata:
            continue

        category = INITIAL_DOCUMENT_CATEGORIES.get(
            path.name
        )

        if category is None:
            continue

        metadata[path.name] = {
            "document_id": str(uuid4()),
            "category": category,
        }

        changed = True

    if changed:
        save_metadata(metadata)


def load_metadata() -> dict:
    if not METADATA_FILE.exists():
        return {}

    return json.loads(
        METADATA_FILE.read_text(
            encoding="utf-8"
        )
    )


def save_metadata(metadata: dict) -> None: #
    METADATA_FILE.write_text(
        json.dumps(
            metadata,
            indent=4,
        ),
        encoding="utf-8",
    )

def register_document( #
    filename: str,
    category: str,
) -> str:

    metadata = load_metadata()

    document_id = str(uuid4())

    metadata[filename] = {
        "document_id": document_id,
        "category": category,
    }

    save_metadata(metadata)

    return document_id


def get_knowledge_files():
    return sorted(
        path
        for path in KNOWLEDGE_DIR.iterdir()
        if (
            path.is_file()
            and path.suffix.lower()
            in ALLOWED_EXTENSIONS
        )
    )


def load_documents() -> list[Document]: #
    initialize_existing_metadata() #
    documents = []

    metadata_map = load_metadata()

    for path in get_knowledge_files():

        content = path.read_text(
            encoding="utf-8"
        )

        file_metadata = metadata_map.get(
            path.name,
            {}
        )

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "document_id":
                        file_metadata.get(
                            "document_id"
                        ),
                    "source": path.name,
                    "category":
                        file_metadata.get(
                            "category"
                        ),
                },
            )
        )

    return documents


def split_documents(
    documents: list[Document],
) -> list[Document]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
        add_start_index=True,
    )

    return splitter.split_documents(
        documents
    )

def delete_document_metadata(
    filename: str,
) -> None:

    metadata = load_metadata()

    if filename in metadata:
        del metadata[filename]
        save_metadata(metadata)

def save_vector_ids(
    filename: str,
    vector_ids: list[str],
) -> None:

    metadata = load_metadata()

    if filename not in metadata:
        return

    metadata[filename]["vector_ids"] = vector_ids

    save_metadata(metadata)
