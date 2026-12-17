import unittest

from langchain_core.documents import Document

from app.config import CHUNK_OVERLAP, CHUNK_SIZE
from src.ingestion.chunker import split_documents


class TestChunker(unittest.TestCase):
    def test_splits_long_document_respecting_limits(self):
        text = "paragrafo " * 600
        docs = [Document(page_content=text, metadata={"source_file": "a.pdf"})]
        chunks = split_documents(docs)
        self.assertGreater(len(chunks), 1)
        self.assertTrue(all(len(c.page_content) <= CHUNK_SIZE for c in chunks))
        self.assertTrue(all(c.metadata["source_file"] == "a.pdf" for c in chunks))

    def test_short_document_is_single_chunk(self):
        docs = [Document(page_content="short text", metadata={"source_file": "b.pdf"})]
        chunks = split_documents(docs)
        self.assertEqual(len(chunks), 1)
        self.assertEqual(chunks[0].page_content, "short text")

    def test_overlap_is_configured(self):
        self.assertLess(CHUNK_OVERLAP, CHUNK_SIZE)


if __name__ == "__main__":
    unittest.main()
