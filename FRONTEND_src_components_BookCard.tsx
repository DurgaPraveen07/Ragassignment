// src/components/BookCard.tsx

'use client';

import { Book } from '@/lib/api';
import { FiExternalLink, FiStar } from 'react-icons/fi';

interface BookCardProps {
  book: Book;
}

export default function BookCard({ book }: BookCardProps) {
  const genreColors: Record<string, string> = {
    Mystery: 'bg-purple-100 text-purple-800 border-purple-300',
    'Science Fiction': 'bg-blue-100 text-blue-800 border-blue-300',
    'Sci-Fi': 'bg-blue-100 text-blue-800 border-blue-300',
    Romance: 'bg-pink-100 text-pink-800 border-pink-300',
    Thriller: 'bg-red-100 text-red-800 border-red-300',
    Fantasy: 'bg-indigo-100 text-indigo-800 border-indigo-300',
    'Non-Fiction': 'bg-green-100 text-green-800 border-green-300',
    History: 'bg-amber-100 text-amber-800 border-amber-300',
    Biography: 'bg-orange-100 text-orange-800 border-orange-300',
    'Self-Help': 'bg-teal-100 text-teal-800 border-teal-300',
    Psychology: 'bg-cyan-100 text-cyan-800 border-cyan-300',
    Technology: 'bg-slate-100 text-slate-800 border-slate-300',
    Business: 'bg-zinc-100 text-zinc-800 border-zinc-300',
    Fiction: 'bg-violet-100 text-violet-800 border-violet-300',
    Philosophy: 'bg-stone-100 text-stone-800 border-stone-300',
  };

  const genreColor =
    genreColors[book.genre] ||
    'bg-gray-100 text-gray-800 border-gray-300';

  const ratingStars = (rating: number) => {
    return Array.from({ length: 5 }, (_, i) => (
      <span
        key={i}
        className={`text-lg ${
          i < Math.floor(rating)
            ? 'text-yellow-400'
            : i < rating
              ? 'text-yellow-200'
              : 'text-gray-300'
        }`}
      >
        ★
      </span>
    ));
  };

  return (
    <div className="bg-white rounded-lg shadow-md hover:shadow-lg transition-shadow border border-gray-200 overflow-hidden flex flex-col">
      {/* Header with genre and rating */}
      <div className="bg-gradient-to-r from-gray-50 to-gray-100 p-4 border-b border-gray-200">
        <div className="flex justify-between items-start gap-2 mb-2">
          <span
            className={`text-xs font-semibold px-3 py-1 rounded-full border ${genreColor}`}
          >
            {book.genre}
          </span>
          <div className="flex items-center gap-1 text-sm">
            <div className="flex">{ratingStars(book.rating)}</div>
            <span className="text-gray-600 font-semibold">{book.rating.toFixed(1)}</span>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="p-4 flex-1 flex flex-col">
        {/* Title */}
        <h3 className="text-lg font-bold text-gray-900 mb-1 line-clamp-2 hover:text-blue-600 cursor-pointer">
          {book.title}
        </h3>

        {/* Author */}
        <p className="text-sm text-gray-600 mb-3 font-medium">by {book.author}</p>

        {/* Description */}
        <p className="text-sm text-gray-700 mb-4 line-clamp-3 flex-1">
          {book.description}
        </p>

        {/* Summary (if available) */}
        {book.summary && (
          <div className="mb-4 p-3 bg-blue-50 border border-blue-200 rounded-lg">
            <p className="text-xs font-semibold text-blue-900 mb-1">✨ AI Summary</p>
            <p className="text-xs text-blue-800 line-clamp-2">{book.summary}</p>
          </div>
        )}

        {/* Reviews Count */}
        <div className="flex items-center gap-2 text-xs text-gray-500 mb-4">
          <span>💬 {book.reviews} reviews</span>
          {book.rating >= 4.5 && <span className="text-yellow-500">🏆 Highly Rated</span>}
        </div>
      </div>

      {/* Footer */}
      <div className="bg-gray-50 px-4 py-3 border-t border-gray-200 flex justify-between items-center">
        <span className="text-xs text-gray-500">
          Added {new Date(book.created_at).toLocaleDateString()}
        </span>
        {book.book_url && (
          <a
            href={book.book_url}
            target="_blank"
            rel="noopener noreferrer"
            className="text-blue-600 hover:text-blue-800 font-semibold text-xs flex items-center gap-1 transition-colors"
          >
            View <FiExternalLink className="text-sm" />
          </a>
        )}
      </div>
    </div>
  );
}
