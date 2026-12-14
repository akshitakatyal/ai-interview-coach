import faiss
import numpy as np

index = None
stored_chunks = []


def store_embeddings(chunks, embeddings):
    """Store chunk texts and their float32 embeddings in an in-memory FAISS L2 index."""
    global index
    global stored_chunks

    if not chunks or not embeddings:
        index = None
        stored_chunks = []
        return

    vectors = np.asarray(embeddings, dtype=np.float32)
    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(vectors)
    stored_chunks = list(chunks)


def search(query_embedding, top_k=3):
    """Retrieve up to top_k matching text chunks for the given query embedding."""
    if index is None or not stored_chunks:
        return []

    k = min(top_k, len(stored_chunks))
    query_vector = np.asarray([query_embedding], dtype=np.float32)
    _, indices = index.search(query_vector, k)

    return [
        stored_chunks[idx]
        for idx in indices[0]
        if 0 <= idx < len(stored_chunks)
    ]
