from vector_store import get_vector_store




vector_store = get_vector_store()

retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={
        "k": 3,
    },
)
question = (
    "Do I need a receipt for a $40 taxi ride?"
)

documents = retriever.invoke(question)

for index, document in enumerate(
    documents,
    start=1,
):
    print()
    print(f"RESULT {index}")
    print(document.metadata)
    print(document.page_content)

