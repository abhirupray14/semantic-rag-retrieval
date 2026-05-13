import numpy as np


class SimilarityMetric:

    @staticmethod
    def cosine_similarity(
        query_vector,
        document_vectors
    ):

        query_norm = query_vector / np.linalg.norm(
            query_vector
        )

        document_norms = document_vectors / np.linalg.norm(
            document_vectors,
            axis=1,
            keepdims=True
        )

        similarities = np.dot(
            document_norms,
            query_norm
        )

        return similarities

    @staticmethod
    def euclidean_distance(
        query_vector,
        document_vectors
    ):

        distances = np.linalg.norm(
            document_vectors - query_vector,
            axis=1
        )

        return distances