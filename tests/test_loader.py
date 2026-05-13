from app.ingestion.loader import DocumentLoader


def test_document_loading():

    loader = DocumentLoader()

    text = loader.load_text(
        "app/data/system_design.txt"
    )

    assert len(text) > 0