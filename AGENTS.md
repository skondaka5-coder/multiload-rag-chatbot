# AGENTS.md

## Project Overview

MultiLoad RAG Chatbot is a Retrieval-Augmented Generation (RAG) application built with Python. The application enables users to upload documents, process them into embeddings, store them in a vector database, and perform intelligent question answering using Large Language Models (LLMs).

## Architecture

### Core Components

* Document Loader
* Text Chunker
* Embedding Generator
* Vector Store
* Retriever
* Agent Router
* LLM Response Generator
* Streamlit User Interface

### Directory Structure

```text
app.py                 # Main application
config.py              # Configuration settings
utils/                 # Utility modules
tests/                 # Unit tests
data/                  # Sample documents
vector_store/          # Generated vector indexes (ignored by Git)
```

## Development Standards

### Code Quality

All code changes must pass:

```bash
ruff check .
mypy .
pytest
bandit -r .
pre-commit run --all-files
```

### Python Standards

* Follow PEP 8.
* Use descriptive variable names.
* Use type hints where possible.
* Keep functions focused and reusable.
* Add docstrings for public functions and classes.

### Testing Requirements

* Add tests for all new features.
* Update existing tests when modifying functionality.
* Ensure tests pass before submitting changes.

## Security Guidelines

* Never commit API keys, credentials, or secrets.
* Store sensitive information in environment variables.
* Use `.env` files for local development.
* Commit only `.env.example`.

## Git Workflow

### Branch Naming

```text
feature/<feature-name>
bugfix/<issue-name>
hotfix/<issue-name>
```

### Commit Messages

Examples:

```text
feat: add image analysis support
fix: resolve document loading issue
docs: update user manual
test: add retriever tests
refactor: improve chunking logic
```

## Documentation Requirements

When adding or modifying features, update:

* README.md
* USER_MANUAL.md
* CHANGELOG.md
* Relevant test files

## Pre-Commit Hooks

This repository uses:

* Ruff
* MyPy
* Bandit
* Pre-Commit

Install:

```bash
pre-commit install
```

Run:

```bash
pre-commit run --all-files
```

## CI/CD Requirements

All Merge Requests must pass:

* Linting
* Type Checking
* Security Scanning
* Unit Testing

## Agent Responsibilities

### Loader Agent

Responsible for loading and validating uploaded documents.

### Chunking Agent

Responsible for splitting documents into retrievable chunks.

### Retrieval Agent

Responsible for semantic search and context retrieval.

### Routing Agent

Responsible for selecting the appropriate processing workflow.

### Response Agent

Responsible for generating final user responses using retrieved context.

## License

This project is licensed under the GNU Affero General Public License v3.0 (AGPLv3).
