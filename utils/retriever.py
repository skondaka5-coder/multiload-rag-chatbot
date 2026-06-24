import json
import os

from config import VECTOR_DIR

STORE_FILE = os.path.join(VECTOR_DIR, "store.json")


def vector_store_exists():
    return os.path.exists(STORE_FILE)


def build_vector_store(chunks):
    os.makedirs(VECTOR_DIR, exist_ok=True)

    with open(STORE_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2)


def load_vector_store():
    with open(STORE_FILE, encoding="utf-8") as f:
        return json.load(f)


def search(query, vectordb, k=3):
    results = []

    for chunk in vectordb:
        if query.lower() in chunk["text"].lower():
            results.append(
                {
                    "page": chunk["page"],
                    "snippet": chunk["text"][:200],
                    "score": 1.0,
                }
            )

    return results[:k]
