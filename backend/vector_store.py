import chromadb
from chromadb.utils import embedding_functions
from config import OPENAI_API_KEY, CHROMA_DIR

client = chromadb.Client(
    chromadb.config.Settings(
        persist_directory=CHROMA_DIR,
        anonymized_telemetry=False
    )
)

embedding_fn = embedding_functions.OpenAIEmbeddingFunction(
    api_key=OPENAI_API_KEY,
    model_name="text-embedding-3-small"
)

collection = client.get_or_create_collection(
    name="website_docs",
    embedding_function=embedding_fn
)


def store_chunks(chunks):
    for i, chunk in enumerate(chunks):
        collection.add(
            documents=[chunk],
            ids=[f"doc_{i}"]
        )


def search_chunks(query, top_k):
    results = collection.query(
        query_texts=[query],
        n_results=top_k
    )
    return results["documents"][0]
