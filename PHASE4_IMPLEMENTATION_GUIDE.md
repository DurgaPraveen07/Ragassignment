# Phase 4 Complete Implementation Guide

## Overview

Phase 4 provides a complete React/Next.js frontend for the Document Intelligence Platform with:
- Modern, responsive UI with Tailwind CSS
- Dashboard for browsing books
- AI-powered Q&A interface
- Full integration with Django backend

## Setup Instructions

### Step 1: Install Node.js

Download from: https://nodejs.org/ (LTS version 18+)

Verify installation:
```bash
node --version
npm --version
```

### Step 2: Create Next.js Project

**One-liner setup:**

```bash
npx create-next-app@latest document-intelligence-frontend --typescript --tailwind --eslint --app --import-alias '@/*' --no-git
```

**When prompted:**
- TypeScript: Yes
- ESLint: Yes  
- Tailwind CSS: Yes
- `src/` directory: Yes
- App Router: Yes
- Import alias: Yes

### Step 3: Install Additional Dependencies

```bash
cd document-intelligence-frontend

# Install API client and utilities
npm install axios react-icons clsx

# Optional: form handling
npm install react-hook-form
```

### Step 4: Create Environment Configuration

Create `.env.local` file:

```bash
cat > .env.local << EOF
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_API_TIMEOUT=30000
EOF
```

### Step 5: Copy Component Files

Create the following files in your project:

**`src/lib/api.ts`**
- Copy from FRONTEND_src_lib_api.ts

**`src/components/Dashboard.tsx`**
- Copy from FRONTEND_src_components_Dashboard.tsx

**`src/components/QnA.tsx`**
- Copy from FRONTEND_src_components_QnA.tsx

**`src/components/BookCard.tsx`**
- Copy from FRONTEND_src_components_BookCard.tsx

**`src/components/Navigation.tsx`**
- Copy from FRONTEND_src_components_Navigation.tsx

**`src/app/page.tsx`**
- Copy from FRONTEND_src_app_page.tsx

**`src/app/layout.tsx`**
- Copy from FRONTEND_src_app_layout.tsx

**`src/app/dashboard/page.tsx`**
- Copy from FRONTEND_src_app_dashboard_page.tsx

**`src/app/qna/page.tsx`**
- Copy from FRONTEND_src_app_qna_page.tsx

**`src/app/globals.css`**
- Copy from FRONTEND_src_app_globals.css

**`tailwind.config.ts`**
- Copy from FRONTEND_tailwind.config.ts

**`next.config.js`**
- Copy from FRONTEND_next.config.js

### Step 6: Verify Installation

```bash
# Run type checking
npx tsc --noEmit

# Run linter
npm run lint
```

## Running the Application

### Terminal 1: Start Backend

```bash
cd c:\Users\durga\OneDrive\Desktop\ASSIGNMENT
python manage.py runserver
```

Output should show: `Starting development server at http://127.0.0.1:8000/`

### Terminal 2: Start LM Studio

```bash
# If installed globally
lmstudio

# Or open LM Studio app and ensure model is loaded
```

Verify at: `http://localhost:1234`

### Terminal 3: Start Frontend

```bash
cd c:\Users\durga\OneDrive\Desktop\document-intelligence-frontend
npm run dev
```

Output should show: `Local: http://localhost:3000`

## Accessing the Application

1. **Home Page**: http://localhost:3000
2. **Dashboard**: http://localhost:3000/dashboard
3. **Q&A**: http://localhost:3000/qna

## First-Time Workflow

### 1. Verify Backend Connection

1. Open http://localhost:3000/dashboard
2. Should see "Loading books..."
3. Books will display once loaded

If you see errors:
- Check Django running on port 8000
- Check `.env.local` has correct API URL
- Open DevTools (F12) → Console for error details

### 2. Add Books to Database

Use Django admin:

1. Go to http://localhost:8000/admin
2. Login (admin/password)
3. Click "Books"
4. Click "Add Book +"
5. Fill in book details
6. Save

Or use the API endpoints (see Phase 2 documentation)

### 3. Generate Embeddings

1. Go to http://localhost:3000/qna
2. Click "Generate Embeddings" button
3. Wait for completion message
4. Should show: "✓ Generated embeddings for N books"

### 4. Test Dashboard

1. Go to http://localhost:3000/dashboard
2. Should see list of books
3. Try searching for books
4. Click pagination to browse

### 5. Test Q&A

1. Go to http://localhost:3000/qna
2. Try asking: "What books do you have?"
3. Wait for AI response (5-20 seconds)
4. Should see answer with sources

## File Structure

After setup, your project should have:

```
document-intelligence-frontend/
├── src/
│   ├── app/
│   │   ├── page.tsx
│   │   ├── layout.tsx
│   │   ├── globals.css
│   │   ├── dashboard/
│   │   │   └── page.tsx
│   │   └── qna/
│   │       └── page.tsx
│   ├── components/
│   │   ├── Dashboard.tsx
│   │   ├── QnA.tsx
│   │   ├── BookCard.tsx
│   │   └── Navigation.tsx
│   └── lib/
│       └── api.ts
├── public/
├── .env.local
├── .env.example
├── tailwind.config.ts
├── next.config.js
├── package.json
├── tsconfig.json
├── eslint.config.js
└── README.md
```

## Component Overview

### Dashboard Component

**Features:**
- Display paginated list of books
- Search functionality
- Filter by genre
- Sort options
- Statistics display

**Props:**
None (uses hooks internally)

**Data Source:**
`GET /api/books/`

**States:**
- `books`: Book array
- `loading`: Loading state
- `error`: Error message
- `page`: Current page
- `search`: Search query

### QnA Component

**Features:**
- Chat interface
- Embedding generation
- Message history
- Source attribution
- Loading indicators

**Props:**
None (uses hooks internally)

**Data Source:**
- `POST /api/chat/ask/`
- `POST /api/books/embed/`

**States:**
- `messages`: Chat messages
- `query`: Input query
- `loading`: Loading state
- `embeddingStatus`: Embedding generation status

## API Integration

### Health Check

The app automatically checks backend connection. If offline:
- Dashboard shows error message
- Q&A shows error message
- Check Django is running

### Request Flow

```
User Input
    ↓
API Utility (api.ts)
    ↓
Axios Client
    ↓
Django Backend
    ↓
Response → Component → UI Update
```

### Available API Functions

```typescript
// Books
getBooks(page: number, search?: string)
searchBooks(query: string, page: number)
vectorSearch(query: string, topK: number)

// Chat
chatWithRAG(query: string, topK: number, includeContext: boolean)

// Embeddings
generateEmbeddings(forceRegenerate: boolean)

// Health
healthCheck()
```

## Styling Guide

### Color Palette

- **Blue**: Primary actions (`#3b82f6`)
- **Purple**: Secondary/Q&A (`#8b5cf6`)
- **Green**: Success states
- **Red**: Errors
- **Gray**: Neutral backgrounds

### Responsive Breakpoints

- **Mobile**: < 640px (sm)
- **Tablet**: 640px - 1024px (md, lg)
- **Desktop**: > 1024px (xl)

### Custom Classes

```css
/* Line clamping (limit text lines) */
.line-clamp-1  /* 1 line */
.line-clamp-2  /* 2 lines */
.line-clamp-3  /* 3 lines */

/* Custom animations */
.animate-fade-in  /* Fade in effect */
```

## Performance Optimization

### Built-in Optimizations
- Image optimization
- Code splitting
- Minification
- Compression

### Additional Tips
1. Use React DevTools for profiling
2. Monitor Network tab in DevTools
3. Check Lighthouse scores
4. Implement virtual scrolling for large lists

## Debugging

### Browser DevTools (F12)

1. **Console Tab**
   - Check for JavaScript errors
   - See API request logs
   - Check for CORS issues

2. **Network Tab**
   - Verify API requests completing
   - Check response status codes
   - Monitor request timings

3. **Application Tab**
   - Check environment variables loaded
   - Verify localStorage data

### Common Errors

**"Cannot reach backend"**
- Solution: Ensure Django running on port 8000

**"Connection refused"**
- Solution: Check firewall isn't blocking ports

**"Books not loading"**
- Solution: Add books to database first

**"No embeddings generated"**
- Solution: Click "Generate Embeddings" button

## Production Deployment

### Build for Production

```bash
npm run build
npm start
```

### Deployment Options

1. **Vercel** (Recommended)
   ```bash
   npm install -g vercel
   vercel deploy
   ```

2. **Netlify**
   - Connect GitHub repo
   - Auto-deploys on push

3. **Docker**
   ```dockerfile
   FROM node:18-alpine
   WORKDIR /app
   COPY . .
   RUN npm install
   RUN npm run build
   CMD ["npm", "start"]
   ```

4. **Manual Server**
   ```bash
   npm run build
   npm start
   ```

### Environment Variables for Production

```env
NEXT_PUBLIC_API_URL=https://your-api.com/api
NODE_ENV=production
```

## Troubleshooting

### Q: "Cannot GET /"
**A**: Make sure dev server is running (`npm run dev`)

### Q: "Books not showing in dashboard"
**A**: 
1. Add books to database
2. Verify Django running
3. Check DevTools Console for errors

### Q: "Chat returning no results"
**A**:
1. Click "Generate Embeddings" first
2. Verify LM Studio is running
3. Check question is clear and specific

### Q: "Slow performance"
**A**:
1. Check Network tab in DevTools
2. Verify backend response times
3. Close other browser tabs
4. Clear browser cache

## Development Workflow

### Making Changes

1. Edit component files
2. Browser auto-refreshes (Fast Refresh)
3. Check console for errors
4. Test functionality

### Adding New Features

1. Create new component
2. Import in relevant page
3. Add API calls if needed
4. Style with Tailwind
5. Test with real data

### Building for Production

```bash
npm run build
npm start
```

## Resources

- **Next.js Docs**: https://nextjs.org/docs
- **React Docs**: https://react.dev
- **Tailwind CSS**: https://tailwindcss.com
- **Axios**: https://axios-http.com
- **React Icons**: https://react-icons.github.io

## Summary

✅ **Phase 4 Complete** - Full frontend implementation with:
- Modern React components
- Real-time API integration
- Beautiful Tailwind styling
- Production-ready code
- Complete documentation

✅ **Full Project Complete**:
- Phase 1: Django Backend ✓
- Phase 2: Scraper + AI ✓
- Phase 3: RAG System ✓
- Phase 4: React Frontend ✓

**Next**: Deploy to production!

---

Created with ❤️ by GitHub Copilot
