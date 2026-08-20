import ollama
from pgvector import Vector

MODEL = "embeddinggemma"


def create_embedding(text: str) -> Vector:
    response = ollama.embed(
        model=MODEL,
        input=text
    )

    embedding = response["embeddings"][0]

    return Vector(embedding)

if __name__ == "__main__":
    vector = create_embedding("Python supports asynchronous programming")

    print(type(vector))
    print(len(vector.to_list()))
    print(vector.to_list()[:5])