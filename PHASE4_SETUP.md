# Phase 4: Frontend Setup - Next.js + Tailwind CSS

## Quick Setup (5 minutes)

### Step 1: Create Next.js Project

```bash
# Navigate to parent directory
cd c:\Users\durga\OneDrive\Desktop

# Create Next.js app with TypeScript and Tailwind
npx create-next-app@latest document-intelligence-frontend `
  --typescript `
  --tailwind `
  --eslint `
  --app `
  --import-alias '@/*' `
  --no-git

# Navigate to project
cd document-intelligence-frontend
```

**Choices when prompted:**
- TypeScript: Yes
- ESLint: Yes
- Tailwind CSS: Yes
- `src/` directory: Yes
- App Router: Yes
- Import alias (@/*): Yes
- Prisma: No
- Git: No

### Step 2: Install Dependencies

```bash
# Install API client and additional utilities
npm install axios
npm install react-icons
npm install clsx

# Optional: For better form handling
npm install react-hook-form
```

### Step 3: Environment Setup

Create `.env.local` file in the project root:

```env
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_API_TIMEOUT=30000
```

### Step 4: Run Development Server

```bash
npm run dev
```

Visit: `http://localhost:3000`

---

## Detailed Setup with Commands

### Full Installation Script

**For Windows PowerShell:**

```powershell
# 1. Create Next.js project
Write-Host "Creating Next.js project..." -ForegroundColor Green
npx create-next-app@latest document-intelligence-frontend `
  --typescript `
  --tailwind `
  --eslint `
  --app `
  --import-alias '@/*' `
  --no-git

cd document-intelligence-frontend

# 2. Install additional dependencies
Write-Host "Installing dependencies..." -ForegroundColor Green
npm install axios react-icons clsx

# 3. Create .env.local
Write-Host "Creating environment configuration..." -ForegroundColor Green
@"
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXT_PUBLIC_API_TIMEOUT=30000
"@ | Out-File .env.local -Encoding utf8

# 4. Verify installation
Write-Host "Verifying installation..." -ForegroundColor Green
npm list axios react-icons

Write-Host "Setup complete! Run 'npm run dev' to start" -ForegroundColor Green
```

**For Command Prompt (CMD):**

```cmd
@echo off
echo Creating Next.js project...
call npx create-next-app@latest document-intelligence-frontend ^
  --typescript ^
  --tailwind ^
  --eslint ^
  --app ^
  --import-alias @/* ^
  --no-git

cd document-intelligence-frontend

echo Installing dependencies...
call npm install axios react-icons clsx

echo Creating environment configuration...
(
echo NEXT_PUBLIC_API_URL=http://localhost:8000/api
echo NEXT_PUBLIC_API_TIMEOUT=30000
) > .env.local

echo Verification complete. Run 'npm run dev' to start
```

---

## Project Structure After Setup

```
document-intelligence-frontend/
├── src/
│   ├── app/
│   │   ├── page.tsx              # Home page
│   │   ├── layout.tsx            # Root layout
│   │   ├── globals.css           # Global styles
│   │   ├── dashboard/
│   │   │   └── page.tsx          # Dashboard page
│   │   └── qna/
│   │       └── page.tsx          # Q&A page
│   ├── components/
│   │   ├── Dashboard.tsx         # Dashboard component
│   │   ├── QnA.tsx               # Q&A component
│   │   ├── Navigation.tsx        # Navigation bar
│   │   ├── BookCard.tsx          # Book card component
│   │   └── Chat.tsx              # Chat interface
│   ├── lib/
│   │   ├── api.ts                # API utilities
│   │   └── types.ts              # TypeScript types
│   └── hooks/
│       ├── useBooks.ts           # Books data hook
│       └── useChat.ts            # Chat hook
├── .env.local                     # Environment variables
├── package.json
├── tailwind.config.ts
├── tsconfig.json
├── next.config.js
└── README.md
```

---

## Dependency Versions

The setup will install:

```json
{
  "dependencies": {
    "next": "latest",
    "react": "^18",
    "react-dom": "^18",
    "axios": "^1.6.0",
    "react-icons": "^5.0.0",
    "clsx": "^2.0.0"
  },
  "devDependencies": {
    "typescript": "^5",
    "tailwindcss": "^3",
    "postcss": "^8",
    "autoprefixer": "^10"
  }
}
```

---

## Verify Setup

### 1. Check Node.js Version

```bash
node --version    # Should be >= 18.17
npm --version     # Should be >= 9
```

### 2. Test Environment Variables

Create `src/lib/test-env.ts`:

```typescript
export function testEnv() {
  console.log('API URL:', process.env.NEXT_PUBLIC_API_URL);
  console.log('API Timeout:', process.env.NEXT_PUBLIC_API_TIMEOUT);
}
```

### 3. Build Test

```bash
npm run build
npm run start
```

---

## API Configuration

### Backend URL

Default: `http://localhost:8000/api`

To change, edit `.env.local`:

```env
NEXT_PUBLIC_API_URL=http://your-backend-url/api
```

### Available Endpoints

- `GET /books/` - List all books
- `POST /chat/ask/` - Send question to RAG
- `GET /books/search/?q=query` - Search books

---

## Development Workflow

### Terminal 1: Django Backend

```bash
cd c:\Users\durga\OneDrive\Desktop\ASSIGNMENT
python manage.py runserver
```

### Terminal 2: Next.js Frontend

```bash
cd c:\Users\durga\OneDrive\Desktop\document-intelligence-frontend
npm run dev
```

### Terminal 3: LM Studio (if needed)

```bash
lmstudio
```

---

## Troubleshooting

### Issue: `npx: command not found`
**Solution:** Reinstall Node.js from https://nodejs.org/

### Issue: Port 3000 already in use
```bash
# Use different port
npm run dev -- -p 3001
```

### Issue: CORS errors
**Solution:** Backend already has CORS enabled. If errors persist:

Update Django `config/settings.py`:

```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:3001",
]
```

### Issue: Cannot connect to backend
**Solution:** Verify:
1. Django running: `http://localhost:8000/api/books/`
2. `.env.local` has correct URL
3. No firewall blocking port 8000

---

## Next Steps

1. ✅ Run setup commands above
2. ✅ Verify frontend loads at `http://localhost:3000`
3. ✅ Check backend connection: Open DevTools (F12) → Console
4. ✅ Add books to database
5. ✅ Generate embeddings: `POST /api/books/embed/`
6. ✅ Test Dashboard: View books
7. ✅ Test QnA: Ask a question

---

## Common Commands

```bash
# Start development server
npm run dev

# Build for production
npm run build

# Start production server
npm start

# Run linter
npm run lint

# Run type checking
npx tsc --noEmit

# Clean install dependencies
rm -r node_modules
npm install
```

---

## Resources

- **Next.js Docs:** https://nextjs.org/docs
- **Tailwind CSS:** https://tailwindcss.com/docs
- **Axios:** https://axios-http.com/docs
- **React Icons:** https://react-icons.github.io/react-icons/

---

**Status:** Ready to start Phase 4 Frontend Development ✓

**Next:** Follow the setup commands above and then create the components
