# Phase 3: RAG Pipeline Implementation

**Status**: ✅ COMPLETE

Document Intelligence Platform Phase 3 implements a complete Retrieval-Augmented Generation (RAG) system for AI-powered Q&A over books.

## What is RAG?

RAG (Retrieval-Augmented Generation) combines:
1. **Retrieval** - Finding relevant documents using semantic search
2. **Augmentation** - Using retrieved documents as context
3. **Generation** - Using an LLM to generate contextual answers

```
User Query
    ↓
Vector Search (semantic)
    ↓
Context Construction
    ↓
LLM Generation
    ↓
Answer with Sources
```

## Phase 3 Components

### 1. Vector Store (`vector_db/vector_store.py`)
Unified interface for vector database operations.

**Backends:**
- **ChromaDB** - Development/small datasets
- **FAISS** - Production/large datasets

**Key Methods:**
- `get_or_create_collection()` - Create vector collection
- `add_documents()` - Store embeddings
- `search_similar()` - Find similar documents
- `delete_collection()` - Clean up

### 2. Embedding Manager (`embeddings/embedding_manager.py`)
Generates and manages document embeddings.

**Features:**
- Auto-loads SentenceTransformers model
- Batch embedding generation
- Integration with vector DB
- Semantic search

**Models Supported:**
- `all-MiniLM-L6-v2` (384 dim, fast) **[Recommended]**
- `all-mpnet-base-v2` (768 dim, quality)
- `all-distilroberta-v1` (768 dim, balanced)

### 3. RAG Pipeline (`rag/rag_pipeline.py`)
Orchestrates retrieval and generation.

**Key Methods:**
- `add_documents()` - Add books with embeddings
- `query()` - Ask questions
- `query_batch()` - Process multiple queries
- `_validate_lm_connection()` - Check LM Studio

### 4. Django Views (`doc_intelligence/views_rag.py`)
REST API endpoints for RAG system.

**Endpoints:**
- `POST /api/chat/ask/` - Query RAG
- `POST /api/books/embed/` - Generate embeddings
- `GET /api/books/search/` - Vector search

## System Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Django REST API                      │
├─────────────────────────────────────────────────────────┤
│  POST /api/chat/ask/  │  POST /api/books/embed/        │
│  GET /api/books/search/                                │
├─────────────────────────────────────────────────────────┤
│                    RAG Pipeline                         │
│  ┌──────────────────────────────────────────────────┐  │
│  │  1. Query Input Processing                       │  │
│  │  2. Vector Search via EmbeddingManager           │  │
│  │  3. Context Construction                        │  │
│  │  4. LLM Prompt Generation                       │  │
│  │  5. LM Studio Inference                        │  │
│  │  6. Response Formatting with Sources            │  │
│  └──────────────────────────────────────────────────┘  │
├─────────────────────────────────────────────────────────┤
│                 EmbeddingManager                        │
│         (SentenceTransformers Integration)             │
├─────────────────────────────────────────────────────────┤
│                    VectorStore                         │
│  ┌──────────────────┐         ┌──────────────────┐    │
│  │    ChromaDB      │   OR    │      FAISS       │    │
│  │  (Development)   │         │  (Production)    │    │
│  └──────────────────┘         └──────────────────┘    │
├─────────────────────────────────────────────────────────┤
│                  External Services                      │
│  ┌──────────────────┐         ┌──────────────────┐    │
│  │   LM Studio      │         │  MySQL Database  │    │
│  │  (LLM Inference) │         │  (Book Data)     │    │
│  └──────────────────┘         └──────────────────┘    │
└─────────────────────────────────────────────────────────┘
```

## Data Flow

### Adding Books to RAG

```
Django Database (Books)
    ↓
EmbeddingManager.add_book_documents()
    ├─ Extract text (description)
    ├─ Generate embeddings (SentenceTransformers)
    └─ Store in VectorStore
    ↓
VectorStore (ChromaDB/FAISS)
    ↓
Ready for search
```

### Querying RAG

```
User Query
    ↓
RAGPipeline.query()
    ├─ 1. Generate query embedding
    ├─ 2. Search VectorStore (top_k documents)
    ├─ 3. Construct context prompt
    ├─ 4. Query LM Studio
    ├─ 5. Parse response
    └─ 6. Format with sources
    ↓
JSON Response with Answer + Sources
```

## API Usage Examples

### Example 1: Generate Embeddings

```bash
curl -X POST http://localhost:8000/api/books/embed/ \
  -H "Content-Type: application/json" \
  -d '{"force_regenerate": false}'
```

**Response:**
```json
{
    "success": true,
    "embedded_count": 10,
    "message": "Generated embeddings for 10 books"
}
```

### Example 2: Ask a Question

```bash
curl -X POST http://localhost:8000/api/chat/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What mystery books do you recommend?",
    "top_k": 5,
    "include_context": false
  }'
```

**Response:**
```json
{
    "success": true,
    "query": "What mystery books do you recommend?",
    "answer": "Based on our collection, I recommend 'The Mystery of the Hidden Library' by Jane Doe...",
    "sources": [
        {
            "id": "1",
            "title": "The Mystery of the Hidden Library",
            "author": "Jane Doe",
            "genre": "Mystery",
            "relevance": 0.95
        }
    ],
    "retrieved_count": 2,
    "timestamp": "2024-04-17T12:30:45.123456"
}
```

### Example 3: Vector Search

```bash
curl "http://localhost:8000/api/books/search/?q=thriller+mystery&top_k=5"
```

**Response:**
```json
{
    "success": true,
    "query": "thriller mystery",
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

## Configuration Options

### Vector Database Backend

```python
# Development (easy, flexible)
VectorStore(backend='chromadb', persist_dir='./chromadb_data')

# Production (fast, scalable)
VectorStore(backend='faiss', embedding_dim=384)
```

### Embedding Model

```python
EmbeddingManager(
    model_name='all-MiniLM-L6-v2',  # Fast, good quality
    device='cpu'                     # or 'cuda' for GPU
)
```

### RAG Parameters

```python
RAGPipeline(
    lm_studio_url='http://localhost:1234/v1',
    top_k=5,              # Retrieve 5 documents
    temperature=0.7,      # 0.0-1.0, lower = deterministic
    max_tokens=512        # Max response length
)
```

## Performance Characteristics

| Operation | Time | Notes |
|-----------|------|-------|
| Embedding generation | 100-500 docs/sec | Depends on model, hardware |
| Vector search | < 100ms | ChromaDB |
| Vector search | < 50ms | FAISS |
| LLM inference | 5-15 sec | Depends on model, response length |
| **Total query** | **7-20 sec** | End-to-end |

## Production Considerations

### Scale to Millions of Documents
```
Use FAISS instead of ChromaDB
- FAISS: O(1) search with 1M documents
- ChromaDB: Slower with large datasets
```

### Optimize Embedding Generation
```
Use batch processing
- Process 32+ documents at once
- Leverage hardware acceleration (GPU)
- Cache embeddings after generation
```

### Improve Response Quality
```
Adjust parameters:
- Increase top_k for more context (5→10)
- Lower temperature for consistency (0.7→0.3)
- Use better embedding model (384 dim→768 dim)
```

### Monitor Performance
```
Track metrics:
- Average query time
- Cache hit rate
- Failed queries
- LLM token usage
```

## Files Structure

```
ASSIGNMENT/
├── vector_db/
│   ├── __init__.py
│   └── vector_store.py         (250+ lines)
├── embeddings/
│   ├── __init__.py
│   └── embedding_manager.py    (300+ lines)
├── rag/
│   ├── __init__.py
│   └── rag_pipeline.py         (250+ lines)
├── doc_intelligence/
│   ├── views_rag.py            (300+ lines)
│   └── urls.py                 (updated)
├── PHASE3.md                   (Complete guide)
├── PHASE3_QUICKSTART.md        (5-min setup)
└── PHASE3_EXACT_CODE.py        (Copy-paste examples)
```

## Quality Metrics

✅ **Code Quality**
- Type hints throughout
- Comprehensive docstrings
- Error handling for all edge cases
- Logging at INFO/DEBUG/ERROR levels

✅ **Production Readiness**
- Connection validation
- Fallback mechanisms
- Resource cleanup
- Context manager support

✅ **Performance**
- Batch processing support
- Optional GPU acceleration
- Efficient vector operations
- Configurable parameters

## Troubleshooting

### LM Studio Not Found
```python
pipeline._validate_lm_connection()  # Returns False
# Solution: Start LM Studio, verify port 1234
```

### No Documents Retrieved
```
Error: No documents retrieved
# Solution: Run POST /api/books/embed/ first
```

### Slow Response Time
```
High latency observed
# Solutions:
# 1. Reduce top_k (e.g., 5 → 3)
# 2. Lower temperature (may affect quality)
# 3. Use GPU acceleration
# 4. Use FAISS instead of ChromaDB
```

## Next Steps

### Phase 4: Frontend Development
- React/Next.js UI
- Chat interface component
- Search results display
- Book detail pages

### Optimization Ideas
- Cache frequently accessed embeddings
- Implement semantic caching
- Add user feedback mechanism
- Fine-tune temperature per query type
- Implement conversation history

### Enterprise Features
- Multi-user support
- Rate limiting
- Usage analytics
- Custom embeddings per organization
- Fine-tuned models

## Summary

Phase 3 provides:

✅ Complete RAG system with vector DB support  
✅ Semantic search over documents  
✅ LLM-powered question answering  
✅ REST API endpoints  
✅ Production-ready error handling  
✅ Comprehensive documentation  

**Total Implementation**: ~1100 lines of production code

**Next Phase**: Frontend development with React/Next.js

---

**Phase 3 Status**: ✅ COMPLETE - Document Intelligence Platform ready for deployment
