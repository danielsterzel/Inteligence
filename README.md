# Inteligence

A local RAG (Retrieval-Augmented Generation) pipeline that lets you query your personal notes and markdown files using natural language. Everything runs on your machine — no external APIs, no data leaving your system.

## What it does

Point it at a directory of markdown files, run the indexing pipeline, then ask questions about your notes in plain English. The system finds the most relevant sections across your files and uses a local LLM to generate a grounded answer from that context.

## Tech Stack

| Layer | Technology |
|---|---|
| Backend API | Python, FastAPI |
| Database | PostgreSQL + pgvector |
| Embeddings | `intfloat/multilingual-e5-small` (sentence-transformers) |
| LLM | Llama 3.2 3B via Ollama |
| Frontend | Next.js (TypeScript) |
| Migrations | Alembic |
| Package Manager | uv |

## RAG Pipeline Flow

### 1. Indexing

When you trigger `/pipeline/init`, the pipeline runs through four stages:

**Scan** — The `Scanner` walks the target directory recursively, filters by file extension (`.md`, `.txt`), and computes a SHA-256 hash of each file for change detection.

**Parse** — The `NoteParser` extracts structured data from each file: the title, YAML frontmatter, tags, and wikilinks (`[[note-name]]` style links between notes).

**Chunk** — The `Chunker` splits each document by its markdown headers (h1 through h4) using LangChain's `MarkdownHeaderTextSplitter`. Each chunk preserves its heading path (e.g. `["Introduction", "Setup", "Database"]`) so the retrieval context is traceable back to where it came from.

**Embed & Store** — Each chunk is embedded into a 384-dimensional vector using `multilingual-e5-small` and stored in PostgreSQL alongside the vector via the pgvector extension. Note links (wikilinks between files) are also resolved and stored.

### 2. Query

When you ask a question via `/pipeline/rag`:

1. The question is embedded using the same model (with the `query:` prefix per the E5 convention)
2. Cosine similarity search against all stored chunk vectors returns the top 5 most relevant chunks
3. The chunks are serialized to JSON with their source note title and heading
4. A system prompt + the context + the question are sent to Llama 3.2 3B running locally via Ollama
5. The generated answer is returned to the frontend

```
User question
     │
     ▼
Embed query (multilingual-e5-small)
     │
     ▼
Vector similarity search → Top 5 chunks from PostgreSQL
     │
     ▼
Format context (source, heading, content)
     │
     ▼
Llama 3.2 3B (Ollama) → Answer
```

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `POST` | `/pipeline/init` | Index a directory of notes |
| `POST` | `/pipeline/semantic-search` | Semantic search only (no LLM) |
| `POST` | `/pipeline/rag` | Full RAG query |
| `GET` | `/health` | Health check |

## Setup

**Prerequisites:** Docker, Ollama, Python 3.12+, uv

**1. Start the database**
```bash
docker compose up -d
```

**2. Pull the LLM**
```bash
ollama pull llama3.2:3b
```

**3. Install dependencies and run migrations**
```bash
uv sync
uv run alembic upgrade head
```

**4. Start the backend**
```bash
uv run uvicorn app.main:app --reload
```

**5. Start the frontend**
```bash
cd frontend/inteligence-web
npm install
npm run dev
```

Frontend runs at `http://localhost:3000`, backend at `http://localhost:8000`.

## Future Improvements

**Prompt engineering** — The current system prompt is minimal. A more structured prompt that instructs the model to cite sources, handle cases where the context doesn't contain an answer, and format responses consistently would improve output quality significantly without any model changes.

**Model upgrade** — Llama 3.2 3B is fast but limited in reasoning capability. Swapping in a larger model (e.g. Llama 3.1 8B or Mistral 7B via Ollama) would improve answer quality at the cost of some speed.

**Fine-tuning** — Fine-tuning on a dataset of (question, notes excerpt, answer) triples would teach the model to better handle the specific format of personal notes — handling incomplete sentences, abbreviations, and domain-specific shorthand that general models struggle with.

**Incremental indexing** — The SHA-256 hash is already computed per file but the pipeline currently re-indexes everything on each run. Using the stored hash to skip unchanged files would make re-indexing fast enough to run automatically.

**Hybrid search** — Pure vector search misses exact keyword matches. Combining pgvector similarity search with PostgreSQL full-text search (BM25-style) and re-ranking results would improve retrieval for queries with specific proper nouns or technical terms.

**Chunk size tuning** — Currently chunks are split strictly on markdown headers. Very long sections under a single header are not further split, which can push chunks past the embedding model's effective token window. Adding a secondary character-level split with overlap would improve embedding quality for long sections.
