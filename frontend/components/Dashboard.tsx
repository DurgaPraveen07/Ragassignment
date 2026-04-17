// components/Dashboard.tsx
'use client';

import { useState, useEffect } from 'react';
import { getBooks, Book, BookListResponse } from '../lib/api';
import BookCard from './BookCard';

function Spinner() {
  return (
    <div style={{
      width: 40, height: 40, borderRadius: '50%',
      border: '3px solid rgba(99,102,241,0.2)',
      borderTop: '3px solid #6366f1',
      animation: 'spin 0.9s linear infinite',
    }} />
  );
}

function StatCard({ label, value, accent }: { label: string; value: number | string; accent: string }) {
  return (
    <div style={{
      background: '#16161f',
      border: '1px solid rgba(255,255,255,0.07)',
      borderRadius: 14,
      padding: '20px 24px',
      position: 'relative',
      overflow: 'hidden',
    }}>
      <div style={{
        position: 'absolute', top: -20, right: -20,
        width: 80, height: 80, borderRadius: '50%',
        background: accent, opacity: 0.12, filter: 'blur(20px)',
      }} />
      <p style={{ margin: '0 0 8px', fontSize: 12, color: '#475569', fontWeight: 600, textTransform: 'uppercase', letterSpacing: '0.08em' }}>{label}</p>
      <p style={{ margin: 0, fontSize: 32, fontWeight: 800, color: '#f1f5f9', lineHeight: 1 }}>{value}</p>
    </div>
  );
}

export default function Dashboard() {
  const [books,      setBooks]      = useState<Book[]>([]);
  const [loading,    setLoading]    = useState(true);
  const [error,      setError]      = useState<string | null>(null);
  const [page,       setPage]       = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const [search,     setSearch]     = useState('');
  const [inputVal,   setInputVal]   = useState('');

  const itemsPerPage = 20;
  const totalPages   = Math.ceil(totalCount / itemsPerPage);

  useEffect(() => {
    const fetchBooks = async () => {
      try {
        setLoading(true);
        setError(null);
        const response: BookListResponse = await getBooks(page, search || undefined);
        setBooks(response.results);
        setTotalCount(response.count);
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to load books');
      } finally {
        setLoading(false);
      }
    };
    fetchBooks();
  }, [page, search]);

  const handleSearch = (e: React.FormEvent) => {
    e.preventDefault();
    setSearch(inputVal);
    setPage(1);
  };

  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 32 }}>

      {/* ── HERO ── */}
      <div style={{
        borderRadius: 20,
        padding: '40px 40px 36px',
        background: 'linear-gradient(135deg, rgba(99,102,241,0.15) 0%, rgba(168,85,247,0.12) 60%, rgba(6,182,212,0.08) 100%)',
        border: '1px solid rgba(99,102,241,0.2)',
        position: 'relative',
        overflow: 'hidden',
      }}>
        {/* bg glow orbs */}
        <div style={{ position:'absolute', top:-60, right:-60, width:200, height:200, borderRadius:'50%', background:'radial-gradient(circle, rgba(99,102,241,0.3), transparent 70%)', pointerEvents:'none' }} />
        <div style={{ position:'absolute', bottom:-40, left:-40, width:150, height:150, borderRadius:'50%', background:'radial-gradient(circle, rgba(168,85,247,0.2), transparent 70%)', pointerEvents:'none' }} />

        <h1 style={{
          margin: '0 0 10px',
          fontSize: 36, fontWeight: 900,
          background: 'linear-gradient(135deg, #e0e7ff, #c4b5fd, #a5f3fc)',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent',
          letterSpacing: '-0.03em',
          lineHeight: 1.15,
        }}>
          📚 Book Dashboard
        </h1>
        <p style={{ margin: 0, fontSize: 16, color: '#64748b' }}>
          {search
            ? <span>Showing results for <span style={{ color: '#a5b4fc', fontWeight: 600 }}>"{search}"</span></span>
            : 'Discover, explore and ask questions about your book collection'}
        </p>
      </div>

      {/* ── SEARCH BAR ── */}
      <form onSubmit={handleSearch} style={{ display: 'flex', gap: 12 }}>
        <div style={{ flex: 1, position: 'relative' }}>
          <span style={{
            position: 'absolute', left: 16, top: '50%', transform: 'translateY(-50%)',
            fontSize: 18, color: '#475569',
          }}>🔍</span>
          <input
            type="text"
            value={inputVal}
            onChange={e => setInputVal(e.target.value)}
            placeholder="Search by title, author, or genre..."
            className="input-dark"
            style={{
              width: '100%', padding: '14px 16px 14px 48px',
              fontSize: 15, background: 'rgba(255,255,255,0.04)',
              border: '1px solid rgba(255,255,255,0.09)',
              borderRadius: 12, color: '#f1f5f9',
            }}
          />
        </div>
        <button
          type="submit"
          className="btn-neon"
          style={{ padding: '14px 28px', fontSize: 15 }}
        >
          Search
        </button>
        {search && (
          <button
            type="button"
            onClick={() => { setSearch(''); setInputVal(''); setPage(1); }}
            style={{
              padding: '14px 20px', borderRadius: 12, fontSize: 14,
              background: 'rgba(255,255,255,0.05)',
              border: '1px solid rgba(255,255,255,0.08)',
              color: '#94a3b8', cursor: 'pointer',
            }}
          >
            ✕ Clear
          </button>
        )}
      </form>

      {/* ── STATS ── */}
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(3,1fr)', gap: 16 }}>
        <StatCard label="Total Books"   value={totalCount}      accent="#6366f1" />
        <StatCard label="Current Page"  value={page}            accent="#a855f7" />
        <StatCard label="Showing"       value={books.length}    accent="#06b6d4" />
      </div>

      {/* ── LOADING ── */}
      {loading && (
        <div style={{ display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', padding: '80px 0', gap: 20 }}>
          <Spinner />
          <p style={{ color: '#475569', fontSize: 15 }}>Loading books...</p>
        </div>
      )}

      {/* ── ERROR ── */}
      {error && (
        <div style={{
          background: 'rgba(244,63,94,0.08)', border: '1px solid rgba(244,63,94,0.25)',
          borderRadius: 14, padding: '20px 24px', display: 'flex', gap: 14,
        }}>
          <span style={{ fontSize: 22 }}>⚠️</span>
          <div>
            <p style={{ margin: '0 0 4px', fontWeight: 700, color: '#fda4af', fontSize: 15 }}>Error loading books</p>
            <p style={{ margin: 0, fontSize: 13, color: '#fb7185' }}>{error}</p>
            <p style={{ margin: '6px 0 0', fontSize: 12, color: '#6b7280' }}>
              Make sure Django backend is running at {process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}
            </p>
          </div>
        </div>
      )}

      {/* ── BOOKS GRID ── */}
      {!loading && !error && books.length > 0 && (
        <div style={{
          display: 'grid',
          gridTemplateColumns: 'repeat(auto-fill, minmax(300px, 1fr))',
          gap: 20,
        }}>
          {books.map((book, i) => (
            <div key={book.id} style={{ animation: `fadeUp 0.35s ease ${i * 0.04}s both` }}>
              <BookCard book={book} />
            </div>
          ))}
        </div>
      )}

      {/* ── EMPTY ── */}
      {!loading && !error && books.length === 0 && (
        <div style={{
          textAlign: 'center', padding: '80px 0',
          border: '1px dashed rgba(99,102,241,0.2)', borderRadius: 16,
          background: 'rgba(99,102,241,0.03)',
        }}>
          <div style={{ fontSize: 48, marginBottom: 16 }}>🔭</div>
          <p style={{ margin: '0 0 8px', fontSize: 18, fontWeight: 700, color: '#f1f5f9' }}>
            No books found
          </p>
          <p style={{ margin: 0, color: '#475569' }}>
            {search ? 'Try a different search query' : 'Add books to get started'}
          </p>
        </div>
      )}

      {/* ── PAGINATION ── */}
      {!loading && !error && totalPages > 1 && (
        <div style={{ display:'flex', alignItems:'center', justifyContent:'center', gap: 8, flexWrap:'wrap' }}>
          <button
            onClick={() => setPage(Math.max(1, page - 1))}
            disabled={page === 1}
            style={{
              padding: '10px 20px', borderRadius: 10, fontSize: 14, fontWeight: 600, cursor: page===1?'not-allowed':'pointer',
              background: 'rgba(255,255,255,0.05)', border: '1px solid rgba(255,255,255,0.08)',
              color: page===1?'#334155':'#94a3b8', opacity: page===1?0.5:1,
            }}
          >
            ← Prev
          </button>

          {Array.from({ length: Math.min(7, totalPages) }, (_, i) => {
            let num: number;
            if (totalPages <= 7)               num = i + 1;
            else if (page <= 4)                num = i + 1;
            else if (page >= totalPages - 3)   num = totalPages - 6 + i;
            else                               num = page - 3 + i;

            const isActive = num === page;
            return (
              <button
                key={num}
                onClick={() => setPage(num)}
                style={{
                  width: 40, height: 40, borderRadius: 10, fontSize: 14, fontWeight: 600,
                  cursor: 'pointer', border: 'none',
                  background: isActive ? 'linear-gradient(135deg, #6366f1, #a855f7)' : 'rgba(255,255,255,0.05)',
                  color: isActive ? '#fff' : '#64748b',
                  boxShadow: isActive ? '0 0 20px rgba(99,102,241,0.4)' : 'none',
                  transition: 'all 0.2s',
                }}
              >
                {num}
              </button>
            );
          })}

          <button
            onClick={() => setPage(Math.min(totalPages, page + 1))}
            disabled={page === totalPages}
            style={{
              padding: '10px 20px', borderRadius: 10, fontSize: 14, fontWeight: 600, cursor: page===totalPages?'not-allowed':'pointer',
              background: 'rgba(255,255,255,0.05)', border: '1px solid rgba(255,255,255,0.08)',
              color: page===totalPages?'#334155':'#94a3b8', opacity: page===totalPages?0.5:1,
            }}
          >
            Next →
          </button>
        </div>
      )}

      {!loading && !error && totalPages > 0 && (
        <p style={{ textAlign:'center', color:'#334155', fontSize:13 }}>
          Showing {(page - 1) * itemsPerPage + 1}–{Math.min(page * itemsPerPage, totalCount)} of {totalCount} books
        </p>
      )}

      {/* keyframe style */}
      <style>{`
        @keyframes fadeUp { from { opacity:0; transform:translateY(16px); } to { opacity:1; transform:translateY(0); } }
        @keyframes spin   { to   { transform: rotate(360deg); } }
      `}</style>
    </div>
  );
}
