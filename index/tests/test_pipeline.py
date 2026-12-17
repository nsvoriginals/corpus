import unittest
from unittest.mock import MagicMock, patch

from langchain_core.documents import Document
from langchain_core.messages import HumanMessage, SystemMessage

from src.generation.prompts import SYSTEM_PROMPT, build_prompt
from src.ingestion.loader import load_pdfs
from src.pipelines.query_pipeline import ask
from src.retrieval.retriever import retrieve


def _chunk():
    return Document(
        page_content="Refunds are allowed within 30 days.",
        metadata={"source_file": "policy.pdf", "page_label": "3"},
    )


class TestPrompts(unittest.TestCase):
    def test_prompt_has_system_and_human_messages_with_citation(self):
        msgs = build_prompt("What is the refund policy?", [_chunk()])
        self.assertIsInstance(msgs[0], SystemMessage)
        self.assertEqual(msgs[0].content, SYSTEM_PROMPT)
        self.assertIsInstance(msgs[1], HumanMessage)
        self.assertIn("policy.pdf p.3", msgs[1].content)
        self.assertIn("What is the refund policy?", msgs[1].content)

    def test_empty_context_is_handled(self):
        msgs = build_prompt("anything", [])
        self.assertIn("(no context retrieved)", msgs[1].content)


class TestRetrievalAndPipeline(unittest.TestCase):
    def test_retrieve_uses_top_k(self):
        store = MagicMock()
        store.similarity_search.return_value = [_chunk()]
        result = retrieve("refund?", store)
        self.assertEqual(result, [_chunk()])
        store.similarity_search.assert_called_once_with("refund?", k=5)

    def test_ask_returns_answer_and_sources(self):
        store = MagicMock()
        store.similarity_search.return_value = [_chunk()]
        with patch("src.pipelines.query_pipeline.generate", return_value="30 days"):
            result = ask("refund?", store, "fake-key")
        self.assertEqual(result["answer"], "30 days")
        self.assertEqual(len(result["sources"]), 1)


class TestLoader(unittest.TestCase):
    def test_load_pdfs_sets_source_file(self):
        fake_docs = [Document(page_content="hello", metadata={"page": 0})]
        with patch(
            "src.ingestion.loader.PyPDFLoader.load", return_value=fake_docs
        ):
            import tempfile
            from pathlib import Path

            with tempfile.TemporaryDirectory() as tmp:
                (Path(tmp) / "doc.pdf").write_bytes(b"%PDF-1.4")
                docs = load_pdfs(tmp)
        self.assertEqual(len(docs), 1)
        self.assertEqual(docs[0].metadata["source_file"], "doc.pdf")
        self.assertEqual(docs[0].metadata["file_type"], "pdf")


if __name__ == "__main__":
    unittest.main()
