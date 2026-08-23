"""
RAG Demo: PDF Q&A Bot
----------------------
A minimal, readable Retrieval-Augmented Generation pipeline:

    PDF(s) -> chunk text -> embed (OpenAI) -> store in FAISS index
    -> user question -> embed question -> similarity search top-k chunks
    -> inject retrieved chunks into prompt -> OpenAI generates grounded answer

This is intentionally small and dependency-light so every step of the
RAG pipeline is visible and explainable in an interview.

Usage:
    export OPENAI_API_KEY=sk-...
    python app.py ingest sample_docs/           # build the FAISS index
    python app.py ask "What is this document about?"
"""

import os
import sys
import glob
import pickle
import numpy as np
import faiss
from pypdf import PdfReader
from openai import OpenAI

INDEX_PATH = "faiss.index"
CHUNKS_PATH = "chunks.pkl"
EMBED_MODEL = "text-embedding-3-small"
CHAT_MODEL = "gpt-4o-mini"
CHUNK_SIZE = 500       # characters per chunk
CHUNK_OVERLAP = 50     # overlap between chunks to preserve context
TOP_K = 3              # number of chunks retrieved per query

client = OpenAI()  # reads OPENAI_API_KEY from environment


def extract_text_from_pdf(path: str) -> str:
    reader = PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end])
        start += size - overlap
    return [c.strip() for c in chunks if c.strip()]


def embed_texts(texts: list[str]) -> np.ndarray:
    """Batch-embed a list of strings and return a float32 numpy array."""
    response = client.embeddings.create(model=EMBED_MODEL, input=texts)
    vectors = [item.embedding for item in response.data]
    return np.array(vectors, dtype="float32")


def build_index(doc_folder: str):
    """Ingest all PDFs in a folder, chunk them, embed them, and build a FAISS index."""
    all_chunks = []
    pdf_paths = glob.glob(os.path.join(doc_folder, "*.pdf"))

    if not pdf_paths:
        print(f"No PDFs found in {doc_folder}")
        return

    for path in pdf_paths:
        print(f"Reading {path} ...")
        text = extract_text_from_pdf(path)
        chunks = chunk_text(text)
        for c in chunks:
            all_chunks.append({"text": c, "source": os.path.basename(path)})

    print(f"Embedding {len(all_chunks)} chunks ...")
    vectors = embed_texts([c["text"] for c in all_chunks])

    dimension = vectors.shape[1]
    index = faiss.IndexFlatL2(dimension)  # simple exact L2 similarity search
    index.add(vectors)

    faiss.write_index(index, INDEX_PATH)
    with open(CHUNKS_PATH, "wb") as f:
        pickle.dump(all_chunks, f)

    print(f"Index built: {len(all_chunks)} chunks from {len(pdf_paths)} PDF(s).")


def load_index():
    if not os.path.exists(INDEX_PATH) or not os.path.exists(CHUNKS_PATH):
        raise FileNotFoundError("No index found. Run `python app.py ingest <folder>` first.")
    index = faiss.read_index(INDEX_PATH)
    with open(CHUNKS_PATH, "rb") as f:
        chunks = pickle.load(f)
    return index, chunks


def retrieve(question: str, index, chunks, k: int = TOP_K):
    query_vec = embed_texts([question])
    distances, indices = index.search(query_vec, k)
    return [chunks[i] for i in indices[0] if i != -1]


def generate_answer(question: str, retrieved_chunks: list[dict]) -> str:
    context = "\n\n".join(
        f"[Source: {c['source']}]\n{c['text']}" for c in retrieved_chunks
    )
    prompt = f"""Answer the question using ONLY the context below.
If the answer is not contained in the context, say you don't know.

Context:
{context}

Question: {question}

Answer:"""

    response = client.chat.completions.create(
        model=CHAT_MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    return response.choices[0].message.content


def ask(question: str):
    index, chunks = load_index()
    retrieved = retrieve(question, index, chunks)
    print("\nRetrieved chunks:")
    for c in retrieved:
        print(f"  - ({c['source']}) {c['text'][:80]}...")

    answer = generate_answer(question, retrieved)
    print(f"\nAnswer:\n{answer}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:\n  python app.py ingest <folder>\n  python app.py ask \"<question>\"")
        sys.exit(1)

    command = sys.argv[1]

    if command == "ingest":
        folder = sys.argv[2] if len(sys.argv) > 2 else "sample_docs"
        build_index(folder)
    elif command == "ask":
        question = sys.argv[2] if len(sys.argv) > 2 else ""
        if not question:
            print("Please provide a question: python app.py ask \"your question\"")
            sys.exit(1)
        ask(question)
    else:
        print(f"Unknown command: {command}")
