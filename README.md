# 📚 Document Intelligence Platform

> An AI-powered book discovery platform with semantic search, RAG-based Q&A, and a stunning dark-mode UI.

[![Django](https://img.shields.io/badge/Django-4.2-092E20?style=flat&logo=django)](https://www.djangoproject.com/)
[![Next.js](https://img.shields.io/badge/Next.js-16-black?style=flat&logo=next.js)](https://nextjs.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat&logo=python)](https://python.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0-3178C6?style=flat&logo=typescript)](https://typescriptlang.org)

---

## 🖼️ Screenshots

### 📊 Book Dashboard
> Browse, search and filter the entire book collection with real-time stats.

![Book Dashboard](docs/screenshots/dashboard_header.png)

### 📚 Book Cards
> Each book card shows genre, star rating, review count, AI summary, and source link.

![Book Cards](docs/screenshots/dashboard_cards.png)

---

## ✨ Features

| Feature | Description |
|---|---|
| 📖 **Book Dashboard** | Paginated grid of books with live search, genre badges, and star ratings |
| 🤖 **AI Q&A (RAG)** | Ask natural language questions — AI retrieves relevant books and answers |
| 🔍 **Semantic Search** | Vector similarity search powered by SentenceTransformers + ChromaDB |
| ✨ **AI Summaries** | Auto-generated summaries for each book using local LLM |
| 🌙 **Dark Mode UI** | Glassmorphism design with gradient accents and micro-animations |
| ⚡ **Local LLM** | Runs entirely on-device via LM Studio — no cloud dependencies |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────┐
│                   FRONTEND (Next.js)                │
│  ┌──────────┐  ┌──────────┐  ┌───────────────────┐ │
│  │Dashboard │  │  Q&A     │  │   Navigation      │ │
│  │BookCards │  │  Chat    │  │   Dark UI         │ │
│  └──────────┘  └──────────┘  └───────────────────┘ │
└────────────────────────┬────────────────────────────┘
                         │ REST API
┌────────────────────────▼────────────────────────────┐
│                  BACKEND (Django)                   │
│  ┌──────────┐  ┌──────────┐  ┌───────────────────┐ │
│  │Books API │  │ RAG API  │  │   Vector DB       │ │
│  │  DRF     │  │  Chat    │  │  ChromaDB/FAISS   │ │
│  └──────────┘  └──────────┘  └───────────────────┘ │
│                         │                           │
│              ┌──────────▼──────────┐                │
│              │    LM Studio (LLM)  │                │
│              │  Local Inference    │                │
│              └─────────────────────┘                │
└─────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
ASSIGNMENT/
├── backend/                    # Django REST API
│   ├── django_app/
│   │   ├── models.py           # Book database model
│   │   ├── serializers.py      # DRF serializers
│   │   ├── views.py            # CRUD endpoints
│   │   ├── views_rag.py        # RAG / Chat endpoints
│   │   ├── pagination.py       # Custom pagination
│   │   └── urls.py             # URL routing
│   ├── rag_system/
│   │   └── rag_pipeline.py     # RAG pipeline
│   ├── vector_db/
│   │   ├── embeddings.py       # Embedding generation
│   │   └── vector_store.py     # ChromaDB / FAISS store
│   ├── scrapers/
│   │   └── book_scraper.py     # Web scraper
│   ├── config/
│   │   ├── settings.py         # Django settings
│   │   └── urls.py             # Root URL config
│   ├── manage.py
│   └── requirements.txt
│
├── frontend/                   # Next.js App
│   ├── components/
│   │   ├── Navigation.tsx      # Top nav bar
│   │   ├── Dashboard.tsx       # Book grid + search
│   │   ├── BookCard.tsx        # Individual book card
│   │   └── QnA.tsx             # AI chat interface
│   ├── pages/
│   │   ├── index.tsx           # Landing page
│   │   ├── dashboard/
│   │   └── qna/
│   ├── styles/
│   │   └── globals.css         # Design system + animations
│   └── lib/
│       └── api.ts              # API client
│
├── docs/
│   └── screenshots/            # UI screenshots
└── README.md
```

---

## 🚀 Quick Start

### Prerequisites

- **Python** 3.10+
- **Node.js** 18+
- **LM Studio** running at `http://localhost:1234`

---

### 1️⃣ Backend Setup

```bash
# Navigate to backend
cd backend

# Create & activate virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Run database migrations
python manage.py migrate

# (Optional) Create admin user
python manage.py createsuperuser

# Start Django server
python manage.py runserver
```

Backend runs at → **http://localhost:8000**

---

### 2️⃣ Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

Frontend runs at → **http://localhost:3000**

---

### 3️⃣ Using the App

1. **Open** http://localhost:3000 in your browser
2. **Explore** the Dashboard → browse all books
3. **Navigate** to Ask AI → click **Generate Embeddings**
4. **Ask** any question about the book collection

---

## 🌐 API Reference

### Books

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/books/` | List all books (paginated) |
| `GET` | `/api/books/?search=q` | Search by title/author |
| `GET` | `/api/books/<id>/` | Get book details |
| `POST` | `/api/books/` | Create a book |
| `PUT` | `/api/books/<id>/` | Update a book |
| `DELETE` | `/api/books/<id>/` | Delete a book |
| `GET` | `/api/books/top_rated/` | Get top-rated books |
| `GET` | `/api/books/by_genre/?genre=X` | Filter by genre |

### RAG / AI

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/api/chat/` | Ask a question (RAG Q&A) |
| `GET` | `/api/books/search/?q=X` | Vector similarity search |
| `POST` | `/api/books/embed/` | Generate embeddings for all books |

### Example — Ask a Question

```bash
curl -X POST http://localhost:8000/api/chat/ \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the best sci-fi books?", "top_k": 5}'
```

**Response:**
```json
{
  "success": true,
  "query": "What are the best sci-fi books?",
  "answer": "Based on the collection, the top sci-fi books are...",
  "sources": [
    { "id": 1, "title": "Dune", "author": "Frank Herbert", "genre": "Science Fiction", "relevance": 0.95 }
  ],
  "retrieved_count": 5,
  "timestamp": "2026-04-17T16:30:00Z"
}
```

---

## 🗄️ Database Model

```python
class Book(models.Model):
    title       = CharField(max_length=500)       # Book title
    author      = CharField(max_length=500)       # Author name
    rating      = FloatField(0.0–5.0)             # Star rating
    reviews     = IntegerField()                  # Review count
    description = TextField()                     # Full description
    summary     = TextField()                     # AI-generated summary
    genre       = CharField(max_length=200)       # Genre / category
    book_url    = URLField(unique=True)           # Source URL
    embedding   = JSONField()                     # Vector embedding (384-dim)
    created_at  = DateTimeField(auto_now_add=True)
    updated_at  = DateTimeField(auto_now=True)
```

---

## ⚙️ Environment Variables

Create a `.env` file in the `backend/` directory:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# LM Studio local LLM
LM_STUDIO_URL=http://localhost:1234

# Vector DB path
VECTOR_DB_PATH=./chroma_db

# API settings
API_TIMEOUT=30000
API_BASE_URL=http://localhost:8000/api
```

---

## 🛠️ Tech Stack

### Backend
| Tech | Purpose |
|------|---------|
| **Django 4.2** | Web framework & ORM |
| **Django REST Framework** | REST API |
| **SQLite / PostgreSQL** | Relational database |
| **SentenceTransformers** | Embedding generation |
| **ChromaDB / FAISS** | Vector similarity search |
| **LM Studio** | Local LLM inference |

### Frontend
| Tech | Purpose |
|------|---------|
| **Next.js 16** | React framework (Pages Router) |
| **TypeScript** | Type-safe JavaScript |
| **Tailwind CSS** | Utility-first CSS |
| **React Icons** | Icon library |

---

## 🔧 Troubleshooting

### Backend won't start
```bash
# Make sure venv is activated
venv\Scripts\activate
# Check dependencies installed
pip install -r requirements.txt
# Run migrations
python manage.py migrate
```

### Frontend module errors
```bash
# Clear Next.js cache
Remove-Item -Recurse -Force .next
npm run dev
```

### RAG not returning results
1. Make sure **LM Studio** is running at `http://localhost:1234`
2. Click **Generate Embeddings** in the Q&A page first
3. Check backend logs for errors

### No books in dashboard
```bash
# Add sample data via Django shell
python manage.py shell
>>> from django_app.models import Book
>>> Book.objects.create(title="Test Book", author="Author", description="...", book_url="https://example.com/1")
```

---

## 📈 Roadmap

- [ ] Add user authentication
- [ ] Book recommendations engine
- [ ] Export Q&A history
- [ ] Multi-language support
- [ ] Upload custom documents (PDF, EPUB)
- [ ] Batch import via CSV

---

## 📄 License

MIT License — feel free to use and modify.

---

<div align="center">
  Made with ❤️ by <strong>DurgaPraveen07</strong>
  <br/>
  <a href="https://github.com/DurgaPraveen07/Ragassignment">GitHub Repository</a>
</div>
