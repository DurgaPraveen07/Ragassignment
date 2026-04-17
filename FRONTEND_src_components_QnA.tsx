// src/components/QnA.tsx

'use client';

import { useState, useRef, useEffect } from 'react';
import { chatWithRAG, ChatResponse, generateEmbeddings } from '@/lib/api';
import { FiSend, FiLoader } from 'react-icons/fi';
import { BiError, BiCheckCircle } from 'react-icons/bi';

interface Message {
  id: string;
  type: 'user' | 'assistant';
  content: string;
  timestamp: string;
  sources?: any[];
  error?: string;
}

export default function QnA() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [embeddingStatus, setEmbeddingStatus] = useState<'idle' | 'loading' | 'success' | 'error'>('idle');
  const [embeddingMessage, setEmbeddingMessage] = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Auto-scroll to latest message
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Handle embedding generation
  const handleGenerateEmbeddings = async () => {
    try {
      setEmbeddingStatus('loading');
      setEmbeddingMessage('Generating embeddings for all books...');

      const response = await generateEmbeddings();

      if (response.success) {
        setEmbeddingStatus('success');
        setEmbeddingMessage(`✓ Generated embeddings for ${response.embedded_count} books`);

        // Clear success message after 3 seconds
        setTimeout(() => {
          setEmbeddingStatus('idle');
          setEmbeddingMessage('');
        }, 3000);
      } else {
        throw new Error('Failed to generate embeddings');
      }
    } catch (error) {
      const errorMsg = error instanceof Error ? error.message : 'Unknown error';
      setEmbeddingStatus('error');
      setEmbeddingMessage(`Error: ${errorMsg}`);
    }
  };

  // Handle message submission
  const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    if (!query.trim()) return;

    // Add user message
    const userMessage: Message = {
      id: `user-${Date.now()}`,
      type: 'user',
      content: query,
      timestamp: new Date().toLocaleTimeString(),
    };

    setMessages((prev) => [...prev, userMessage]);
    setQuery('');
    setLoading(true);

    try {
      console.log('🤖 Sending query:', query);
      const response: ChatResponse = await chatWithRAG(query, 5, false);

      if (response.success) {
        const assistantMessage: Message = {
          id: `assistant-${Date.now()}`,
          type: 'assistant',
          content: response.answer,
          timestamp: new Date().toLocaleTimeString(),
          sources: response.sources,
        };

        setMessages((prev) => [...prev, assistantMessage]);
        console.log('✓ Received answer with', response.sources.length, 'sources');
      } else {
        const errorMessage: Message = {
          id: `error-${Date.now()}`,
          type: 'assistant',
          content: 'Failed to get a response',
          timestamp: new Date().toLocaleTimeString(),
          error: response.answer || 'Unknown error',
        };

        setMessages((prev) => [...prev, errorMessage]);
      }
    } catch (error) {
      const errorMsg = error instanceof Error ? error.message : 'Unknown error';
      const errorMessage: Message = {
        id: `error-${Date.now()}`,
        type: 'assistant',
        content: 'Error communicating with AI',
        timestamp: new Date().toLocaleTimeString(),
        error: errorMsg,
      };

      setMessages((prev) => [...prev, errorMessage]);
      console.error('❌ Error:', error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="flex flex-col h-full max-w-4xl mx-auto">
      {/* Header */}
      <div className="bg-gradient-to-r from-purple-600 to-pink-600 text-white rounded-lg p-6 mb-6 shadow-lg">
        <h1 className="text-3xl font-bold mb-2">💬 Ask Questions About Books</h1>
        <p className="text-purple-100">
          Ask anything about books in our collection. AI will find relevant books and answer your question.
        </p>
      </div>

      {/* Embedding Status */}
      {embeddingStatus !== 'idle' && (
        <div
          className={`mb-4 p-4 rounded-lg flex items-center gap-3 ${
            embeddingStatus === 'loading'
              ? 'bg-blue-50 border border-blue-200 text-blue-700'
              : embeddingStatus === 'success'
                ? 'bg-green-50 border border-green-200 text-green-700'
                : 'bg-red-50 border border-red-200 text-red-700'
          }`}
        >
          {embeddingStatus === 'loading' && <FiLoader className="animate-spin text-lg" />}
          {embeddingStatus === 'success' && <BiCheckCircle className="text-lg" />}
          {embeddingStatus === 'error' && <BiError className="text-lg" />}
          <span>{embeddingMessage}</span>
        </div>
      )}

      {/* Initial Setup Button */}
      {messages.length === 0 && (
        <div className="bg-blue-50 border border-blue-200 rounded-lg p-6 mb-6">
          <h3 className="font-semibold text-blue-900 mb-3">🚀 First Time Setup</h3>
          <p className="text-blue-800 mb-4 text-sm">
            Before asking questions, generate embeddings for all books in the collection.
          </p>
          <button
            onClick={handleGenerateEmbeddings}
            disabled={embeddingStatus === 'loading'}
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:bg-gray-400 font-semibold transition-colors flex items-center gap-2"
          >
            {embeddingStatus === 'loading' ? (
              <>
                <FiLoader className="animate-spin" />
                Generating...
              </>
            ) : (
              '✨ Generate Embeddings'
            )}
          </button>
        </div>
      )}

      {/* Chat Messages */}
      <div className="flex-1 bg-white rounded-lg shadow-md border border-gray-200 overflow-y-auto p-6 mb-6 space-y-4">
        {messages.length === 0 && embeddingStatus === 'idle' && (
          <div className="flex items-center justify-center h-full text-gray-400">
            <div className="text-center">
              <p className="text-lg font-medium mb-2">No messages yet</p>
              <p className="text-sm">Start by generating embeddings, then ask a question!</p>
            </div>
          </div>
        )}

        {messages.map((message) => (
          <div
            key={message.id}
            className={`flex ${message.type === 'user' ? 'justify-end' : 'justify-start'}`}
          >
            <div
              className={`max-w-md lg:max-w-2xl rounded-lg p-4 ${
                message.type === 'user'
                  ? 'bg-blue-600 text-white rounded-br-none'
                  : message.error
                    ? 'bg-red-50 border border-red-200 text-red-700 rounded-bl-none'
                    : 'bg-gray-100 text-gray-900 rounded-bl-none'
              }`}
            >
              {/* Message Content */}
              <p className="text-sm whitespace-pre-wrap">{message.content}</p>

              {/* Error Message */}
              {message.error && (
                <p className="text-xs mt-2 text-red-600 font-semibold">Error: {message.error}</p>
              )}

              {/* Sources */}
              {message.sources && message.sources.length > 0 && (
                <div className="mt-4 pt-4 border-t border-gray-300">
                  <p className="text-xs font-semibold mb-2 text-gray-600">📚 Sources:</p>
                  <div className="space-y-2">
                    {message.sources.map((source, idx) => (
                      <div
                        key={idx}
                        className="text-xs bg-white bg-opacity-50 p-2 rounded border border-gray-300"
                      >
                        <p className="font-semibold text-gray-900">{source.title}</p>
                        <p className="text-gray-700">by {source.author}</p>
                        <div className="flex justify-between items-center mt-1">
                          <span className="text-gray-600">{source.genre}</span>
                          <span className="text-blue-600 font-semibold">
                            {(source.relevance * 100).toFixed(0)}% match
                          </span>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              )}

              {/* Timestamp */}
              <p
                className={`text-xs mt-2 ${
                  message.type === 'user' ? 'text-blue-100' : 'text-gray-500'
                }`}
              >
                {message.timestamp}
              </p>
            </div>
          </div>
        ))}

        {/* Loading State */}
        {loading && (
          <div className="flex justify-start">
            <div className="bg-gray-100 text-gray-900 rounded-lg p-4 rounded-bl-none">
              <div className="flex items-center gap-2">
                <FiLoader className="animate-spin" />
                <p className="text-sm">Thinking...</p>
              </div>
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* Input Form */}
      <form onSubmit={handleSubmit} className="flex gap-3">
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Ask a question about books..."
          disabled={loading}
          className="flex-1 px-4 py-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-purple-500 disabled:bg-gray-100 disabled:cursor-not-allowed shadow-sm"
        />
        <button
          type="submit"
          disabled={loading || !query.trim()}
          className="px-6 py-3 bg-purple-600 text-white rounded-lg hover:bg-purple-700 disabled:bg-gray-400 disabled:cursor-not-allowed font-semibold transition-colors flex items-center gap-2 shadow-sm"
        >
          {loading ? (
            <>
              <FiLoader className="animate-spin" />
              Sending...
            </>
          ) : (
            <>
              <FiSend />
              Send
            </>
          )}
        </button>
      </form>

      {/* Hints */}
      <div className="mt-4 text-xs text-gray-500 space-y-1">
        <p>💡 Try questions like: "What mystery books are available?" or "Recommend a good thriller"</p>
        <p>ℹ️ Make sure to generate embeddings first before asking questions</p>
      </div>
    </div>
  );
}
