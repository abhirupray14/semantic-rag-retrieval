from app.ingestion.chunker import (
    SlidingWindowChunker
)


def test_chunk_creation():

    text = (
        "Distributed systems improve scalability "
        "and resilience."
    )

    chunker = SlidingWindowChunker(
        chunk_size=5,
        overlap=1
    )

    chunks = chunker.chunk_text(text)

    assert len(chunks) > 0