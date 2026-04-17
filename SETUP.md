# Document Intelligence Platform - Phase 1 Setup Guide

## Project Structure

```
ASSIGNMENT/
├── config/                      # Django project configuration
│   ├── __init__.py
│   ├── settings.py             # Django settings
│   ├── urls.py                 # URL routing
│   ├── wsgi.py                 # WSGI application
│   └── asgi.py                 # ASGI application (async)
├── doc_intelligence/           # Django app for books
│   ├── __init__.py
│   ├── models.py               # Book model
│   ├── serializers.py          # DRF serializers
│   ├── views.py                # API views
│   ├── urls.py                 # App URL routing
│   ├── admin.py                # Django admin
│   ├── apps.py                 # App configuration
│   └── migrations/             # Database migrations (auto-generated)
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── .env                        # Environment variables (not in git)
└── README.md                   # Documentation
```

## Prerequisites

- **Python 3.10+**
- **MySQL Server** (running locally or remotely)
- **pip** (Python package manager)
- **virtualenv** or **venv** (for Python virtual environment)

## Setup Steps

### 1. Create and Activate Virtual Environment

```bash
# Navigate to project directory
cd c:\Users\durga\OneDrive\Desktop\ASSIGNMENT

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# For Linux/Mac:
# source venv/bin/activate
```

### 2. Install Python Dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

### 3. Configure MySQL Database

```bash
# Ensure MySQL is running, then create the database:

mysql -u root -p
# Enter your MySQL password

# In MySQL prompt:
CREATE DATABASE document_intelligence;
CREATE USER 'doc_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON document_intelligence.* TO 'doc_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 4. Configure Environment Variables

Edit `.env` file with your settings:

```env
DEBUG=True
SECRET_KEY=django-insecure-your-random-secret-key
DB_NAME=document_intelligence
DB_USER=doc_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=3306
```

### 5. Apply Django Migrations

```bash
# Navigate to project root (where manage.py is located)
cd c:\Users\durga\OneDrive\Desktop\ASSIGNMENT

# Create migrations for the Book model
python manage.py makemigrations

# Apply migrations to the database
python manage.py migrate
```

### 6. Create Django Superuser (Admin)

```bash
python manage.py createsuperuser

# Enter:
# Username: admin
# Email: admin@example.com
# Password: (choose a strong password)
```

### 7. Collect Static Files (Optional for development)

```bash
python manage.py collectstatic --noinput
```

### 8. Run Development Server

```bash
python manage.py runserver 0.0.0.0:8000

# Or specific port:
# python manage.py runserver 8000
```

## API Endpoints

Once the server is running, access:

- **Admin Interface**: http://localhost:8000/admin
- **API Root**: http://localhost:8000/api/
- **API Documentation**: http://localhost:8000/api/docs/
- **Books List**: http://localhost:8000/api/books/
- **Book Detail**: http://localhost:8000/api/books/1/
- **Book Recommendations**: http://localhost:8000/api/books/1/recommend/

## Testing GET Endpoints

### Using cURL

```bash
# Get all books
curl http://localhost:8000/api/books/

# Get all books with search filter
curl "http://localhost:8000/api/books/?search=django"

# Get all books filtered by genre
curl "http://localhost:8000/api/books/?genre=fiction"

# Get book by ID
curl http://localhost:8000/api/books/1/

# Get book recommendations
curl http://localhost:8000/api/books/1/recommend/?limit=5
```

### Using Python requests

```python
import requests

# Get all books
response = requests.get('http://localhost:8000/api/books/')
print(response.json())

# Get specific book
response = requests.get('http://localhost:8000/api/books/1/')
print(response.json())

# Get recommendations
response = requests.get('http://localhost:8000/api/books/1/recommend/?limit=5')
print(response.json())
```

## Database Schema

The `Book` model includes:

| Field | Type | Description |
|-------|------|-------------|
| id | AutoField | Primary key |
| title | CharField(500) | Book title |
| author | CharField(500) | Author name |
| rating | FloatField | Star rating (0-5) |
| reviews | IntegerField | Number of reviews |
| description | TextField | Full description |
| summary | TextField | AI-generated summary |
| genre | CharField(200) | AI-classified genre |
| book_url | URLField | Source URL (unique) |
| embedding | JSONField | Vector embedding |
| created_at | DateTimeField | Creation timestamp |
| updated_at | DateTimeField | Last update timestamp |

## Troubleshooting

### Port Already in Use
```bash
python manage.py runserver 8001
```

### MySQL Connection Error
```bash
# Verify MySQL is running
# Windows: Check Services → MySQL80
# Update DB credentials in .env file
```

### Module Import Errors
```bash
# Ensure virtual environment is activated
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

### Migration Errors
```bash
# Reset migrations (development only!)
python manage.py migrate doc_intelligence zero
python manage.py makemigrations
python manage.py migrate
```

## Next Steps (Phase 2)

- Implement Selenium scraper for book details
- Integrate LM Studio for AI insights (summary & genre)
- Implement ChromaDB/FAISS vector embeddings
- Build RAG pipeline for intelligent queries
- Develop React/Next.js frontend

## Notes

- Models use best practices: indexing on frequently queried fields, proper validation
- Serializers are modular for different use cases
- ViewSet uses automatic routing via DRF routers
- All endpoints include comprehensive docstrings
- Environment variables configured for security
- CORS enabled for frontend integration
