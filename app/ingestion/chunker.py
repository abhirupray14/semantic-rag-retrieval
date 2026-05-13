class SlidingWindowChunker:

    def __init__(
        self,
        chunk_size=100,
        overlap=20
    ):

        if overlap >= chunk_size:
            raise ValueError(
                "overlap must be smaller than chunk_size"
            )

        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk_text(self, text):

        words = text.split()

        chunks = []

        start = 0

        while start < len(words):

            end = start + self.chunk_size

            chunk = words[start:end]

            chunks.append(" ".join(chunk))

            start += self.chunk_size - self.overlap

        return chunks