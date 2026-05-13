from unittest.mock import patch

from app.retrieval.query_expander import (
    MockGenerativeModel
)


def test_mocked_query_expansion():

    with patch.object(
        MockGenerativeModel,
        "expand_query",
        return_value="expanded query"
    ):

        model = MockGenerativeModel()

        result = model.expand_query(
            "test query"
        )

        assert result == "expanded query"