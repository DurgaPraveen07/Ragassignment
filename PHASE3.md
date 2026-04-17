# Phase 3: RAG Implementation - Complete Guide

## Overview

Phase 3 implements a complete RAG (Retrieval-Augmented Generation) pipeline combining:

1. **Vector Database** - ChromaDB or FAISS for storing and searching embeddings
2. **Embeddings** - SentenceTransformers for generating semantic representations
3. **RAG Pipeline** - Retrieves relevant documents and generates contextual answers with LM Studio
4. **Django Integration** - REST API endpoints for chat and semantic search

## Architecture

```
User Query
    ↓
Django REST Endpoint (/api/chat/)
    ↓
RAG Pipeline
    ├─ Embedding Generation (SentenceTransformers)
    ├─ Vector Search (ChromaDB/FAISS)
    ├─ Context Construction
    └─ LLM Inference (LM Studio)
    ↓
Contextual Answer + Sources
```

## Files Created

### Core RAG Modules

1. **`vector_db/vector_store.py`** (250+ lines)
   - VectorStore interface
   - ChromaDB implementation
   - FAISS implementation
   - Document storage and search

2. **`embeddings/embedding_manager.py`** (300+ lines)
   - SentenceTransformers integration
   - Batch embedding generation
   - Document embedding with metadata
   - Semantic search

3. **`rag/rag_pipeline.py`** (250+ lines)
   - RAG orchestration
   - Context construction
   - LLM query generation
   - Source citation

4. **`doc_intelligence/views_rag.py`** (300+ lines)
   - Django chat endpoint
   - Book embedding endpoint
   - Vector search endpoint
   - Full error handling

### Package Structure

```
ASSIGNMENT/
├── vector_db/
│   ├── __init__.py
│   └── vector_store.py       # Vector DB abstraction
├── embeddings/
│   ├── __init__.py
│   └── embedding_manager.py  # Embeddings & search
├── rag/
│   ├── __init__.py
│   └── rag_pipeline.py       # RAG orchestration
└── doc_intelligence/
    ├── views_rag.py          # Django RAG views
    └── urls.py               # Updated with chat routes
```

## Installation & Setup

### 1. Install Dependencies

```bash
# Update requirements.txt to include these (or install directly):
pip install chromadb>=0.4.24
pip install faiss-cpu>=1.7.4
pip install sentence-transformers>=2.2.2
pip install torch>=2.0.0
```

### 2. Start LM Studio

```bash
# LM Studio should already be running from Phase 2
# Verify at: http://localhost:1234/v1/models
curl http://localhost:1234/v1/models
```

### 3. Verify Setup

```bash
python -c "from vector_db.vector_store import VectorStore; print('✓')"
python -c "from embeddings.embedding_manager import EmbeddingManager; print('✓')"
python -c "from rag.rag_pipeline import RAGPipeline; print('✓')"
```

## API Endpoints

### 1. POST /api/chat/ask/

Query the RAG pipeline.

**Request:**
```json
{
    "query": "What mystery books do you recommend?",
    "top_k": 5,
    "include_context": false
}
```

**Response:**
```json
{
    "success": true,
    "query": "What mystery books do you recommend?",
    "answer": "Based on the books in our collection, I recommend 'The Mystery of the Hidden Library' by Jane Doe...",
    "sources": [
        {
            "id": "1",
            "title": "The Mystery of the Hidden Library",
            "author": "Jane Doe",
            "genre": "Mystery",
            "relevance": 0.95
        },
        {
            "id": "3",
            "title": "The Detective's Quest",
            "author": "John Smith",
            "genre": "Mystery",
            "relevance": 0.87
        }
    ],
    "retrieved_count": 2,
    "timestamp": "2024-04-17T12:30:45.123456"
}
```

### 2. POST /api/books/embed/

Generate embeddings for all books and store in vector DB.

**Request:**
```json
{
    "force_regenerate": false
}
```

**Response:**
```json
{
    "success": true,
    "embedded_count": 15,
    "message": "Generated embeddings for 15 books"
}
```

### 3. GET /api/books/search/

Vector similarity search.

**Request:**
```
GET /api/books/search/?q=mystery+thriller&top_k=5
```

**Response:**
```json
{
    "success": true,
    "query": "mystery thriller",
    "result_count": 3,
    "results": [
        {
            "id": "1",
            "title": "The Mystery of the Hidden Library",
            "author": "Jane Doe",
            "genre": "Mystery",
            "relevance": 0.92
        }
    ]
}
```

## Code Examples

### Example 1: Initialize RAG Pipeline

```python
from rag.rag_pipeline import RAGPipeline

# Create pipeline
pipeline = RAGPipeline(
    lm_studio_url='http://localhost:1234/v1',
    embedding_backend='chromadb',
    top_k=5,
    temperature=0.7
)

# Verify connection
if pipeline._validate_lm_connection():
    print("✓ LM Studio connected")
else:
    print("✗ LM Studio not available")
```

### Example 2: Add Documents

```python
books = [
    {
        'id': '1',
        'title': 'The Mystery of the Hidden Library',
        'author': 'Jane Doe',
        'description': 'A gripping mystery...',
        'genre': 'Mystery',
        'rating': 4.5
    },
    # ... more books
]

# Add to RAG pipeline
result = pipeline.add_documents(books)
print(f"Added {result['count']} books")
```

### Example 3: Query RAG Pipeline

```python
# Query the pipeline
response = pipeline.query("What mystery books are available?")

if response['success']:
    print(f"Question: {response['query']}")
    print(f"Answer: {response['answer']}")
    
    print("\nSources:")
    for source in response['sources']:
        print(f"  - {source['title']} by {source['author']}")
        print(f"    Relevance: {source['relevance']:.2%}")
else:
    print(f"Error: {response['error']}")
```

### Example 4: Batch Queries

```python
queries = [
    "What mystery books are available?",
    "Recommend some romance novels",
    "Are there any science fiction books?"
]

responses = pipeline.query_batch(queries)

for response in responses:
    if response['success']:
        print(f"Q: {response['query']}")
        print(f"A: {response['answer']}\n")
```

### Example 5: Vector Search

```python
from embeddings.embedding_manager import EmbeddingManager

embedder = EmbeddingManager(
    model_name='all-MiniLM-L6-v2',
    vector_backend='chromadb'
)

# Search for similar documents
results = embedder.search("detective mystery novel", top_k=5)

for result in results:
    print(f"{result['metadata']['title']}")
    print(f"  Distance: {result['distance']:.4f}")

embedder.close()
```

### Example 6: Direct API Usage

```python
import requests

# Query RAG
response = requests.post(
    'http://localhost:8000/api/chat/ask/',
    json={
        'query': 'What mystery books do you recommend?',
        'top_k': 5
    }
)

data = response.json()
if data['success']:
    print(f"Answer: {data['answer']}")
    print(f"Sources: {len(data['sources'])} books")

# Vector search
response = requests.get(
    'http://localhost:8000/api/books/search/',
    params={'q': 'mystery thriller', 'top_k': 5}
)

results = response.json()
for result in results['results']:
    print(f"{result['title']} ({result['relevance']:.0%})")
```

## Workflow: End-to-End

### Step 1: Start Services

```bash
# Terminal 1: LM Studio
lmstudio  # or run from LM Studio app

# Terminal 2: Django
python manage.py runserver
```

### Step 2: Add Books to Database

```bash
# Via Django admin or API
# POST /api/books/process/ with book URL
# Or manually insert into database
```

### Step 3: Generate Embeddings

```bash
# Embed all books
curl -X POST http://localhost:8000/api/books/embed/ \
  -H "Content-Type: application/json" \
  -d '{"force_regenerate": false}'
```

### Step 4: Query RAG

```bash
# Ask a question
curl -X POST http://localhost:8000/api/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{"query": "What mystery books are available?", "top_k": 5}'
```

## Configuration

### Vector Database Selection

**ChromaDB (Recommended for Development)**
```python
vector_store = VectorStore(backend='chromadb')
```
- Pros: Simple setup, persistent, flexible queries
- Cons: Slower for large datasets
- Use for: Development, small to medium datasets

**FAISS (Recommended for Production)**
```python
vector_store = VectorStore(backend='faiss', embedding_dim=384)
```
- Pros: Fast, scalable, production-ready
- Cons: Requires pre-computed embeddings
- Use for: Production, large datasets

### Embedding Models

Available SentenceTransformer models:
- `all-MiniLM-L6-v2` (384 dim) - Fast, good quality **[Recommended]**
- `all-mpnet-base-v2` (768 dim) - Better quality, slower
- `all-distilroberta-v1` (768 dim) - Balanced
- `paraphrase-MiniLM-L6-v2` (384 dim) - For paraphrase

```python
embedder = EmbeddingManager(model_name='all-MiniLM-L6-v2')
```

### LLM Configuration

```python
pipeline = RAGPipeline(
    lm_studio_url='http://localhost:1234/v1',
    temperature=0.7,      # 0.0 = deterministic, 1.0 = creative
    max_tokens=512,       # Max response length
    top_k=5               # Documents to retrieve
)
```

## Performance Tips

### Optimization

1. **Batch Processing**
   - Use batch embedding generation
   - Process multiple books at once

2. **Caching**
   - Cache embeddings once generated
   - Reuse vector DB searches

3. **Model Selection**
   - Use smaller models for speed
   - Use larger models for quality

4. **Top-K Adjustment**
   - Lower top_k for faster search (3-5)
   - Higher top_k for better context (10-20)

### Benchmarks

- **Embedding Generation**: 100-500 docs/sec (depends on model, hardware)
- **Vector Search**: < 100ms (ChromaDB), < 50ms (FAISS)
- **LLM Inference**: 5-15 seconds per query (depends on response length)
- **End-to-End Query**: 7-20 seconds total

## Troubleshooting

### LM Studio Connection Error

```
Error: Cannot connect to LM Studio
```

**Solution:**
1. Verify LM Studio is running
2. Check port 1234 is accessible
3. Verify model is loaded

```bash
curl http://localhost:1234/v1/models
```

### No Documents Retrieved

```
Warning: No documents retrieved
```

**Solutions:**
1. Ensure books are embedded: `POST /api/books/embed/`
2. Try broader query
3. Check collection exists in vector DB

### Embedding Generation Fails

```
Error: Failed to generate embeddings
```

**Solutions:**
1. Verify SentenceTransformers installed
2. Check available disk space
3. Verify torch is installed
4. Try smaller batch size

### Vector Search Returns No Results

```
Query returns empty results
```

**Solutions:**
1. Verify embeddings were generated
2. Try simpler query
3. Increase top_k parameter
4. Check ChromaDB/FAISS collection

### LLM Response Invalid

```
Error: LLM response parsing failed
```

**Solutions:**
1. Lower temperature to 0.1-0.3
2. Reduce max_tokens
3. Check LM Studio model loaded
4. Try different LM Studio model

## Next Steps

### Phase 4: Frontend Development
- React/Next.js UI
- Dashboard for book browsing
- Chat interface
- Search interface

### Optimization Opportunities
- Cache embeddings
- Implement embedding updates on book updates
- Add user feedback for relevance
- Implement personalization
- Add conversation history

### Production Deployment
- Use FAISS instead of ChromaDB
- Implement embedding caching
- Add load balancing
- Monitor LLM usage
- Implement rate limiting

## Files Summary

| File | Lines | Purpose |
|------|-------|---------|
| vector_store.py | 250+ | Vector DB abstraction |
| embedding_manager.py | 300+ | Embeddings & search |
| rag_pipeline.py | 250+ | RAG orchestration |
| views_rag.py | 300+ | Django views |
| **Total** | **1100+** | Complete RAG system |

## Testing the System

### Quick Test

```bash
# 1. Start all services
# 2. Add test books to database
# 3. Embed books
curl -X POST http://localhost:8000/api/books/embed/

# 4. Test search
curl "http://localhost:8000/api/books/search/?q=mystery"

# 5. Test chat
curl -X POST http://localhost:8000/api/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{"query":"What books do you have?"}'
```

## Summary

Phase 3 provides a complete, production-ready RAG implementation with:

✅ **Vector Database** - ChromaDB/FAISS support  
✅ **Embeddings** - SentenceTransformers integration  
✅ **RAG Pipeline** - Context retrieval + LLM generation  
✅ **Django API** - REST endpoints for chat and search  
✅ **Error Handling** - Comprehensive error management  
✅ **Documentation** - Full usage examples  

**Status**: Phase 3 Complete ✓

**Next**: Phase 4 - Frontend Development (React/Next.js)
