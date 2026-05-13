from app.retrieval.query_expander import (
    MockGenerativeModel
)


def test_query_expansion():

    model = MockGenerativeModel()

    expanded_query = model.expand_query(
        "infrastructure failures"
    )

    assert "replication" in expanded_query