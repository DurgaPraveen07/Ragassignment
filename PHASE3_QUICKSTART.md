# Phase 3 Quick Start - RAG Chat API

Get the RAG chat system running in 5 minutes.

## Prerequisites

- Django running (`python manage.py runserver`)
- LM Studio running at `http://localhost:1234`
- Python dependencies installed

## Quick Setup

### 1. Install Dependencies

```bash
pip install chromadb sentence-transformers torch
```

### 2. Start Django

```bash
python manage.py runserver
```

### 3. Add Books to Database

Either:
- Use Django admin at `http://localhost:8000/admin`
- Or insert test data via `python manage.py shell`

### 4. Generate Embeddings

```bash
curl -X POST http://localhost:8000/api/books/embed/ \
  -H "Content-Type: application/json" \
  -d '{}'
```

Response:
```json
{
    "success": true,
    "embedded_count": 5,
    "message": "Generated embeddings for 5 books"
}
```

### 5. Ask Questions

```bash
curl -X POST http://localhost:8000/api/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{"query": "What books do you have?", "top_k": 5}'
```

Response:
```json
{
    "success": true,
    "query": "What books do you have?",
    "answer": "We have several books in our collection...",
    "sources": [
        {
            "id": "1",
            "title": "Book Title",
            "author": "Author Name",
            "relevance": 0.95
        }
    ],
    "retrieved_count": 2
}
```

## Available Endpoints

### POST /api/chat/ask/
Query the RAG system.

**Request:**
```json
{
    "query": "What mystery books are available?",
    "top_k": 5,
    "include_context": false
}
```

### POST /api/books/embed/
Generate embeddings for all books.

**Request:**
```json
{
    "force_regenerate": false
}
```

### GET /api/books/search/
Vector similarity search.

**Request:**
```
GET /api/books/search/?q=mystery&top_k=5
```

## Common Queries to Try

```bash
# What mystery books?
curl -X POST http://localhost:8000/api/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{"query": "What mystery books are available?"}'

# Science fiction recommendations
curl -X POST http://localhost:8000/api/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{"query": "Recommend science fiction books"}'

# Search for thrillers
curl "http://localhost:8000/api/books/search/?q=thriller&top_k=3"
```

## Testing in Python

```python
import requests

# Query
response = requests.post(
    'http://localhost:8000/api/chat/ask/',
    json={'query': 'What books do you recommend?'}
)

result = response.json()
if result['success']:
    print(f"Answer: {result['answer']}")
    print(f"Sources: {len(result['sources'])} books")
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No embeddings generated | Run `POST /api/books/embed/` first |
| LM Studio connection error | Verify LM Studio running on port 1234 |
| No results from search | Check books are in database and embeddings exist |
| Slow response | Try lower `top_k` value (e.g., 3 instead of 5) |

## Key Files

- `rag/rag_pipeline.py` - RAG orchestration
- `embeddings/embedding_manager.py` - Embedding generation
- `vector_db/vector_store.py` - Vector DB interface
- `doc_intelligence/views_rag.py` - Django views

## Architecture

```
Query
  ↓
Embedding Generation
  ↓
Vector Search
  ↓
LLM Generation
  ↓
Answer + Sources
```

## Performance

- Embeddings: 100-500 docs/sec
- Search: < 100ms
- LLM inference: 5-15 seconds
- **Total query time: 7-20 seconds**

## Next Steps

- Add more books to database
- Fine-tune LLM temperature for different query types
- Implement frontend UI for chat
- Deploy to production

---

**Status**: Phase 3 RAG System Ready ✓
