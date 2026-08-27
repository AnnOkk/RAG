import time

from langchain_core.documents import Document
from langchain_core.output_parsers import (
    StrOutputParser,
)
from langchain_core.prompts import (
    ChatPromptTemplate,
)
from langchain_ollama import ChatOllama

from .config import (
    CHAT_MODEL,
    KNOWLEDGE_DIR,
    TOP_K,
)

from .knowledge import (
    get_knowledge_files,
    load_documents,
    split_documents,
)

from .vector_store import (
    get_vector_store,
)

from typing import Any

llm = ChatOllama(
    model=CHAT_MODEL,
    temperature=0,
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are a company knowledge assistant.

Answer the user's question using only
the provided context.

If the context does not contain enough
information to answer, say exactly:

I don't know based on the provided documents.

Do not invent company policies.

Keep the answer concise and factual.
            """.strip(),
        ),

        (
            "human",
            """
Context:

{context}

Question:

{question}
            """.strip(),
        ),
    ]
)

answer_chain = (
        prompt
        | llm
        | StrOutputParser()
)


def format_documents(
        documents: list[Document],
) -> str:
    parts = []

    for index, document in enumerate(
            documents,
            start=1,
    ):
        source = document.metadata.get(
            "source",
            "unknown",
        )

        start_index = (
            document.metadata.get(
                "start_index"
            )
        )

        parts.append(
            f"""
[Source {index}: {source},
 start_index={start_index}]

{document.page_content}
            """.strip()
        )

    return "\n\n---\n\n".join(parts)


def rebuild_index() -> tuple[int, int]:
    print('1. Loading documents...')  #
    documents = load_documents()

    print('2. Splitting documents...')
    chunks = split_documents(
        documents
    )

    print("3. Creating vector store...")
    vector_store = get_vector_store(
        recreate=True
    )

    print("4. Adding documents to vector store...")
    if chunks:
        vector_store.add_documents(
            documents=chunks
        )

    print("5. Done")
    return (
        len(documents),
        len(chunks),
    )


from typing import Any


def ask_question(
        question: str,
        category: str | None = None,
) -> tuple[str, list[dict]]:

    vector_store = get_vector_store()

    search_kwargs: dict[str, Any] = {
        "k": TOP_K,
    }

    if category:
        search_kwargs["filter"] = {
            "category": category,
        }

    print("DEBUG category:", category)
    print("DEBUG search_kwargs:", search_kwargs)

    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs=search_kwargs,
    )

    documents = retriever.invoke(
        question
    )

    print("DEBUG retrieved documents:")

    for document in documents:
        print(document.metadata)

    context = format_documents(
        documents
    )

    start = time.perf_counter()

    answer = answer_chain.invoke(
        {
            "context": context,
            "question": question,
        }
    )

    elapsed = time.perf_counter() - start

    print(
        f"Generation time: {elapsed:.2f} seconds"
    )

    sources = []
    seen = set()

    for document in documents:

        source = document.metadata.get(
            "source",
            "unknown",
        )

        start_index = document.metadata.get(
            "start_index"
        )

        key = (
            source,
            start_index,
        )

        if key in seen:
            continue

        seen.add(key)

        sources.append(
            {
                "source": source,
                "start_index": start_index,
            }
        )

    return answer, sources
def index_document(
    filename: str,
    content: str,
    document_id: str,
    category: str,
) -> tuple[int, list[str]]:

    document = Document(
        page_content=content,
        metadata={
            "document_id": document_id,
            "source": filename,
            "category": category,
        },
    )

    chunks = split_documents(
        [document]
    )

    vector_ids = [
        f"{document_id}:{index}"
        for index in range(len(chunks))
    ]

    vector_store = get_vector_store()

    if chunks:
        vector_store.add_documents(
            documents=chunks,
            ids=vector_ids,
        )

    return len(chunks), vector_ids

def delete_document_vectors(
    vector_ids: list[str],
) -> None:

    vector_store = get_vector_store()

    vector_store.delete(
        ids=vector_ids,
        collection_only=True,
    )
