# RAG-LangChain

This project contains LangChain experiments for loading documents, splitting text,
creating vector embeddings, querying a Chroma database, and retrieving information
from arXiv.

The main RAG flow is:

1. [create_database.py](create_database.py) loads
   [document_loaders/deeplearning.pdf](document_loaders/deeplearning.pdf), splits
   the document into chunks, creates embeddings, and builds a Chroma database.
2. [main.py](main.py) loads that database, retrieves relevant chunks for a user
   question, adds them to a prompt, and sends the prompt to Groq.

## Requirements

- Python 3.13
- [uv](https://docs.astral.sh/uv/) or a compatible Python environment
- Internet access for Hugging Face model downloads and Groq/arXiv API requests
- API keys for Groq and, if required, Hugging Face

## Setup

From the project root:

```powershell
uv sync
```

Create or update `.env` with the required keys:

```dotenv
GROQ_API_KEY=your_groq_api_key
HUGGINGFACEHUB_API_TOKEN=your_hugging_face_token
```

Do not commit `.env` or paste real API keys into source files.

## Build and run the RAG application

Run the database builder from the project root:

```powershell
uv run python create_database.py
```

This creates the `chroma_db` directory. Then start the interactive application:

```powershell
uv run python main.py
```

Enter a question at the `You:` prompt. Enter `0` to exit.

The [Chroma database directory](chroma_db) is generated locally and is normally
not committed.

## Project structure

- `create_database.py` — builds the vector database.
- `main.py` — interactive RAG question-answering application.
- `document_loaders/` — PDF, text, and web-loading experiments.
- `retrievers/` — arXiv retrieval experiments.
- `vector_store/DB.py` — standalone Chroma vector-store experiment.
- `src/rag_project/` — package entry-point scaffold.
- `pyproject.toml` — project metadata and dependencies.
- `uv.lock` — locked dependency versions for `uv`.

## Running other experiments

Commands are generally easiest to run from the directory containing the script
because some experiments use relative paths. For example:

```powershell
cd document_loaders
uv run python pdf2.py
```

The arXiv experiment can be run from the project root:

```powershell
uv run python retrievers/arxiv.py
```

## Notes

- This repository contains experiments and scripts; they are not all part of one
  integrated application.
- `retrievers/arxiv.py` contains the arXiv retrieval experiment.
- Relative PDF/text paths in the loader scripts may need to be adjusted depending
  on the working directory.