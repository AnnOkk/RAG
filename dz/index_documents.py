import psycopg

from pgvector.psycopg import register_vector

from data import documents
from embeddings import create_embedding


DB_URL = (
    "postgresql://"
    "rag_user:rag_password"
    "@localhost:5432/"
    "rag_course"
)


def index_documents(documents):
    with psycopg.connect(DB_URL, autocommit=True) as conn:
        register_vector(conn)

        conn.execute(
            '''TRUNCATE
        TABLE
        documents
        RESTART
        IDENTITY;'''
        )

        for document in documents:
            embedding = create_embedding(document["content"])

            conn.execute(
                """
                    
                INSERT INTO documents (
                    title,
                    content,
                    embedding
                )
                VALUES (%s, %s, %s)
                """,
                (
                    document["title"],
                    document["content"],
                    embedding
                )
            )


if __name__ == "__main__":
    index_documents(documents)
    print(f"Indexed {len(documents)} documents.")