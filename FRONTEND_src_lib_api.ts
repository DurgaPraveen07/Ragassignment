// API utility functions for frontend

import axios, { AxiosInstance, AxiosError } from 'axios';

// API Configuration
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';
const API_TIMEOUT = parseInt(process.env.NEXT_PUBLIC_API_TIMEOUT || '30000');

// Create axios instance
const apiClient: AxiosInstance = axios.create({
  baseURL: API_BASE_URL,
  timeout: API_TIMEOUT,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Types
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

export interface BookListResponse {
  count: number;
  next: string | null;
  previous: string | null;
  results: Book[];
}

export interface ChatResponse {
  success: boolean;
  query: string;
  answer: string;
  sources: ChatSource[];
  retrieved_count: number;
  timestamp: string;
}

export interface ChatSource {
  id: string;
  title: string;
  author: string;
  genre: string;
  relevance: number;
}

export interface SearchResponse {
  success: boolean;
  query: string;
  result_count: number;
  results: Book[];
}

export interface EmbedResponse {
  success: boolean;
  embedded_count: number;
  message: string;
}

// Error handling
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

// Request interceptor
apiClient.interceptors.request.use(
  (config) => {
    console.log(`📤 Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('Request error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor
apiClient.interceptors.response.use(
  (response) => {
    console.log(`📥 Response: ${response.status} ${response.config.url}`);
    return response;
  },
  (error: AxiosError) => {
    const status = error.response?.status || 0;
    const message = (error.response?.data as any)?.detail || error.message;
    console.error(`❌ Error: ${status} ${message}`);
    return Promise.reject(new ApiError(status, message, error.response?.data));
  }
);

// API Methods

/**
 * Fetch all books
 */
export async function getBooks(page: number = 1, search?: string): Promise<BookListResponse> {
  try {
    const params: Record<string, any> = { page };
    if (search) params.search = search;

    const response = await apiClient.get<BookListResponse>('/books/', { params });
    return response.data;
  } catch (error) {
    console.error('Error fetching books:', error);
    throw error;
  }
}

/**
 * Fetch single book details
 */
export async function getBook(id: number): Promise<Book> {
  try {
    const response = await apiClient.get<Book>(`/books/${id}/`);
    return response.data;
  } catch (error) {
    console.error('Error fetching book:', error);
    throw error;
  }
}

/**
 * Search books by title or author
 */
export async function searchBooks(query: string, page: number = 1): Promise<BookListResponse> {
  try {
    const response = await apiClient.get<BookListResponse>('/books/', {
      params: { search: query, page },
    });
    return response.data;
  } catch (error) {
    console.error('Error searching books:', error);
    throw error;
  }
}

/**
 * Search using vector similarity
 */
export async function vectorSearch(query: string, topK: number = 5): Promise<SearchResponse> {
  try {
    const response = await apiClient.get<SearchResponse>('/books/search/', {
      params: { q: query, top_k: topK },
    });
    return response.data;
  } catch (error) {
    console.error('Error in vector search:', error);
    throw error;
  }
}

/**
 * Query the RAG chat endpoint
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
    console.error('Error in chat:', error);
    throw error;
  }
}

/**
 * Generate embeddings for books
 */
export async function generateEmbeddings(forceRegenerate: boolean = false): Promise<EmbedResponse> {
  try {
    const response = await apiClient.post<EmbedResponse>('/books/embed/', {
      force_regenerate: forceRegenerate,
    });
    return response.data;
  } catch (error) {
    console.error('Error generating embeddings:', error);
    throw error;
  }
}

/**
 * Health check - verify backend connection
 */
export async function healthCheck(): Promise<boolean> {
  try {
    const response = await apiClient.get('/books/', { params: { page: 1 } });
    return response.status === 200;
  } catch (error) {
    console.error('Health check failed:', error);
    return false;
  }
}

export default apiClient;
