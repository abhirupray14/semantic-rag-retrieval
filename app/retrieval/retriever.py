class Retriever:

    def __init__(
        self,
        embedding_model,
        vector_store
    ):

        self.embedding_model = embedding_model

        self.vector_store = vector_store

    def retrieve(
        self,
        query,
        top_k=3
    ):
        """
        Strategy A:
        Raw semantic vector search.
        """

        query_embedding = self.embedding_model.get_embeddings(
            [query]
        )[0]

        results = self.vector_store.search(
            query_embedding=query_embedding,
            top_k=top_k
        )

        return results