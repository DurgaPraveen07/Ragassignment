/**
 * ==============================================
 * FRONTEND - Document Intelligence Platform
 * ==============================================
 * 
 * React/Next.js application for the intelligent book platform
 * 
 * Organized into logical modules:
 * 1. COMPONENTS (React components)
 * 2. PAGES (Next.js pages and routes)
 * 3. LIB (API utilities and hooks)
 * 4. CONFIG (Tailwind, Next.js config)
 * 5. STYLES (Global CSS)
 * 
 * This README explains the folder structure and how to work with the code.
 * 
 * ==============================================
 * FOLDER STRUCTURE
 * ==============================================
 * 
 * frontend/
 * ├── components/                    # React UI Components
 * │   ├── Dashboard.tsx             # Book listing component
 * │   ├── QnA.tsx                   # Chat interface component
 * │   ├── BookCard.tsx              # Individual book display
 * │   └── Navigation.tsx            # Top navigation bar
 * │
 * ├── pages/                         # Next.js Pages
 * │   ├── page.tsx                  # Home page (/)
 * │   ├── layout.tsx                # Root layout wrapper
 * │   ├── dashboard/
 * │   │   └── page.tsx              # Dashboard page (/dashboard)
 * │   └── qna/
 * │       └── page.tsx              # Q&A page (/qna)
 * │
 * ├── lib/                           # Utilities & Helpers
 * │   ├── api.ts                    # Axios client & API functions
 * │   ├── hooks.ts                  # Custom React hooks
 * │   └── utils.ts                  # Helper utilities
 * │
 * ├── config/                        # Configuration Files
 * │   ├── tailwind.config.ts        # Tailwind CSS config
 * │   ├── next.config.js            # Next.js config
 * │   └── tsconfig.json             # TypeScript config
 * │
 * ├── styles/                        # Global CSS
 * │   ├── globals.css               # Global styles
 * │   └── animations.css            # Animation definitions
 * │
 * ├── public/                        # Static assets
 * │   ├── images/                   # Image files
 * │   └── icons/                    # Icon files
 * │
 * ├── .env.local                     # Environment variables (dev)
 * ├── .env.example                   # Environment template
 * ├── package.json                   # Dependencies & scripts
 * └── README.md                      # This file
 * 
 * 
 * ==============================================
 * COMPONENT DESCRIPTIONS
 * ==============================================
 * 
 * COMPONENTS (components/)
 * =======================
 * 
 * Dashboard.tsx
 * Purpose:
 *   Display paginated list of books with search functionality
 *   Main landing page for browsing books
 * 
 * Features:
 *   - Paginated display (20 books per page)
 *   - Real-time search by title/author
 *   - Statistics display
 *   - Responsive grid (1-3 columns)
 *   - Loading and error states
 * 
 * Props: None (uses hooks internally)
 * 
 * State:
 *   - books: Book[] - current page books
 *   - loading: boolean - loading state
 *   - error: string | null - error message
 *   - page: number - current page (1-based)
 *   - totalCount: number - total books
 *   - search: string - search query
 * 
 * API Calls:
 *   - getBooks(page, search) - fetch books
 * 
 * Example:
 *   import Dashboard from '@/components/Dashboard'
 *   export default function DashboardPage() {
 *     return <Dashboard />
 *   }
 * 
 * 
 * QnA.tsx
 * Purpose:
 *   Chat interface for asking questions about books
 *   Uses RAG to provide intelligent answers with sources
 * 
 * Features:
 *   - Chat message interface with history
 *   - One-click embedding generation
 *   - Source attribution with relevance scores
 *   - Auto-scroll to latest message
 *   - Loading indicators
 * 
 * Props: None
 * 
 * State:
 *   - messages: Message[] - chat history
 *   - query: string - input field value
 *   - loading: boolean - waiting for response
 *   - embeddingStatus: 'idle' | 'loading' | 'success' | 'error'
 * 
 * API Calls:
 *   - chatWithRAG(query, topK) - submit question
 *   - generateEmbeddings() - generate embeddings
 * 
 * Example:
 *   import QnA from '@/components/QnA'
 *   export default function QnAPage() {
 *     return <QnA />
 *   }
 * 
 * 
 * BookCard.tsx
 * Purpose:
 *   Display individual book as a card
 *   Shows metadata, rating, genre, summary
 * 
 * Features:
 *   - Genre color coding
 *   - Star rating display
 *   - AI summary preview
 *   - Review count
 *   - External link
 * 
 * Props:
 *   - book: Book - book object from API
 * 
 * Example:
 *   import BookCard from '@/components/BookCard'
 *   <BookCard book={bookData} />
 * 
 * 
 * Navigation.tsx
 * Purpose:
 *   Top navigation bar with routing
 *   Always visible across all pages
 * 
 * Features:
 *   - Sticky positioning
 *   - Active page highlighting
 *   - Links to Dashboard, Q&A, GitHub
 *   - Responsive mobile menu
 * 
 * Example:
 *   import Navigation from '@/components/Navigation'
 *   <Navigation />
 * 
 * 
 * ==============================================
 * PAGES (pages/)
 * ==============================================
 * 
 * page.tsx (Home Page)
 * Purpose: Landing page with features and CTA
 * Route: /
 * 
 * Content:
 *   - Hero section with headline
 *   - Features overview (3 cards)
 *   - How it works (4 steps)
 *   - Tech stack display
 *   - Call-to-action buttons
 * 
 * Buttons:
 *   - "Explore Books" -> /dashboard
 *   - "Ask Questions" -> /qna
 * 
 * 
 * layout.tsx (Root Layout)
 * Purpose: Wrapper for all pages
 * Provides: Navigation, metadata, global styles
 * 
 * Contents:
 *   - <Navigation /> (sticky header)
 *   - {children} (page content)
 *   - Global styles
 * 
 * 
 * dashboard/page.tsx
 * Purpose: Dashboard page wrapper
 * Route: /dashboard
 * Renders: <Dashboard /> component
 * 
 * 
 * qna/page.tsx
 * Purpose: Q&A page wrapper
 * Route: /qna
 * Renders: <QnA /> component
 * 
 * 
 * ==============================================
 * UTILITIES & HELPERS (lib/)
 * ==============================================
 * 
 * api.ts
 * Purpose: Centralized API communication layer
 * 
 * Features:
 *   - Axios client configuration
 *   - Request/response interceptors
 *   - Error handling with custom ApiError
 *   - Type-safe API functions
 *   - Logging for debugging
 * 
 * API Functions:
 *   - getBooks(page, search): Get paginated books
 *   - getBook(id): Get single book
 *   - searchBooks(query, page): Search books
 *   - vectorSearch(query, topK): Vector similarity search
 *   - chatWithRAG(query, topK): Query RAG system
 *   - generateEmbeddings(force): Generate embeddings
 *   - healthCheck(): Check backend connection
 * 
 * Types:
 *   - Book: Single book data
 *   - BookListResponse: Paginated book list
 *   - ChatResponse: RAG answer with sources
 *   - ChatSource: Source book with relevance
 *   - SearchResponse: Search results
 *   - EmbedResponse: Embedding generation status
 * 
 * Example Usage:
 *   import { getBooks, chatWithRAG } from '@/lib/api'
 *   
 *   // Fetch books
 *   const response = await getBooks(1, 'Python')
 *   console.log(response.results)  // Array of books
 *   
 *   // Chat with RAG
 *   const answer = await chatWithRAG('Best AI books?')
 *   console.log(answer.answer)     // AI response
 *   console.log(answer.sources)    // Referenced books
 * 
 * 
 * hooks.ts
 * Purpose: Custom React hooks for common patterns
 * 
 * Common Hooks:
 *   - useBooks(): Fetch and cache books
 *   - useBool(): Boolean toggle state
 *   - useDebounce(): Debounced state
 *   - useAsync(): Async state management
 * 
 * 
 * utils.ts
 * Purpose: Helper utilities
 * 
 * Common Functions:
 *   - formatDate(): Format date/time
 *   - truncateText(): Truncate long text
 *   - getGenreColor(): Get genre badge color
 *   - getRatingColor(): Get rating badge color
 * 
 * 
 * ==============================================
 * CONFIGURATION (config/)
 * ==============================================
 * 
 * tailwind.config.ts
 * Purpose: Tailwind CSS customization
 * 
 * Customizations:
 *   - Colors: primary blue, secondary purple
 *   - Fonts: Inter system font
 *   - Animations: fade-in, slide-in
 *   - Spacing: extended scale
 * 
 * Usage:
 *   - Use predefined color names in className
 *   - Example: bg-primary-500, text-secondary-600
 * 
 * 
 * next.config.js
 * Purpose: Next.js configuration
 * 
 * Features:
 *   - CORS headers for API requests
 *   - Image optimization
 *   - React strict mode
 * 
 * 
 * ==============================================
 * STYLING (styles/)
 * ==============================================
 * 
 * globals.css
 * Purpose: Global styles and Tailwind directives
 * 
 * Contents:
 *   - @tailwind directives (base, components, utilities)
 *   - Custom scrollbar styling
 *   - Global animations
 *   - Focus states
 *   - Selection color
 * 
 * 
 * ==============================================
 * ENVIRONMENT CONFIGURATION
 * ==============================================
 * 
 * .env.local (Development)
 * Variables:
 *   NEXT_PUBLIC_API_URL: http://localhost:8000/api
 *   NEXT_PUBLIC_API_TIMEOUT: 30000
 * 
 * .env.example (Template)
 * Use this as template for new environments
 * 
 * Usage:
 *   - Copy to .env.local
 *   - Update values for your environment
 *   - Variables starting with NEXT_PUBLIC_ exposed to browser
 *   - Variables without prefix only on server
 * 
 * 
 * ==============================================
 * PROJECT DEPENDENCIES
 * ==============================================
 * 
 * Core Framework:
 *   - react@18.2+: UI library
 *   - next@14+: React framework
 *   - typescript@5.3+: Type safety
 * 
 * Styling:
 *   - tailwindcss@3.3+: Utility CSS framework
 *   - postcss@8.4+: CSS processor
 *   - autoprefixer@10.4+: CSS prefixes
 * 
 * HTTP Client:
 *   - axios@1.6+: HTTP requests
 * 
 * UI Components:
 *   - react-icons@5.0+: Icon library
 * 
 * Utilities:
 *   - clsx@2.0+: Class name utility
 * 
 * Development:
 *   - eslint: Code linting
 *   - typescript: Type checking
 * 
 * 
 * ==============================================
 * RUNNING THE PROJECT
 * ==============================================
 * 
 * Development Server
 * $ npm run dev
 * Opens: http://localhost:3000
 * 
 * Production Build
 * $ npm run build
 * $ npm start
 * 
 * Type Checking
 * $ npm run type-check
 * 
 * Linting
 * $ npm run lint
 * 
 * 
 * ==============================================
 * DEVELOPMENT WORKFLOW
 * ==============================================
 * 
 * Adding a New Component
 * 1. Create file in components/
 * 2. Export React component
 * 3. Add JSDoc comments
 * 4. Define TypeScript interfaces for props
 * 5. Import and use in pages
 * 
 * Example:
 *   // components/MyComponent.tsx
 *   interface MyComponentProps {
 *     title: string;
 *     onAction: () => void;
 *   }
 *   
 *   export default function MyComponent({ title, onAction }: MyComponentProps) {
 *     return (
 *       <div>
 *         <h1>{title}</h1>
 *         <button onClick={onAction}>Click me</button>
 *       </div>
 *     )
 *   }
 * 
 * 
 * Adding a New Page
 * 1. Create directory in pages/
 * 2. Create page.tsx file
 * 3. Import layout and components
 * 4. Export React component
 * 5. Route automatically available
 * 
 * Example:
 *   // pages/mypage/page.tsx
 *   import MyComponent from '@/components/MyComponent'
 *   
 *   export default function MyPage() {
 *     return <MyComponent title="My Page" />
 *   }
 *   // Accessible at /mypage
 * 
 * 
 * Making API Calls
 * 1. Import from @/lib/api
 * 2. Use in useEffect or event handler
 * 3. Handle loading and error states
 * 4. Type responses with interfaces
 * 
 * Example:
 *   import { getBooks } from '@/lib/api'
 *   
 *   useEffect(() => {
 *     const fetchData = async () => {
 *       try {
 *         const data = await getBooks(1)
 *         setBooks(data.results)
 *       } catch (error) {
 *         setError('Failed to fetch')
 *       }
 *     }
 *     fetchData()
 *   }, [])
 * 
 * 
 * Debugging Tips
 * - Check browser console (F12) for errors
 * - Use React DevTools browser extension
 * - Check Network tab in DevTools for API calls
 * - Use console.log() for debugging
 * - Check terminal for build/lint errors
 * 
 * 
 * ==============================================
 * FOLDER NAMING CONVENTIONS
 * ==============================================
 * 
 * Components:
 *   - PascalCase: components/Dashboard.tsx
 *   - Name describes purpose: BookCard, Navigation
 * 
 * Pages:
 *   - lowercase directory: pages/dashboard/
 *   - page.tsx inside: pages/dashboard/page.tsx
 * 
 * Files:
 *   - TypeScript: .ts for utilities, .tsx for React
 *   - CSS: .css for stylesheets
 *   - Config: .config.ts for configuration
 * 
 * 
 * ==============================================
 * BEST PRACTICES
 * ==============================================
 * 
 * Code Organization
 * ✓ Keep components small and focused
 * ✓ Move shared logic to hooks or utils
 * ✓ Use meaningful variable names
 * ✓ Add JSDoc comments to functions
 * 
 * State Management
 * ✓ Use useState for local component state
 * ✓ Lift state up only when necessary
 * ✓ Use useCallback for memoized functions
 * ✓ Use useEffect for side effects
 * 
 * API Communication
 * ✓ Use centralized api.ts for all calls
 * ✓ Handle loading and error states
 * ✓ Provide user feedback for actions
 * ✓ Use proper error messages
 * 
 * Styling
 * ✓ Use Tailwind utilities first
 * ✓ Avoid inline styles
 * ✓ Keep CSS in globals.css or components
 * ✓ Use responsive design classes
 * 
 * Performance
 * ✓ Use React.memo for expensive components
 * ✓ Lazy load images and large components
 * ✓ Minimize re-renders with useMemo
 * ✓ Code split at route level
 * 
 * 
 * ==============================================
 * TROUBLESHOOTING
 * ==============================================
 * 
 * Issue: Backend API not responding
 * Solution:
 *   1. Check Django server running (http://localhost:8000)
 *   2. Verify .env.local has correct API_URL
 *   3. Check CORS enabled in Django
 *   4. Check network tab in DevTools
 * 
 * Issue: Components not updating
 * Solution:
 *   1. Check useEffect dependencies
 *   2. Verify state updates in React DevTools
 *   3. Check for missing key props in lists
 *   4. Verify API responses in Network tab
 * 
 * Issue: Styles not applying
 * Solution:
 *   1. Verify Tailwind classes are correct
 *   2. Check tailwind.config.ts includes paths
 *   3. Restart dev server
 *   4. Check CSS file is imported in layout.tsx
 * 
 * Issue: TypeScript errors
 * Solution:
 *   1. Check interface definitions match API
 *   2. Run npm run type-check
 *   3. Check for typos in prop names
 *   4. Verify imports use correct paths
 * 
 * 
 * ==============================================
 * DEPLOYMENT
 * ==============================================
 * 
 * Vercel (Recommended)
 * 1. Push code to GitHub
 * 2. Connect repo to Vercel
 * 3. Set environment variables
 * 4. Deploy button - automatic
 * 
 * Self-hosted
 * 1. Build: npm run build
 * 2. Start: npm start
 * 3. Setup reverse proxy (Nginx)
 * 4. Configure SSL/HTTPS
 * 
 * Docker
 * 1. Create Dockerfile
 * 2. Build: docker build -t app .
 * 3. Run: docker run -p 3000:3000 app
 * 
 * 
 * ==============================================
 * USEFUL COMMANDS
 * ==============================================
 * 
 * Development
 * $ npm install        # Install dependencies
 * $ npm run dev        # Start dev server
 * $ npm run build      # Production build
 * $ npm start          # Start production server
 * 
 * Maintenance
 * $ npm run lint       # Run linter
 * $ npm run type-check # Check TypeScript
 * $ npm run format     # Format code
 * $ npm update         # Update dependencies
 * 
 * 
 * ==============================================
 * DOCUMENTATION
 * ==============================================
 * 
 * Next.js: https://nextjs.org/docs
 * React: https://react.dev
 * TypeScript: https://www.typescriptlang.org/docs/
 * Tailwind CSS: https://tailwindcss.com/docs
 * Axios: https://axios-http.com/docs
 * React Icons: https://react-icons.github.io/react-icons/
 * 
 * 
 * ==============================================
 * SUPPORT
 * ==============================================
 * 
 * For questions or issues:
 * 1. Check this README
 * 2. Review code comments
 * 3. Check Next.js/React documentation
 * 4. Open issue on GitHub
 * 
 * 
 * Created with ❤️ by Document Intelligence Team
 * Version 1.0 | Last Updated: 2024
 */
