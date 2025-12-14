from langchain_openai import OpenAIEmbeddings
from langchain_postgres import PGVector

import os

def search_document(question: str) -> list[tuple[str, float]]:
    embeddings = OpenAIEmbeddings(model=os.getenv("OPENAI_MODEL"))

    store = PGVector(
        embeddings=embeddings,
        collection_name=os.getenv("PGVECTOR_COLLECTION"),
        connection=os.getenv("PGVECTOR_URL"),
        use_jsonb=True
    )

    results = store.similarity_search_with_score(query=question, k=10)

    return results