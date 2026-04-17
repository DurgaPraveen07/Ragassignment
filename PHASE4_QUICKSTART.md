# 🚀 Quick Start - Frontend in 5 Minutes

## Prerequisites

- Node.js 18+ installed
- Django backend running (`http://localhost:8000`)
- LM Studio running (or will add books manually)

## Step 1: Create Project (2 min)

```bash
npx create-next-app@latest document-intelligence-frontend --typescript --tailwind --eslint --app --import-alias '@/*' --no-git
cd document-intelligence-frontend
```

**When asked:**
- Use TypeScript? → **Yes**
- ESLint? → **Yes**
- Tailwind? → **Yes**
- `src/` directory? → **Yes**

## Step 2: Install Dependencies (1 min)

```bash
npm install axios react-icons clsx
echo "NEXT_PUBLIC_API_URL=http://localhost:8000/api" > .env.local
```

## Step 3: Add Component Files (1 min)

Create these files:

**`src/lib/api.ts`** - Copy entire content of FRONTEND_src_lib_api.ts

**`src/components/Dashboard.tsx`** - Copy entire content of FRONTEND_src_components_Dashboard.tsx

**`src/components/QnA.tsx`** - Copy entire content of FRONTEND_src_components_QnA.tsx

**`src/components/BookCard.tsx`** - Copy entire content of FRONTEND_src_components_BookCard.tsx

**`src/components/Navigation.tsx`** - Copy entire content of FRONTEND_src_components_Navigation.tsx

**`src/app/page.tsx`** - Copy entire content of FRONTEND_src_app_page.tsx

**`src/app/layout.tsx`** - Copy entire content of FRONTEND_src_app_layout.tsx

**`src/app/dashboard/page.tsx`** - Copy entire content of FRONTEND_src_app_dashboard_page.tsx

**`src/app/qna/page.tsx`** - Copy entire content of FRONTEND_src_app_qna_page.tsx

**`src/app/globals.css`** - Copy entire content of FRONTEND_src_app_globals.css

**`tailwind.config.ts`** - Copy entire content of FRONTEND_tailwind.config.ts

**`next.config.js`** - Copy entire content of FRONTEND_next.config.js

## Step 4: Start Server (1 min)

```bash
npm run dev
```

Open: **http://localhost:3000**

---

## Done! ✅

Your frontend is ready!

### What You Get

- 📚 **Dashboard** - Browse and search books
- 💬 **Q&A** - Ask questions, get AI answers
- 🎨 **Beautiful UI** - Responsive, modern design
- ⚡ **Fast Performance** - Next.js optimization

### First Steps

1. Go to http://localhost:3000/dashboard
2. See books displayed (or empty if no books added)
3. Go to http://localhost:3000/qna
4. Click "Generate Embeddings"
5. Ask a question!

### If Books Not Showing

1. Add books via Django admin: http://localhost:8000/admin
2. Or run scraper from Phase 2
3. Then refresh dashboard

### Troubleshooting

**"Can't reach backend"**
- Verify Django running: `http://localhost:8000`
- Check `.env.local` has correct URL
- Restart server: Stop and run `npm run dev` again

**"No embeddings"**
- Click "Generate Embeddings" button on Q&A page
- Wait for success message

**"Port 3000 in use"**
```bash
npm run dev -- -p 3001
```

---

## Full Documentation

- **Setup Details**: `PHASE4_SETUP.md`
- **Implementation**: `PHASE4_IMPLEMENTATION_GUIDE.md`
- **Frontend Docs**: `FRONTEND_README.md`

## Build for Production

```bash
npm run build
npm start
```

---

**🎉 Congratulations! Your Document Intelligence Platform is complete!**

**All 4 Phases Done:**
1. ✅ Backend (Django)
2. ✅ Scraper + AI
3. ✅ RAG System
4. ✅ **React Frontend**

**Next:** Deploy to the cloud! 🚀
