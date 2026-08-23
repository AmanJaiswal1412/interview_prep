# RAG Demo — PDF Q&A Bot

A minimal, from-scratch Retrieval-Augmented Generation (RAG) pipeline built to close a specific gap: hands-on RAG experience beyond direct LLM API calls (which I already ship in production — see [Callmaster Analytics](../interview-prep/INTERVIEW_PREP_GUIDE.md)).

## Pipeline

```
PDF(s) → chunk text → embed each chunk (OpenAI text-embedding-3-small)
       → store vectors in a FAISS index
       → user question → embed question → similarity search (top-k chunks)
       → inject retrieved chunks into a prompt → OpenAI generates a grounded answer
```

## Why this design

- **FAISS (`IndexFlatL2`)** — exact nearest-neighbor search, no external vector DB service needed for a demo of this scale. In production this is where I'd swap in Pinecone/Weaviate/pgvector for persistence and scale.
- **Chunking with overlap** — 500-char chunks with 50-char overlap so context isn't cut mid-sentence at chunk boundaries.
- **Grounded prompting** — the model is explicitly instructed to answer only from retrieved context and say "I don't know" otherwise, to reduce hallucination — the same failure mode I had to manage with OpenAI-generated call summaries in production.

## Setup

```bash
pip install -r requirements.txt
cp .env.example .env   # add your OPENAI_API_KEY
export OPENAI_API_KEY=sk-...
```

## Usage

```bash
# 1. Add PDFs to sample_docs/, then build the index
python app.py ingest sample_docs/

# 2. Ask questions grounded in those PDFs
python app.py ask "What is this document about?"
```

## Next steps (production-hardening ideas, for discussion in interviews)

- Swap `IndexFlatL2` for a managed vector DB (pgvector/Pinecone) for persistence across restarts and larger corpora
- Add streaming responses for lower perceived latency
- Cache repeated/similar queries to cut OpenAI cost
- Add a re-ranking step after retrieval for higher answer precision
- Wrap this as a FastAPI endpoint (`/ask`) to match my existing backend stack
