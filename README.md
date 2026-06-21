# 📚 Multi-RAG Book Q&A System

An AI-powered Retrieval-Augmented Generation (RAG) application built with Streamlit that allows users to upload PDF documents, create a searchable knowledge base, and ask questions grounded in the uploaded content.

The application supports local AI inference using Qwen2.5, source citations, answer validation, multilingual support, and an offline-first workflow.

---

## 🚀 Features

- 📄 PDF Upload and Processing
- 🔍 Retrieval-Augmented Generation (RAG)
- 🤖 Local AI Inference using Qwen2.5-0.5B-Instruct
- 🧠 Semantic Search with Sentence Transformers
- 📚 Source Citations and Page References
- ✅ Optional Answer Validation
- 💬 Chat-Based Interface
- 🌐 English and Telugu Language Support
- 🔑 BYOK (Bring Your Own Key) Ready for OpenAI/Groq
- 💻 Offline-First Design
- 📈 Chat History Support

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- Python

### AI & NLP
- Qwen2.5-0.5B-Instruct
- Hugging Face Transformers
- LangChain
- Sentence Transformers (all-MiniLM-L6-v2)

### Retrieval
- Vector Database
- Semantic Similarity Search
- Retrieval-Augmented Generation (RAG)

### Utilities
- PyPDFLoader
- Python Dotenv
- Logging Framework

---

## 🏗️ System Architecture

### 1. Retriever Agent
Fetches the most relevant document chunks from the vector database based on the user query.

### 2. Summarizer Agent
Combines retrieved chunks into a context block while preserving source page information.

### 3. Answering Agent
Uses the local Qwen2.5 model to generate answers grounded in the retrieved context.

### 4. Validator Agent
Verifies whether the generated answer is supported by the retrieved context.

### 5. Coordinator Agent
Orchestrates the complete RAG workflow and returns the final response.

---

## 📂 Project Structure

```text
multi-rag-app/
├── .env
├── .gitignore
├── agents.md
├── skills.md
├── README.md
├── requirements.txt
├── app.py
├── config.py
├── data/
├── vector_store/
├── logs/
└── utils/
    ├── __init__.py
    ├── loader.py
    ├── chunker.py
    ├── retriever.py
    ├── agent_router.py
    └── logger.py
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd multi-rag-app
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/macOS

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

---

## 📖 Usage

### Step 1: Index a Document

1. Open the **Index Document** tab.
2. Upload a PDF file.
3. Click **Build / Rebuild Index**.
4. Wait for indexing to complete.

### Step 2: Ask Questions

1. Open the **Ask Questions** tab.
2. Enter a question about the uploaded document.
3. View the generated answer.
4. Expand **Sources** to view supporting document chunks.

---

## 🌍 Accessibility & Localization

- English Language Support
- Telugu Language Support
- Readable User Interface
- Simple Navigation
- Chat-Based Interaction

---

## 💻 Offline-First Design

The application is designed to work without internet access.

### Local AI Inference
- Qwen2.5-0.5B-Instruct runs locally.
- No API key required.

### Local Processing
- Local document indexing.
- Local vector storage.
- Local retrieval and answer generation.

---

## 🔑 BYOK (Bring Your Own Key)

The application includes support for external AI providers.

Supported Providers:

- Local Qwen
- OpenAI (Optional)
- Groq (Optional)

Users can provide their own API keys through the application interface.

---

## 🎯 Target Users

- Students
- Teachers
- Researchers
- Competitive Exam Aspirants
- Knowledge Workers

---

## 📚 Key Learnings

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Local LLM Deployment
- Prompt Engineering
- Semantic Search
- Multi-Agent Architectures
- Streamlit Application Development

---

## 🔮 Future Enhancements

- Voice Input and Output
- Additional Language Support
- OCR for Scanned PDFs
- Multi-Document Knowledge Bases
- Advanced Answer Validation
- Mobile-Friendly UI

---

## 📄 License

This project was developed for educational and hackathon purposes.
