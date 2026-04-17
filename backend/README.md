"""
==============================================
BACKEND - Document Intelligence Platform
==============================================

This folder contains all backend code for the Document Intelligence Platform.

Organized into logical modules for easy navigation:

1. DJANGO APP (django_app/)
2. RAG SYSTEM (rag_system/)
3. DATA SCRAPERS (scrapers/)
4. VECTOR DATABASE (vector_db/)

==============================================
FOLDER STRUCTURE
==============================================

backend/
├── django_app/                    # Django REST API
│   ├── models.py                 # Database models (Book, etc.)
│   ├── serializers.py            # Data validation & transformation
│   ├── views.py                  # API endpoints (GET, POST)
│   ├── views_rag.py              # RAG-specific endpoints
│   ├── urls.py                   # URL routing
│   ├── admin.py                  # Django admin configuration
│   └── apps.py                   # App configuration
│
├── rag_system/                    # RAG Pipeline
│   └── rag_pipeline.py           # Retrieval-Augmented Generation
│
├── scrapers/                      # Data Collection
│   └── book_scraper.py           # Web scraper for books
│
├── vector_db/                     # Vector Database
│   ├── embeddings.py             # Embedding generation
│   └── vector_store.py           # Vector storage & search
│
├── config/                        # Configuration
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Root URL config
│   └── wsgi.py                   # WSGI config
│
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
└── README.md                      # This file


==============================================
FILE DESCRIPTIONS
==============================================

DJANGO APP (django_app/)
========================

models.py
---------
Defines database schema using Django ORM
Key Models:
- Book: Core book metadata
  * title, author, description
  * rating, reviews, genre
  * embedding (vector)
  * timestamps (created_at, updated_at)

serializers.py
--------------
Converts models to JSON and validates input
Key Serializers:
- BookListSerializer: For list endpoints (minimal fields)
- BookDetailSerializer: For detail endpoints (all fields)
- BookCreateUpdateSerializer: For create/update with validation
- BookRecommendationSerializer: For recommendation endpoints

views.py
--------
Defines REST API endpoints
Key Endpoints:
- GET /api/books/: List all books (paginated)
- GET /api/books/<id>/: Get book details
- POST /api/books/: Create book
- PUT /api/books/<id>/: Update book
- DELETE /api/books/<id>/: Delete book
- GET /api/books/?search=q: Search books

views_rag.py
-----------
RAG-specific API endpoints
Key Endpoints:
- POST /api/chat/ask/: Query RAG system
- GET /api/books/search/: Vector similarity search
- POST /api/books/embed/: Generate embeddings

urls.py
-------
Maps URL patterns to views
Example:
- 'api/books/' -> BookViewSet.list
- 'api/books/<id>/' -> BookViewSet.retrieve
- 'api/chat/ask/' -> ChatViewSet.ask

admin.py
--------
Django admin interface configuration
Allows admin users to:
- Add/edit/delete books
- View statistics
- Manage data


RAG SYSTEM (rag_system/)
========================

rag_pipeline.py
---------------
Implements Retrieval-Augmented Generation
Purpose:
- Retrieve relevant documents based on query
- Provide context to LLM
- Generate answers using local LLM
- Return answer with source attribution

Key Functions:
- add_documents(): Add books to RAG
- query(): Submit question and get answer
- retrieve(): Get similar documents
- generate(): Generate answer from context

Usage:
>>> rag = RAGPipeline(lm_studio_url='http://localhost:1234')
>>> answer = rag.query("What books are about AI?")


DATA SCRAPERS (scrapers/)
=========================

book_scraper.py
---------------
Web scraper for collecting book data
Purpose:
- Scrape book information from websites
- Extract metadata (title, author, rating, etc.)
- Generate descriptions and summaries
- Classify genres

Supported Sources:
- Goodreads
- Amazon Books
- Google Books
- Other book APIs

Usage:
>>> scraper = BookScraper()
>>> books = scraper.scrape_category("Science Fiction")
>>> for book in books:
...     book.save()


VECTOR DATABASE (vector_db/)
=============================

embeddings.py
-------------
Generates vector embeddings for text
Purpose:
- Convert book descriptions to vectors
- Enable semantic similarity search
- Support RAG document retrieval

Model: SentenceTransformers (all-MiniLM-L6-v2)
Output: List of floats (384 dimensions)

Usage:
>>> embedder = EmbeddingGenerator()
>>> text = "Machine learning is AI..."
>>> embedding = embedder.embed(text)
>>> # embedding: [0.1, -0.2, 0.3, ...]

vector_store.py
---------------
Stores and searches embeddings
Purpose:
- Store embeddings in ChromaDB or FAISS
- Perform semantic search
- Find similar documents
- Support filtering and ranking

Usage:
>>> store = VectorStore()
>>> store.add_documents(books)
>>> results = store.search("AI books", top_k=5)


==============================================
API ENDPOINTS REFERENCE
==============================================

Books API
---------
GET /api/books/
  Query Parameters:
    - page: Page number (default: 1)
    - search: Search query
    - genre: Filter by genre
  Returns: Paginated list of books

GET /api/books/<id>/
  Returns: Single book with full details

POST /api/books/
  Body: {"title": "...", "author": "...", ...}
  Returns: Created book

PUT /api/books/<id>/
  Body: Updated book data
  Returns: Updated book

DELETE /api/books/<id>/
  Returns: Empty response (204)

Search & RAG API
---------------
GET /api/books/search/?q=...&top_k=5
  Purpose: Vector similarity search
  Returns: Top K similar books

POST /api/chat/ask/
  Body: {"query": "...", "top_k": 5}
  Returns: AI answer with sources

POST /api/books/embed/
  Purpose: Generate embeddings for RAG
  Returns: Status and count


==============================================
DATABASE MODELS
==============================================

Book Model
----------
Fields:
  - id (auto): Primary key
  - title (str, 500): Book title
  - author (str, 500): Book author
  - rating (float, 0-5): Star rating
  - reviews (int): Number of reviews
  - description (text): Full description
  - summary (text): AI-generated summary
  - genre (str, 200): Classified genre
  - book_url (str, unique): Source URL
  - embedding (json): Vector embedding
  - created_at (datetime): Creation timestamp
  - updated_at (datetime): Update timestamp

Indexes:
  - title: For searching
  - genre: For filtering
  - created_at: For ordering
  - author: For author search


==============================================
CONFIGURATION
==============================================

Settings (config/settings.py)
-----------------------------
Key Settings:
- DEBUG: Debug mode (True for development)
- DATABASES: Database configuration
- INSTALLED_APPS: Installed apps
- CORS_ALLOWED_ORIGINS: Allowed domains
- API_TIMEOUT: Request timeout
- EMBEDDING_MODEL: Model for embeddings
- LM_STUDIO_URL: Local LLM endpoint

Environment Variables:
  - DEBUG: Enable debug mode
  - DB_NAME: Database name
  - DB_USER: Database user
  - LM_STUDIO_URL: Local LLM endpoint
  - VECTOR_DB_PATH: ChromaDB path


==============================================
RUNNING THE BACKEND
==============================================

1. Install Dependencies
   $ pip install -r requirements.txt

2. Run Migrations
   $ python manage.py migrate

3. Create Superuser (Admin)
   $ python manage.py createsuperuser

4. Start Development Server
   $ python manage.py runserver

5. Access Admin
   $ Open http://localhost:8000/admin

6. Access API
   $ http://localhost:8000/api/books/


==============================================
DEVELOPMENT WORKFLOW
==============================================

Adding a New Endpoint
---------------------
1. Update models.py if needed
2. Update serializers.py for data validation
3. Add method to views.py or views_rag.py
4. Add URL pattern to urls.py
5. Test with curl or Postman
6. Add documentation

Debugging Tips
--------------
- Check Django logs: stdout/stderr
- Use Python debugger: import pdb; pdb.set_trace()
- Check database directly: python manage.py dbshell
- Verify API responses: use curl or Postman
- Check embeddings: embedding.shape should be (384,)

Performance Tips
---------------
- Use database indexes for search
- Cache embeddings after generation
- Use pagination to limit results
- Profile slow queries
- Monitor memory usage for large datasets


==============================================
TESTING
==============================================

Run Tests
---------
$ python manage.py test

Test Specific Module
--------------------
$ python manage.py test doc_intelligence.tests

Test with Coverage
------------------
$ coverage run --source='.' manage.py test
$ coverage report


==============================================
DEPLOYMENT
==============================================

Production Setup
----------------
1. Set DEBUG = False
2. Use PostgreSQL instead of SQLite
3. Configure allowed hosts
4. Set up static file serving
5. Use Gunicorn WSGI server
6. Set up Nginx reverse proxy
7. Use HTTPS/SSL

Deployment Command
------------------
$ gunicorn config.wsgi:application --bind 0.0.0.0:8000

Docker
------
$ docker build -t doc-intelligence-backend .
$ docker run -p 8000:8000 doc-intelligence-backend


==============================================
TROUBLESHOOTING
==============================================

Issue: No books showing in API
Solution: 
1. Check database has data: python manage.py shell
2. Add books via admin interface
3. Run scraper to fetch books

Issue: Embeddings not working
Solution:
1. Check vector DB running
2. Verify embedding model installed
3. Check disk space

Issue: RAG not returning results
Solution:
1. Generate embeddings: POST /api/books/embed/
2. Verify LM Studio running on localhost:1234
3. Check API logs for errors

Issue: Slow API response
Solution:
1. Add database indexes
2. Reduce pagination size
3. Cache responses
4. Profile queries


==============================================
USEFUL COMMANDS
==============================================

Django Shell
$ python manage.py shell

Add Sample Data
>>> from doc_intelligence.models import Book
>>> Book.objects.create(title="...", author="...", ...)

Generate Embeddings
>>> from rag.rag_pipeline import RAGPipeline
>>> rag = RAGPipeline()
>>> rag.regenerate_embeddings()

Flush Database
$ python manage.py flush

Reset Migrations
$ python manage.py migrate zero
$ python manage.py migrate


==============================================
DOCUMENTATION LINKS
==============================================

Django: https://docs.djangoproject.com/
DRF: https://www.django-rest-framework.org/
ChromaDB: https://docs.trychroma.com/
SentenceTransformers: https://www.sbert.net/
FastAPI: https://fastapi.tiangolo.com/


==============================================
SUPPORT & CONTACT
==============================================

For issues or questions:
1. Check this README
2. Review code comments
3. Check Django/DRF documentation
4. Open issue on GitHub


Created with ❤️ by Document Intelligence Team
Version 1.0 | Last Updated: 2024
"""
