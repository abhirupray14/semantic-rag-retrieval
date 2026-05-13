from app.vectorstore.faiss_store import (
    FAISSVectorStore
)

import numpy as np


def test_vector_search():

    store = FAISSVectorStore(
        embedding_dimension=4
    )

    embeddings = np.array([
        [1, 2, 3, 4],
        [2, 3, 4, 5]
    ]).astype("float32")

    docs = [
        "doc1",
        "doc2"
    ]

    store.add_embeddings(
        embeddings,
        docs
    )

    results = store.search(
        query_embedding=np.array(
            [1, 2, 3, 4]
        ),
        top_k=1
    )

    assert len(results) == 1