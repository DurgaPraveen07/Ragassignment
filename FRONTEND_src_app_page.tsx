// src/app/page.tsx

import Link from 'next/link';
import { FiArrowRight, FiBook, FiMessageCircle, FiZap } from 'react-icons/fi';

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
        {/* Hero Section */}
        <div className="text-center mb-20">
          <h1 className="text-5xl md:text-6xl font-bold text-gray-900 mb-4 leading-tight">
            📚 Document Intelligence <br />
            <span className="text-transparent bg-clip-text bg-gradient-to-r from-blue-600 to-purple-600">
              Platform
            </span>
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            Discover books, search semantically, and ask questions powered by AI. 
            Get instant answers with relevant sources from our curated collection.
          </p>

          {/* CTA Buttons */}
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link
              href="/dashboard"
              className="inline-flex items-center gap-2 px-8 py-4 bg-blue-600 text-white rounded-lg hover:bg-blue-700 font-bold text-lg transition-all shadow-lg hover:shadow-xl"
            >
              <FiBook className="text-xl" />
              Explore Books
              <FiArrowRight className="text-xl" />
            </Link>
            <Link
              href="/qna"
              className="inline-flex items-center gap-2 px-8 py-4 bg-purple-600 text-white rounded-lg hover:bg-purple-700 font-bold text-lg transition-all shadow-lg hover:shadow-xl"
            >
              <FiMessageCircle className="text-xl" />
              Ask Questions
              <FiArrowRight className="text-xl" />
            </Link>
          </div>
        </div>

        {/* Features Grid */}
        <div className="grid md:grid-cols-3 gap-8 mb-20">
          {/* Feature 1 */}
          <div className="bg-white rounded-xl p-8 shadow-lg hover:shadow-xl transition-shadow border border-gray-100">
            <div className="text-4xl mb-4">🔍</div>
            <h3 className="text-xl font-bold text-gray-900 mb-3">Smart Search</h3>
            <p className="text-gray-600">
              Semantic search to find books based on meaning, not just keywords. 
              Discover hidden gems related to your interests.
            </p>
          </div>

          {/* Feature 2 */}
          <div className="bg-white rounded-xl p-8 shadow-lg hover:shadow-xl transition-shadow border border-gray-100">
            <div className="text-4xl mb-4">🤖</div>
            <h3 className="text-xl font-bold text-gray-900 mb-3">AI Answers</h3>
            <p className="text-gray-600">
              Ask any question about books and get intelligent answers. 
              AI automatically finds relevant books and cites sources.
            </p>
          </div>

          {/* Feature 3 */}
          <div className="bg-white rounded-xl p-8 shadow-lg hover:shadow-xl transition-shadow border border-gray-100">
            <div className="text-4xl mb-4">⚡</div>
            <h3 className="text-xl font-bold text-gray-900 mb-3">Fast & Local</h3>
            <p className="text-gray-600">
              Lightning-fast responses with local LLM. 
              No cloud dependencies, complete privacy, instant results.
            </p>
          </div>
        </div>

        {/* How It Works */}
        <div className="bg-white rounded-xl p-12 shadow-xl border border-gray-100 mb-20">
          <h2 className="text-3xl font-bold text-gray-900 mb-10 text-center">How It Works</h2>

          <div className="grid md:grid-cols-4 gap-4 md:gap-2">
            {/* Step 1 */}
            <div className="flex flex-col items-center">
              <div className="w-12 h-12 bg-blue-600 text-white rounded-full flex items-center justify-center text-xl font-bold mb-4">
                1
              </div>
              <p className="text-center font-semibold text-gray-900 mb-2">Add Books</p>
              <p className="text-sm text-gray-600 text-center">
                Build your collection with curated books
              </p>
            </div>

            {/* Arrow */}
            <div className="hidden md:flex items-center justify-center">
              <FiArrowRight className="text-gray-400 text-2xl" />
            </div>

            {/* Step 2 */}
            <div className="flex flex-col items-center">
              <div className="w-12 h-12 bg-green-600 text-white rounded-full flex items-center justify-center text-xl font-bold mb-4">
                2
              </div>
              <p className="text-center font-semibold text-gray-900 mb-2">Generate Embeddings</p>
              <p className="text-sm text-gray-600 text-center">
                Convert books to semantic vectors
              </p>
            </div>

            {/* Arrow */}
            <div className="hidden md:flex items-center justify-center">
              <FiArrowRight className="text-gray-400 text-2xl" />
            </div>

            {/* Step 3 */}
            <div className="flex flex-col items-center">
              <div className="w-12 h-12 bg-purple-600 text-white rounded-full flex items-center justify-center text-xl font-bold mb-4">
                3
              </div>
              <p className="text-center font-semibold text-gray-900 mb-2">Ask Questions</p>
              <p className="text-sm text-gray-600 text-center">
                Get answers powered by RAG + AI
              </p>
            </div>
          </div>
        </div>

        {/* Tech Stack */}
        <div className="text-center">
          <h2 className="text-2xl font-bold text-gray-900 mb-8">Powered By</h2>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-6">
            <div className="bg-white rounded-lg p-6 shadow-md border border-gray-100">
              <p className="font-semibold text-gray-900">React & Next.js</p>
              <p className="text-sm text-gray-600">Modern frontend</p>
            </div>
            <div className="bg-white rounded-lg p-6 shadow-md border border-gray-100">
              <p className="font-semibold text-gray-900">Django</p>
              <p className="text-sm text-gray-600">REST API backend</p>
            </div>
            <div className="bg-white rounded-lg p-6 shadow-md border border-gray-100">
              <p className="font-semibold text-gray-900">ChromaDB/FAISS</p>
              <p className="text-sm text-gray-600">Vector databases</p>
            </div>
            <div className="bg-white rounded-lg p-6 shadow-md border border-gray-100">
              <p className="font-semibold text-gray-900">LM Studio</p>
              <p className="text-sm text-gray-600">Local LLM</p>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
