from app.embeddings.mock_vertex_embedding import (
    MockTextEmbeddingModel
)


def test_embedding_generation():

    model = MockTextEmbeddingModel()

    embeddings = model.get_embeddings(
        ["hello world"]
    )

    assert embeddings.shape[0] == 1