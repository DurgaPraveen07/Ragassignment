# Document Intelligence Platform - Frontend

**Phase 4: React/Next.js Frontend with Tailwind CSS**

A modern, responsive frontend for the Document Intelligence Platform with:
- 📚 Dashboard for browsing books
- 🤖 AI-powered Q&A interface
- 🎨 Beautiful Tailwind CSS styling
- ⚡ Fast performance with Next.js 14+
- 🔌 Integration with Django REST API

## Quick Start

### 1. Prerequisites

- Node.js 18+ and npm
- Django backend running on `http://localhost:8000`
- LM Studio running on `http://localhost:1234`

### 2. Installation

```bash
# Create Next.js project
npx create-next-app@latest document-intelligence-frontend `
  --typescript --tailwind --eslint --app --import-alias '@/*' --no-git

cd document-intelligence-frontend

# Install dependencies
npm install axios react-icons clsx

# Create .env.local
echo "NEXT_PUBLIC_API_URL=http://localhost:8000/api" > .env.local
echo "NEXT_PUBLIC_API_TIMEOUT=30000" >> .env.local
```

### 3. Run Development Server

```bash
npm run dev
```

Visit: `http://localhost:3000`

## Project Structure

```
src/
├── app/
│   ├── page.tsx              # Home page
│   ├── layout.tsx            # Root layout
│   ├── globals.css           # Global styles
│   ├── dashboard/
│   │   └── page.tsx          # Dashboard page
│   └── qna/
│       └── page.tsx          # Q&A page
├── components/
│   ├── Dashboard.tsx         # Books dashboard
│   ├── QnA.tsx               # Q&A interface
│   ├── Navigation.tsx        # Navigation bar
│   └── BookCard.tsx          # Book card component
└── lib/
    └── api.ts                # API utilities
```

## Components

### Dashboard Component
- Displays all books from `/api/books/`
- Pagination (20 items per page)
- Search functionality
- Book cards with ratings and summaries
- Genre filtering

### QnA Component
- Generate embeddings button
- Chat interface
- Real-time message display
- Source attribution
- Loading states

### Navigation Component
- Top navigation bar
- Dashboard and Q&A links
- Active page highlighting
- GitHub link

### BookCard Component
- Book title, author, genre
- Star rating display
- Description and AI summary
- Review count
- Color-coded genres

## Features

### ✅ Implemented
- ✓ Book dashboard with pagination
- ✓ Advanced search
- ✓ Q&A chat interface
- ✓ Message history
- ✓ Source attribution
- ✓ Loading states
- ✓ Error handling
- ✓ Responsive design
- ✓ Tailwind CSS styling
- ✓ Type-safe API calls

### 🔮 Future Enhancements
- [ ] Dark mode toggle
- [ ] Book detail modal
- [ ] Chat export
- [ ] User favorites
- [ ] Advanced filters
- [ ] Sort options
- [ ] Keyboard shortcuts

## API Integration

### Backend Endpoints Used

```
GET  /api/books/                 # List books
GET  /api/books/?search=query    # Search books
GET  /api/books/search/?q=query  # Vector search
POST /api/chat/ask/              # Chat endpoint
POST /api/books/embed/           # Generate embeddings
```

### Environment Variables

```env
# Required
NEXT_PUBLIC_API_URL=http://localhost:8000/api

# Optional
NEXT_PUBLIC_API_TIMEOUT=30000    # Request timeout in ms
NODE_ENV=development              # development or production
```

## Usage

### 1. View Dashboard
```
1. Click "Explore Books" or navigate to /dashboard
2. Browse books with pagination
3. Search for specific books
4. Click book cards for details
```

### 2. Ask Questions
```
1. Click "Ask Questions" or navigate to /qna
2. Click "Generate Embeddings" first time
3. Type a question
4. Click "Send"
5. View AI answer with sources
```

### Example Queries
- "What mystery books are available?"
- "Recommend a good science fiction novel"
- "Do you have any romance books?"
- "Which books have 5-star ratings?"

## Styling with Tailwind CSS

### Color Scheme
- **Primary**: Blue (`#3b82f6`)
- **Secondary**: Purple (`#8b5cf6`)
- **Success**: Green
- **Error**: Red
- **Warning**: Yellow

### Components
- Cards with shadows and borders
- Gradient backgrounds
- Smooth transitions
- Responsive grid layouts
- Loading spinners
- Error messages

### Customization

Edit `tailwind.config.ts`:

```typescript
theme: {
  extend: {
    colors: {
      primary: '#3b82f6',
      secondary: '#8b5cf6',
    },
  },
}
```

## Development

### Commands

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linter
npm run lint

# Type check
npx tsc --noEmit
```

### Code Quality

- TypeScript for type safety
- ESLint for code quality
- Prettier for formatting
- React strict mode enabled

## Troubleshooting

### CORS Errors
**Problem**: Cannot connect to backend

**Solution**:
1. Verify Django is running: `http://localhost:8000/api/books/`
2. Check `.env.local` has correct URL
3. Django CORS must be enabled (already configured in Phase 1)

### Port Already in Use
**Problem**: Port 3000 already in use

**Solution**:
```bash
npm run dev -- -p 3001
```

### Backend Connection Failed
**Problem**: "Cannot reach backend" error

**Solution**:
1. Start Django: `python manage.py runserver`
2. Verify LM Studio running: `http://localhost:1234`
3. Check firewall not blocking port 8000

### Books Not Loading
**Problem**: Dashboard shows no books

**Solution**:
1. Add books to database
2. Generate embeddings: POST /api/books/embed/
3. Check Django admin: http://localhost:8000/admin

## Performance

### Optimization Tips

1. **Caching**: Next.js caches static content automatically
2. **Images**: Optimize with Next.js Image component
3. **Lazy Loading**: Components load on demand
4. **Compression**: Gzip enabled by default

### Metrics

- Page load time: < 2 seconds
- API response time: < 1 second
- Chat response time: 7-20 seconds (LM inference)

## Deployment

### To Production

```bash
# Build
npm run build

# Start
npm start

# Or use Vercel
vercel deploy
```

### Environment Setup

1. Create `.env.production`
2. Update API URL to production backend
3. Set `NODE_ENV=production`

### Deployment Platforms

- **Vercel**: Recommended for Next.js
- **Netlify**: Automatic deployments
- **Docker**: Containerized deployment
- **AWS**: EC2, Lambda, or S3+CloudFront

## Technologies Used

- **Next.js 14** - React framework
- **React 18** - UI library
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **React Icons** - Icon library

## Browser Support

- Chrome/Edge 90+
- Firefox 88+
- Safari 14+
- Mobile browsers (iOS Safari, Chrome Mobile)

## License

MIT License - See LICENSE file

## Support

For issues:
1. Check troubleshooting section
2. Review component docstrings
3. Check browser console (F12)
4. Verify backend is running

## Next Steps

1. ✅ Setup frontend
2. ✅ Start development server
3. ✅ Add books to database
4. ✅ Generate embeddings
5. ✅ Test dashboard
6. ✅ Test Q&A
7. ➡️ Deploy to production

---

**Status**: Phase 4 Frontend Complete ✓

**Project Status**: 
- Phase 1: ✅ Django Backend
- Phase 2: ✅ Scraper + AI
- Phase 3: ✅ RAG System
- Phase 4: ✅ **React Frontend**

**Complete Document Intelligence Platform Ready for Deployment!**
