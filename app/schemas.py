from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(
        min_length=1,
        max_length=2000,
    )
    category: str | None = None


class SourceInfo(BaseModel):
    source: str
    start_index: int | None = None


class AskResponse(BaseModel):
    answer: str
    sources: list[SourceInfo]


class DocumentInfo(BaseModel):
    document_id: str
    name: str
    category: str
    size: int


class IndexResponse(BaseModel):
    document_id: str
    filename: str
    category: str
    documents: int
    chunks: int
