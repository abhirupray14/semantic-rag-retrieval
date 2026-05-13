import faiss
import numpy as np


class FAISSVectorStore:

    def __init__(
        self,
        embedding_dimension,
        metric="cosine"
    ):

        self.metric = metric

        if metric == "cosine":

            # Inner Product index
            # used with normalized vectors
            self.index = faiss.IndexFlatIP(
                embedding_dimension
            )

        elif metric == "l2":

            # Euclidean distance index
            self.index = faiss.IndexFlatL2(
                embedding_dimension
            )

        else:
            raise ValueError(
                "metric must be 'cosine' or 'l2'"
            )

        self.documents = []

    def add_embeddings(
        self,
        embeddings,
        documents
    ):

        embeddings = np.array(
            embeddings
        ).astype("float32")

        # Normalize embeddings
        # for cosine similarity
        if self.metric == "cosine":
            faiss.normalize_L2(embeddings)

        self.index.add(embeddings)

        self.documents.extend(documents)

    def search(
        self,
        query_embedding,
        top_k=3
    ):

        query_embedding = np.array(
            [query_embedding]
        ).astype("float32")

        # Normalize query vector
        if self.metric == "cosine":
            faiss.normalize_L2(query_embedding)

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, idx in zip(
            scores[0],
            indices[0]
        ):

            results.append({
                "document": self.documents[idx],
                "score": float(score)
            })

        return results