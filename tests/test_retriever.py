from utils.retriever import search


def test_search_found():
    vectordb = [
        {"page": 1, "text": "Python is a programming language"},
        {"page": 2, "text": "Machine learning concepts"},
    ]

    results = search("Python", vectordb)

    assert len(results) == 1
    assert results[0]["page"] == 1


def test_search_not_found():
    vectordb = [
        {"page": 1, "text": "Python is a programming language"},
    ]

    results = search("Java", vectordb)

    assert len(results) == 0
