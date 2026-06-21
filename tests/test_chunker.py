from utils.chunker import chunk_documents


def test_chunk_documents():
    pages = [{"page": 1, "text": "a" * 1000}]

    chunks = chunk_documents(pages)

    assert len(chunks) > 0
    assert chunks[0]["page"] == 1
