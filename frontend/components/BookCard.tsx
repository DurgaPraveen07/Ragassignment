// components/BookCard.tsx
'use client';

import { Book } from '../lib/api';
import { useState } from 'react';

interface BookCardProps {
  book: Book;
}

const genreGradients: Record<string, string> = {
  Mystery:          'linear-gradient(135deg, #a855f7, #7c3aed)',
  'Science Fiction':'linear-gradient(135deg, #06b6d4, #3b82f6)',
  'Sci-Fi':         'linear-gradient(135deg, #06b6d4, #3b82f6)',
  Romance:          'linear-gradient(135deg, #f43f5e, #ec4899)',
  Thriller:         'linear-gradient(135deg, #f97316, #ef4444)',
  Fantasy:          'linear-gradient(135deg, #6366f1, #8b5cf6)',
  'Non-Fiction':    'linear-gradient(135deg, #10b981, #059669)',
  History:          'linear-gradient(135deg, #f59e0b, #d97706)',
  Biography:        'linear-gradient(135deg, #fb923c, #f97316)',
  'Self-Help':      'linear-gradient(135deg, #14b8a6, #0d9488)',
  Psychology:       'linear-gradient(135deg, #22d3ee, #06b6d4)',
  Technology:       'linear-gradient(135deg, #64748b, #475569)',
  Business:         'linear-gradient(135deg, #a3a3a3, #737373)',
  Fiction:          'linear-gradient(135deg, #8b5cf6, #7c3aed)',
  Philosophy:       'linear-gradient(135deg, #78716c, #57534e)',
};

const genreEmoji: Record<string, string> = {
  Mystery: '🔍', 'Science Fiction': '🚀', 'Sci-Fi': '🚀',
  Romance: '💕', Thriller: '⚡', Fantasy: '✨',
  'Non-Fiction': '📖', History: '🏛️', Biography: '👤',
  'Self-Help': '🌱', Psychology: '🧠', Technology: '💻',
  Business: '📊', Fiction: '📚', Philosophy: '💭',
};

function StarRating({ rating }: { rating: number }) {
  return (
    <div style={{ display: 'flex', gap: 1 }}>
      {Array.from({ length: 5 }, (_, i) => {
        const filled = i < Math.floor(rating);
        const half   = !filled && i < rating;
        return (
          <span key={i} style={{
            fontSize: 13,
            color: (filled || half) ? '#fbbf24' : 'rgba(255,255,255,0.15)',
          }}>★</span>
        );
      })}
    </div>
  );
}

export default function BookCard({ book }: BookCardProps) {
  const [hovered, setHovered] = useState(false);
  const gradient = genreGradients[book.genre] || 'linear-gradient(135deg, #6366f1, #a855f7)';
  const emoji    = genreEmoji[book.genre]    || '📚';

  return (
    <div
      onMouseEnter={() => setHovered(true)}
      onMouseLeave={() => setHovered(false)}
      style={{
        background: '#16161f',
        border: `1px solid ${hovered ? 'rgba(99,102,241,0.4)' : 'rgba(255,255,255,0.07)'}`,
        borderRadius: 16,
        overflow: 'hidden',
        display: 'flex',
        flexDirection: 'column',
        transition: 'all 0.28s cubic-bezier(0.4,0,0.2,1)',
        transform: hovered ? 'translateY(-5px)' : 'translateY(0)',
        boxShadow: hovered
          ? '0 24px 60px rgba(0,0,0,0.5), 0 0 30px rgba(99,102,241,0.18)'
          : '0 4px 20px rgba(0,0,0,0.3)',
        cursor: 'default',
      }}
    >
      {/* Color bar top */}
      <div style={{ height: 4, background: gradient }} />

      {/* Card header */}
      <div style={{
        padding: '16px 20px 12px',
        background: 'linear-gradient(135deg, rgba(99,102,241,0.06), rgba(168,85,247,0.04))',
        borderBottom: '1px solid rgba(255,255,255,0.05)',
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'flex-start',
        gap: 12,
      }}>
        {/* Genre badge */}
        <span style={{
          display: 'inline-flex', alignItems: 'center', gap: 5,
          padding: '4px 10px',
          borderRadius: 99,
          background: 'rgba(255,255,255,0.07)',
          border: '1px solid rgba(255,255,255,0.1)',
          fontSize: 11, fontWeight: 600,
          color: '#c4b5fd',
          whiteSpace: 'nowrap',
        }}>
          <span>{emoji}</span>
          {book.genre || 'General'}
        </span>

        {/* Rating */}
        {book.rating != null && (
          <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'flex-end', gap: 2, flexShrink: 0 }}>
            <StarRating rating={book.rating} />
            <span style={{ fontSize: 11, color: '#fbbf24', fontWeight: 700 }}>
              {book.rating.toFixed(1)}
            </span>
          </div>
        )}
      </div>

      {/* Content */}
      <div style={{ padding: '16px 20px', flex: 1, display: 'flex', flexDirection: 'column', gap: 10 }}>
        {/* Title */}
        <h3 style={{
          fontSize: 15, fontWeight: 700,
          color: '#f1f5f9',
          lineHeight: 1.4,
          display: '-webkit-box',
          WebkitLineClamp: 2,
          WebkitBoxOrient: 'vertical' as any,
          overflow: 'hidden',
          margin: 0,
        }}>
          {book.title}
        </h3>

        {/* Author */}
        <p style={{ margin: 0, fontSize: 13, color: '#64748b', fontWeight: 500 }}>
          by <span style={{ color: '#94a3b8' }}>{book.author}</span>
        </p>

        {/* Description */}
        <p style={{
          margin: 0, fontSize: 13, color: '#64748b', lineHeight: 1.6, flex: 1,
          display: '-webkit-box',
          WebkitLineClamp: 3,
          WebkitBoxOrient: 'vertical' as any,
          overflow: 'hidden',
        }}>
          {book.description || 'No description available.'}
        </p>

        {/* AI Summary */}
        {book.summary && (
          <div style={{
            background: 'linear-gradient(135deg, rgba(99,102,241,0.12), rgba(168,85,247,0.08))',
            border: '1px solid rgba(99,102,241,0.25)',
            borderRadius: 10, padding: '10px 12px',
          }}>
            <p style={{ margin: '0 0 4px', fontSize: 10, fontWeight: 700, color: '#a5b4fc', letterSpacing: '0.06em', textTransform: 'uppercase' }}>
              ✦ AI Summary
            </p>
            <p style={{
              margin: 0, fontSize: 12, color: '#c7d2fe', lineHeight: 1.5,
              display: '-webkit-box',
              WebkitLineClamp: 2,
              WebkitBoxOrient: 'vertical' as any,
              overflow: 'hidden',
            }}>
              {book.summary}
            </p>
          </div>
        )}

        {/* Reviews + Badge */}
        <div style={{ display: 'flex', alignItems: 'center', gap: 8, marginTop: 4 }}>
          <span style={{ fontSize: 12, color: '#475569' }}>
            💬 {book.reviews?.toLocaleString() || 0} reviews
          </span>
          {book.rating >= 4.5 && (
            <span style={{
              fontSize: 11, fontWeight: 700,
              background: 'linear-gradient(135deg, rgba(251,191,36,0.2), rgba(245,158,11,0.15))',
              border: '1px solid rgba(251,191,36,0.3)',
              color: '#fbbf24', borderRadius: 99, padding: '2px 8px',
            }}>
              🏆 Top Rated
            </span>
          )}
        </div>
      </div>

      {/* Footer */}
      <div style={{
        padding: '10px 20px 14px',
        borderTop: '1px solid rgba(255,255,255,0.05)',
        display: 'flex', justifyContent: 'space-between', alignItems: 'center',
      }}>
        <span style={{ fontSize: 11, color: '#334155' }}>
          {book.created_at ? new Date(book.created_at).toLocaleDateString() : ''}
        </span>
        {book.book_url && (
          <a
            href={book.book_url}
            target="_blank"
            rel="noopener noreferrer"
            style={{
              display: 'inline-flex', alignItems: 'center', gap: 5,
              fontSize: 12, fontWeight: 600,
              color: '#818cf8', textDecoration: 'none',
              padding: '5px 12px', borderRadius: 8,
              background: 'rgba(99,102,241,0.12)',
              border: '1px solid rgba(99,102,241,0.25)',
              transition: 'all 0.2s',
            }}
            onMouseEnter={e => {
              (e.currentTarget as HTMLElement).style.background = 'rgba(99,102,241,0.25)';
              (e.currentTarget as HTMLElement).style.color = '#a5b4fc';
            }}
            onMouseLeave={e => {
              (e.currentTarget as HTMLElement).style.background = 'rgba(99,102,241,0.12)';
              (e.currentTarget as HTMLElement).style.color = '#818cf8';
            }}
          >
            View ↗
          </a>
        )}
      </div>
    </div>
  );
}
