# Quick Start Commands - Phase 1

## Copy-Paste Commands for Setup

### Step 1: Navigate to Project
```bash
cd c:\Users\durga\OneDrive\Desktop\ASSIGNMENT
```

### Step 2: Create & Activate Virtual Environment
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Configure MySQL Database
```bash
mysql -u root -p
```

Then in MySQL:
```sql
CREATE DATABASE document_intelligence;
CREATE USER 'doc_user'@'localhost' IDENTIFIED BY 'secure_password';
GRANT ALL PRIVILEGES ON document_intelligence.* TO 'doc_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### Step 5: Update .env file with database credentials
Edit `.env` file with:
```
DB_NAME=document_intelligence
DB_USER=doc_user
DB_PASSWORD=secure_password
DB_HOST=localhost
DB_PORT=3306
```

### Step 6: Create and Apply Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 7: Create Superuser
```bash
python manage.py createsuperuser
```

### Step 8: Run Development Server
```bash
python manage.py runserver 0.0.0.0:8000
```

### Step 9: Test API Endpoints
```bash
# In a new terminal (with venv activated):
curl http://localhost:8000/api/books/
curl http://localhost:8000/api/books/1/
curl http://localhost:8000/api/books/1/recommend/
```

## Admin Panel Access
- URL: http://localhost:8000/admin
- Username: admin (or your superuser name)
- Password: (your superuser password)

## API Documentation
- URL: http://localhost:8000/api/docs/

## Summary of Generated Files

### Backend Structure
- ✅ requirements.txt - All dependencies
- ✅ config/settings.py - Django settings
- ✅ config/urls.py - URL routing
- ✅ config/wsgi.py & asgi.py - Server config
- ✅ doc_intelligence/models.py - Book model
- ✅ doc_intelligence/serializers.py - DRF serializers
- ✅ doc_intelligence/views.py - API views with GET endpoints
- ✅ doc_intelligence/urls.py - App routing
- ✅ doc_intelligence/admin.py - Admin interface
- ✅ doc_intelligence/apps.py - App config
- ✅ manage.py - Django CLI
- ✅ .env - Environment configuration

### Documentation
- ✅ SETUP.md - Complete setup guide
- ✅ COMMANDS.md - This quick reference

## What's Included in Phase 1

### API Endpoints (Implemented)
✅ GET /api/books/ - List all books with filtering
✅ GET /api/books/<id>/ - Get book details
✅ GET /api/books/<id>/recommend/ - Get recommendations (placeholder)
✅ POST /api/books/process/ - Create book (placeholder for full processing)

### Database Schema
✅ Complete Book model with all required fields
✅ Database indexing on frequently queried fields
✅ Proper field validation and constraints
✅ Admin interface for book management

### Features
✅ Full REST API with DRF
✅ CORS configured for frontend
✅ Environment-based configuration
✅ Comprehensive error handling
✅ Pagination support
✅ Search & filtering capabilities
✅ Modular serializers for different use cases

## Ready for Phase 2
The backend is now ready for:
- Selenium scraper integration
- LM Studio AI processing
- ChromaDB/FAISS vector embeddings
- Frontend React/Next.js development
