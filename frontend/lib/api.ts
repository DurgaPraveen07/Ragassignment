/**
 * ===========================================
 * API UTILITIES - Frontend Data Layer
 * ===========================================
 * 
 * This file provides all API communication for the frontend.
 * 
 * Responsibilities:
 * 1. Centralized Axios configuration
 * 2. Type-safe API endpoints (TypeScript interfaces)
 * 3. Request/response interceptors for logging
 * 4. Error handling with custom ApiError class
 * 5. Data transformation utilities
 * 
 * Usage Pattern:
 * import { getBooks, chatWithRAG } from '@/lib/api'
 * 
 * const books = await getBooks(1, 'Python')
 * const chat = await chatWithRAG('What is machine learning?')
 * 
 * Author: Document Intelligence Frontend Team
 * Version: 1.0
 */

import axios, { AxiosInstance, AxiosError } from 'axios';

// ========================================
// 1. CONFIGURATION
// ========================================

/**
 * API Base URL from environment variables
 * Development: http://localhost:8000/api
 * Production: https://api.yourdomain.com/api
 */
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

/**
 * Request timeout in milliseconds
 * Default: 30 seconds (30000ms)
 * Increase for slow networks
 */
const API_TIMEOUT = parseInt(process.env.NEXT_PUBLIC_API_TIMEOUT || '30000');

// ========================================
// 2. AXIOS INSTANCE
// ========================================

/**
 * Centralized Axios instance for all API calls
 * Configuration includes:
 * - baseURL: API endpoint
 * - timeout: Request timeout
 * - headers: Default headers (Content-Type)
 */
const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: API_TIMEOUT,
  headers: {
    'Content-Type': 'application/json',
  },
});

// ========================================
// 3. TYPE DEFINITIONS (TypeScript Interfaces)
// ========================================

/**
 * Book Interface - Represents a single book
 * 
 * Properties:
 * - id: Unique identifier from database
 * - title: Book title/name
 * - author: Book author(s)
 * - description: Full text description
 * - summary: AI-generated brief summary
 * - genre: Machine-classified genre
 * - rating: Star rating (0-5)
 * - reviews: Number of reviews
 * - book_url: Source/external URL
 * - created_at: Creation timestamp (ISO format)
 * - updated_at: Last update timestamp (ISO format)
 * 
 * Example:
 * {
 *   id: 1,
 *   title: "Python for Beginners",
 *   author: "John Smith",
 *   rating: 4.5,
 *   genre: "Programming",
 *   ...
 * }
 */
export interface Book {
  id: number;
  title: string;
  author: string;
  description: string;
  summary: string;
  genre: string;
  rating: number;
  reviews: number;
  book_url: string;
  created_at: string;
  updated_at: string;
}

/**
 * BookListResponse - Response for book list endpoint
 * 
 * Properties:
 * - count: Total number of books in database
 * - next: URL to next page (pagination)
 * - previous: URL to previous page (pagination)
 * - results: Array of Book objects for current page
 * 
 * Example:
 * {
 *   count: 150,
 *   next: "http://api.../books/?page=2",
 *   previous: null,
 *   results: [{ Book }, { Book }, ...]
 * }
 */
export interface BookListResponse {
  count: number;
  next: string | null;
  previous: string | null;
  results: Book[];
}

/**
 * ChatResponse - Response from RAG chat endpoint
 * 
 * Properties:
 * - success: Whether the query was successful
 * - query: Original user query
 * - answer: AI-generated answer
 * - sources: Array of source books used to generate answer
 * - retrieved_count: Number of documents retrieved for context
 * - timestamp: When the response was generated
 * 
 * Example:
 * {
 *   success: true,
 *   query: "What is machine learning?",
 *   answer: "Machine learning is a subset of AI...",
 *   sources: [
 *     {
 *       id: "book-123",
 *       title: "ML Basics",
 *       author: "Jane Doe",
 *       genre: "AI",
 *       relevance: 0.95
 *     }
 *   ],
 *   retrieved_count: 5,
 *   timestamp: "2024-01-15T10:30:00Z"
 * }
 */
export interface ChatResponse {
  success: boolean;
  query: string;
  answer: string;
  sources: ChatSource[];
  retrieved_count: number;
  timestamp: string;
}

/**
 * ChatSource - A single source document in chat response
 * 
 * Properties:
 * - id: Source document ID
 * - title: Document title (e.g., book title)
 * - author: Document author
 * - genre: Document category/genre
 * - relevance: Similarity score (0-1), 1=perfect match
 * 
 * Used in: ChatResponse.sources array
 * Displayed in: Q&A component, Source Attribution section
 */
export interface ChatSource {
  id: string;
  title: string;
  author: string;
  genre: string;
  relevance: number; // 0-1, higher = more relevant
}

/**
 * SearchResponse - Response from vector search endpoint
 * 
 * Properties:
 * - success: Whether search was successful
 * - query: Original search query
 * - result_count: Number of results returned
 * - results: Array of Book results
 * 
 * Used for: Semantic/vector similarity search
 */
export interface SearchResponse {
  success: boolean;
  query: string;
  result_count: number;
  results: Book[];
}

/**
 * EmbedResponse - Response from embedding generation endpoint
 * 
 * Properties:
 * - success: Whether embedding succeeded
 * - embedded_count: Number of documents embedded
 * - message: Status/status message
 * 
 * Used for: Embedding generation progress
 */
export interface EmbedResponse {
  success: boolean;
  embedded_count: number;
  message: string;
}

// ========================================
// 4. ERROR HANDLING
// ========================================

/**
 * Custom Error Class for API Errors
 * 
 * Extends the built-in Error class with additional properties
 * for API-specific error handling.
 * 
 * Properties:
 * - status: HTTP status code (e.g., 404, 500)
 * - message: Error message from server or client
 * - data: Full response data from server
 * 
 * Usage:
 * try {
 *   const books = await getBooks()
 * } catch (error) {
 *   if (error instanceof ApiError) {
 *     if (error.status === 404) {
 *       console.log('Not found')
 *     }
 *   }
 * }
 */
export class ApiError extends Error {
  constructor(
    public status: number,
    public message: string,
    public data?: unknown
  ) {
    super(message);
    this.name = 'ApiError';
  }
}

// ========================================
// 5. INTERCEPTORS (Request/Response Logging)
// ========================================

/**
 * Request Interceptor
 * Logs outgoing API requests for debugging
 * 
 * Usage:
 * Automatically called for every request
 * 
 * Logged information:
 * - Request method (GET, POST, etc.)
 * - URL
 * - Emoji indicator (📤)
 * 
 * Example output:
 * 📤 Request: GET /api/books/?page=1
 * 📤 Request: POST /api/chat/ask/
 */
apiClient.interceptors.request.use(
  (config) => {
    // Log request information
    console.log(`📤 Request: ${config.method?.toUpperCase()} ${config.url}`);
    
    // Additional: You could add auth tokens here
    // if (token) {
    //   config.headers.Authorization = `Bearer ${token}`
    // }
    
    return config;
  },
  (error) => {
    console.error('❌ Request Error:', error);
    return Promise.reject(error);
  }
);

/**
 * Response Interceptor
 * Logs incoming responses and handles errors
 * 
 * Logged information:
 * - Response status code (200, 201, 404, etc.)
 * - URL that was called
 * - Error status and message (if error)
 * 
 * Example output:
 * 📥 Response: 200 /api/books/
 * ❌ Error: 404 Not Found
 */
apiClient.interceptors.response.use(
  (response) => {
    // Log successful response
    console.log(`📥 Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error: AxiosError) => {
    // Extract error information
    const status = error.response?.status || 0;
    const message = (error.response?.data as any)?.detail || error.message;
    
    // Log error
    console.error(`❌ Error: ${status} ${message}`);
    
    // Convert to custom ApiError
    return Promise.reject(new ApiError(status, message, error.response?.data));
  }
);

// ========================================
// 6. API METHODS
// ========================================

/**
 * GET /api/books/
 * Fetch all books with pagination and optional search
 * 
 * Parameters:
 * - page: Page number (1-based index), default = 1
 * - search: Optional search query (searches title, author, genre)
 * 
 * Returns: BookListResponse with paginated books
 * 
 * Usage:
 * const books = await getBooks(1)              // Page 1
 * const searched = await getBooks(1, 'Python') // Page 1, search
 * 
 * Throws: ApiError if request fails
 */
export async function getBooks(page: number = 1, search?: string): Promise<BookListResponse> {
  try {
    // Build query parameters
    const params: Record<string, any> = { page };
    if (search) params.search = search;

    // Make API request
    const response = await apiClient.get<BookListResponse>('/books/', { params });
    return response.data;
  } catch (error) {
    console.error('❌ Error fetching books:', error);
    throw error;
  }
}

/**
 * GET /api/books/:id/
 * Fetch details for a single book
 * 
 * Parameters:
 * - id: Book ID from database
 * 
 * Returns: Single Book object with all fields
 * 
 * Usage:
 * const book = await getBook(123)
 * 
 * Throws: ApiError if book not found (404)
 */
export async function getBook(id: number): Promise<Book> {
  try {
    const response = await apiClient.get<Book>(`/books/${id}/`);
    return response.data;
  } catch (error) {
    console.error('❌ Error fetching book:', error);
    throw error;
  }
}

/**
 * GET /api/books/?search=...
 * Search books by title, author, or genre (text search)
 * 
 * Parameters:
 * - query: Search query string
 * - page: Page number for pagination (default = 1)
 * 
 * Returns: BookListResponse with matching books
 * 
 * Usage:
 * const results = await searchBooks('Python programming')
 * 
 * Note: This is keyword search, see vectorSearch for semantic search
 */
export async function searchBooks(query: string, page: number = 1): Promise<BookListResponse> {
  try {
    const response = await apiClient.get<BookListResponse>('/books/', {
      params: { search: query, page },
    });
    return response.data;
  } catch (error) {
    console.error('❌ Error searching books:', error);
    throw error;
  }
}

/**
 * GET /api/books/search/?q=...&top_k=...
 * Vector/semantic similarity search
 * 
 * Uses AI embeddings to find semantically similar books
 * More intelligent than keyword search
 * 
 * Parameters:
 * - query: Search query (any natural language)
 * - topK: Number of results to return (default = 5)
 * 
 * Returns: SearchResponse with similar books
 * 
 * Usage:
 * const similar = await vectorSearch('machine learning basics', 5)
 * 
 * Note: Requires embeddings to be generated first
 */
export async function vectorSearch(query: string, topK: number = 5): Promise<SearchResponse> {
  try {
    const response = await apiClient.get<SearchResponse>('/books/search/', {
      params: { q: query, top_k: topK },
    });
    return response.data;
  } catch (error) {
    console.error('❌ Error in vector search:', error);
    throw error;
  }
}

/**
 * POST /api/chat/ask/
 * Query the RAG (Retrieval-Augmented Generation) system
 * 
 * Combines retrieval (search) + generation (LLM) to answer questions
 * about the books in the database.
 * 
 * Parameters:
 * - query: User question about the books
 * - topK: Number of documents to retrieve (default = 5)
 * - includeContext: Include retrieved documents in response (default = false)
 * 
 * Returns: ChatResponse with answer and sources
 * 
 * Usage:
 * const response = await chatWithRAG("What are the best machine learning books?")
 * console.log(response.answer)      // AI answer
 * console.log(response.sources)     // Source books
 * 
 * Flow:
 * 1. User asks a question
 * 2. System converts question to embedding
 * 3. System searches for similar book descriptions
 * 4. System sends top results to LLM with question
 * 5. LLM generates contextual answer
 * 6. System returns answer + source books
 */
export async function chatWithRAG(
  query: string,
  topK: number = 5,
  includeContext: boolean = false
): Promise<ChatResponse> {
  try {
    const response = await apiClient.post<ChatResponse>('/chat/ask/', {
      query,
      top_k: topK,
      include_context: includeContext,
    });
    return response.data;
  } catch (error) {
    console.error('❌ Error in chat:', error);
    throw error;
  }
}

/**
 * POST /api/books/embed/
 * Generate/regenerate vector embeddings for all books
 * 
 * Embeddings are required for semantic search and RAG
 * This should be called once after adding books
 * 
 * Parameters:
 * - forceRegenerate: Force regenerate even if already embedded (default = false)
 * 
 * Returns: EmbedResponse with status
 * 
 * Usage:
 * // First time setup
 * await generateEmbeddings()
 * 
 * // Force regenerate if needed
 * await generateEmbeddings(true)
 * 
 * Note: This may take time depending on number of books
 * Long operation - consider showing progress to user
 */
export async function generateEmbeddings(forceRegenerate: boolean = false): Promise<EmbedResponse> {
  try {
    const response = await apiClient.post<EmbedResponse>('/books/embed/', {
      force_regenerate: forceRegenerate,
    });
    return response.data;
  } catch (error) {
    console.error('❌ Error generating embeddings:', error);
    throw error;
  }
}

/**
 * Health Check - Verify backend connection
 * 
 * Simple endpoint to check if backend is responding
 * Useful for:
 * - Connection validation on app load
 * - Monitoring backend status
 * - Debugging connectivity issues
 * 
 * Returns: boolean (true if connected, false if not)
 * 
 * Usage:
 * const isHealthy = await healthCheck()
 * if (!isHealthy) {
 *   showError('Backend server is offline')
 * }
 * 
 * Note: Doesn't throw - returns false if unreachable
 */
export async function healthCheck(): Promise<boolean> {
  try {
    const response = await apiClient.get('/books/', { params: { page: 1 } });
    return response.status === 200;
  } catch (error) {
    console.error('❌ Health check failed:', error);
    return false;
  }
}

// ========================================
// 7. EXPORT
// ========================================

/**
 * Export the configured Axios instance
 * Can be used for custom API calls if needed
 */
export default apiClient;
