class SlidingWindowChunker(object):
    def __init__(self, chunk_size, overlap):
        self.chunk_size = chunk_size
        self.overlap = overlap
        if overlap >= chunk_size:
            raise ValueError("Chunk size must be greater than overlap")

    def chunk(self, extracted_pages: list[dict]) -> list[dict]:
        chunks = []
        chunk_index = 0
        for page in extracted_pages:
            text = page["text"]
            start = 0
            while (start < len(text)):
                end = start + self.chunk_size
                while (end < len(text) and text[end] not in [" ", ".", "?", "!"]):
                    end += 1
                chunk_text = text[start:end]
                chunks.append({"chunk_index": chunk_index, "page_number": page["page_number"], "text": chunk_text, "metadata": {"source_page": page["page_number"], "char_count": len(chunk_text)}})
                chunk_index += 1
                start = end - self.overlap

        return chunks