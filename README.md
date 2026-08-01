# Inteligence

## Technological stack

### PostgreSQL

- ver17
- EXTENSION (for `PGVector` extension)

**Choosen embedding model**:
>infloat/mutlilingual-e5-small

due to being able to supports many languages with 
very little space.


## Technical concepts:

### RAG

In order to fully implement RAG pipeline I have created 
a `Chunk` model that stores:
- position (chunk position in text)
- heading (heading in markdown)
- heading_path (gives full context what section is about)
- heading_levet (markdown heading level)
- content
- embedding (text embedding)
## Possible improvements:
- automatic image descriptions(during writing)
- c
