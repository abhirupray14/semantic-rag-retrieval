from sentence_transformers import SentenceTransformer
import numpy as np


class EmbeddingModel:
    """
    Local embedding model that simulates
    Vertex AI textembedding-gecko behavior.
    """

    def __init__(
        self,
        model_name="all-MiniLM-L6-v2"
    ):

        self.model_name = model_name

        self.model = SentenceTransformer(
            self.model_name
        )

    def encode(self, texts):
        """
        Generate embeddings for a list of texts.
        """

        if isinstance(texts, str):
            texts = [texts]

        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True
        )

        return embeddings

    def get_embedding_dimension(self):
        """
        Returns embedding vector dimension.
        """

        sample_embedding = self.encode(
            ["sample text"]
        )

        return sample_embedding.shape[1]