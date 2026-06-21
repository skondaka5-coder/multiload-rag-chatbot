# Skills

## 1. Document Loading

* Load large PDF documents using PyPDFLoader
* Preserve page-level metadata for accurate source citations

## 2. Text Chunking

* Recursive character-based text splitting
* Chunk size: 800 characters
* Chunk overlap: 100 characters

## 3. Embedding Generation

* Local Sentence Transformer model: all-MiniLM-L6-v2
* Generates semantic embeddings for document retrieval
* Free and offline-capable

## 4. Vector Storage & Retrieval

* Persistent vector database for document indexing
* Semantic similarity search
* Fast retrieval of relevant document chunks
* Top-k retrieval support

## 5. Multi-Agent Orchestration

* Retriever Agent
* Summarizer Agent
* Answering Agent
* Validator Agent
* Coordinator Agent

## 6. LLM Integration

* Local Hugging Face model: Qwen2.5-0.5B-Instruct
* Transformers-based inference pipeline
* No API key required for local execution
* Optional BYOK support for OpenAI and Groq

## 7. Retrieval-Augmented Generation (RAG)

* Context-aware question answering
* Answers generated only from retrieved document content
* Source-grounded responses

## 8. Streamlit UI/UX

* Tab-based interface
* Chat-style interaction
* Chat history support
* Sidebar controls
* Source citation display

## 9. Logging & Configuration

* Centralized configuration through config.py
* File and console logging
* Configurable retrieval parameters

## 10. Accessibility & Localization

* English language support
* Telugu language support
* Improved readability through larger UI text
* User-friendly interface design

## 11. Offline-First Design

* Fully functional without internet access
* Local document processing
* Local vector storage
* Local AI inference using Qwen2.5

## 12. Environment & Deployment

* Python virtual environment support
* .env configuration support
* Streamlit deployment ready
* Cross-platform compatibility
