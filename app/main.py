from pathlib import Path

from fastapi import (
    FastAPI,
    Form,
    HTTPException,
    UploadFile,
)

from fastapi.middleware.cors import (
    CORSMiddleware,
)

from .config import (
    ALLOWED_EXTENSIONS,
    CORS_ORIGINS,
    KNOWLEDGE_DIR,
    MAX_UPLOAD_BYTES,
    DOCUMENT_CATEGORIES
)

from .knowledge import (
    get_knowledge_files,
    register_document,
    load_metadata,
    delete_document_metadata,
    save_vector_ids


)

from .rag_service import (
    ask_question,
    rebuild_index,
    index_document,
    delete_document_vectors
)

from .schemas import (
    AskRequest,
    AskResponse,
    DocumentInfo,
    IndexResponse,
)

app = FastAPI(
    title=(
        "BluePeak Knowledge Assistant API"
    )
)

app.add_middleware(
    CORSMiddleware,

    allow_origins=CORS_ORIGINS,

    allow_credentials=False,

    allow_methods=["*"],

    allow_headers=["*"],
)

@app.get("/api/health")
def health():
    return {
        "status": "ok",
    }
@app.get(
    "/api/documents",
    response_model=list[DocumentInfo],
)
def list_documents():

    metadata = load_metadata()

    result = []

    for path in get_knowledge_files():

        file_metadata = metadata.get(
            path.name,
            {}
        )

        result.append(
            DocumentInfo(
                document_id=file_metadata.get(
                    "document_id",
                    ""
                ),
                name=path.name,
                category=file_metadata.get(
                    "category",
                    ""
                ),
                size=path.stat().st_size,
            )
        )

    return result

@app.post(
    "/api/documents",
    response_model=IndexResponse,
)
def upload_document(
    file: UploadFile,
    category: str = Form(...), #!
):
    if category not in DOCUMENT_CATEGORIES:
        raise HTTPException(
            status_code=400,
            detail="Invalid document category.",
        )

    original_name = (
            file.filename or ""
    )

    filename = Path(
        original_name
    ).name

    if not filename:
        raise HTTPException(
            status_code=400,
            detail="Missing filename.",
        )

    suffix = (
        Path(filename)
        .suffix
        .lower()
    )

    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=(
                "Only .md and .txt "
                "files are supported."
            ),
        )
    raw = file.file.read(
        MAX_UPLOAD_BYTES + 1
    )

    if len(raw) > MAX_UPLOAD_BYTES:
        raise HTTPException(
            status_code=413,
            detail="File is too large.",
        )

    try:

        content = raw.decode(
            "utf-8"
        )

    except UnicodeDecodeError:

        raise HTTPException(
            status_code=400,
            detail=(
                "File must contain "
                "UTF-8 text."
            ),
        )

    path = (
            KNOWLEDGE_DIR
            / filename
    )

    path.write_text(
        content,
        encoding="utf-8",
    )

    document_id = register_document(
        filename,
        category,
    )

    chunks, vector_ids = index_document(
        filename=filename,
        content=content,
        document_id=document_id,
        category=category,
    )

    save_vector_ids(
        filename,
        vector_ids,
    )

    documents = len(
        get_knowledge_files()
    )

    return IndexResponse(
        document_id=document_id,
        filename=filename,
        category=category,
        documents=documents,
        chunks=chunks,
    )

@app.delete(
    "/api/documents/{filename}"
)
@app.delete(
    "/api/documents/{filename}"
)

@app.delete(
    "/api/documents/{filename}"
)
def delete_document(
    filename: str,
):

    safe_name = Path(filename).name

    path = (
        KNOWLEDGE_DIR
        / safe_name
    )

    if not path.exists():
        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    if (
        path.suffix.lower()
        not in ALLOWED_EXTENSIONS
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid document.",
        )

    metadata = load_metadata()

    file_metadata = metadata.get(
        safe_name
    )

    if not file_metadata:
        raise HTTPException(
            status_code=404,
            detail="Document metadata not found.",
        )

    document_id = file_metadata.get(
        "document_id"
    )

    vector_ids = file_metadata.get(
        "vector_ids",
        []
    )

    if not document_id:
        raise HTTPException(
            status_code=400,
            detail="Document ID is missing.",
        )

    if not vector_ids:
        raise HTTPException(
            status_code=400,
            detail="Document vector IDs are missing.",
        )

    delete_document_vectors(
        vector_ids
    )

    path.unlink()

    delete_document_metadata(
        safe_name
    )

    return {
        "deleted": safe_name,
        "document_id": document_id,
    }
@app.post(
    "/api/ask",
    response_model=AskResponse,
)
def ask(
    request: AskRequest,
):

    answer, sources = (
        ask_question(
            request.question,
            request.category,
        )
    )

    return AskResponse(
        answer=answer,
        sources=sources,
    )






