def chunk_documents(pages, chunk_size=500, overlap=100):
    chunks = []

    for p in pages:
        text = p["text"]
        start = 0

        while start < len(text):
            end = start + chunk_size

            chunks.append({"page": p["page"], "text": text[start:end]})

            start += chunk_size - overlap

    return chunks
