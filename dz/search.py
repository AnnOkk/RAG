import psycopg

from pgvector.psycopg import register_vector

from embeddings import create_embedding


DB_URL = (
    "postgresql://"
    "rag_user:rag_password"
    "@localhost:5432/"
    "rag_course"
)


def semantic_search(query: str, limit: int = 3):
    query_embedding = create_embedding(query)

    with psycopg.connect(DB_URL) as conn:
        register_vector(conn)

        result = conn.execute(
            """
            SELECT
                title,
                content,
                embedding <=> %s AS cosine_distance
            FROM documents
            ORDER BY embedding <=> %s
            LIMIT %s
            """,
            (
                query_embedding,
                query_embedding,
                limit
            )
        )

        return result.fetchall()


# if __name__ == "__main__":
#     query = "How can Python avoid blocking while waiting for external operations?"
#
#     results = semantic_search(query, limit=3)
#
#     for index, row in enumerate(results, start=1):
#         title, content, distance = row
#         similarity = 1 - distance
#
#         print(f"{index}. {title}")
#         print(f"Similarity: {similarity:.4f}")
#         print(content)
#         print()

#keyword_search
def keyword_search(query: str, limit: int = 3):
    words = query.split()

    conditions = []
    params = []

    for word in words:
        conditions.append("(title ILIKE %s OR content ILIKE %s)")
        params.append(f"%{word}%")
        params.append(f"%{word}%")

    sql = f"""
        SELECT
            title,
            content
        FROM documents
        WHERE {' OR '.join(conditions)}
        LIMIT %s
    """

    params.append(limit)

    with psycopg.connect(DB_URL) as conn:
        result = conn.execute(sql, params)

        return result.fetchall()

if __name__ == "__main__":
    queries = [
        "How can I speed up database queries?",
        "How can Python continue doing other work while waiting for I/O?",
        "How can I keep my data after deleting a Docker container?"
    ]

    for query in queries:
        print("=" * 80)
        print(f"QUERY: {query}")

        print("\nKEYWORD SEARCH\n")

        keyword_results = keyword_search(query, limit=3)

        for index, row in enumerate(keyword_results, start=1):
            title, content = row
            print(f"{index}. {title}")
            print(content)
            print()

        print("\nSEMANTIC SEARCH\n")

        semantic_results = semantic_search(query, limit=3)

        for index, row in enumerate(semantic_results, start=1):
            title, content, distance = row
            similarity = 1 - distance

            print(f"{index}. {title}")
            print(f"Similarity: {similarity:.4f}")
            print(content)
            print()