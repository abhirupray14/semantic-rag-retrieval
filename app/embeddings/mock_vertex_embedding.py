from app.embeddings.embedding_model import (
    EmbeddingModel
)


class MockTextEmbeddingModel:
    """
    Mock implementation of
    vertexai.language_models.TextEmbeddingModel
    """

    def __init__(
        self,
        model_name="all-MiniLM-L6-v2"
    ):

        self.embedding_model = EmbeddingModel(
            model_name=model_name
        )

    def get_embeddings(self, texts):
        """
        Simulates Vertex AI embedding generation.
        """

        embeddings = self.embedding_model.encode(
            texts
        )

        return embeddings

    def get_embedding_dimension(self):
        """
        Returns embedding dimension.
        """

        return self.embedding_model.get_embedding_dimension()