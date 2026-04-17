// components/QnA.tsx
'use client';

import { useState, useRef, useEffect } from 'react';
import { chatWithRAG, ChatResponse, generateEmbeddings } from '../lib/api';

interface Message {
  id: string;
  type: 'user' | 'assistant';
  content: string;
  timestamp: string;
  sources?: any[];
  error?: string;
}

function TypingIndicator() {
  return (
    <div style={{ display:'flex', gap:5, alignItems:'center', padding:'14px 18px' }}>
      {[0,1,2].map(i => (
        <span key={i} className="typing-dot" style={{
          width: 8, height: 8, borderRadius: '50%',
          background: 'linear-gradient(135deg, #6366f1, #a855f7)',
          display: 'inline-block',
        }} />
      ))}
    </div>
  );
}

export default function QnA() {
  const [messages,        setMessages]        = useState<Message[]>([]);
  const [query,           setQuery]           = useState('');
  const [loading,         setLoading]         = useState(false);
  const [embeddingStatus, setEmbeddingStatus] = useState<'idle'|'loading'|'success'|'error'>('idle');
  const [embeddingMsg,    setEmbeddingMsg]    = useState('');
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const handleGenerateEmbeddings = async () => {
    try {
      setEmbeddingStatus('loading');
      setEmbeddingMsg('Generating embeddings for all books...');
      const res = await generateEmbeddings();
      if (res.success) {
        setEmbeddingStatus('success');
        setEmbeddingMsg(`✓ Generated embeddings for ${res.embedded_count} books`);
        setTimeout(() => { setEmbeddingStatus('idle'); setEmbeddingMsg(''); }, 3500);
      } else {
        throw new Error('Failed to generate embeddings');
      }
    } catch (err) {
      setEmbeddingStatus('error');
      setEmbeddingMsg(`Error: ${err instanceof Error ? err.message : 'Unknown error'}`);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) return;

    const userMsg: Message = {
      id: `u-${Date.now()}`, type: 'user', content: query,
      timestamp: new Date().toLocaleTimeString(),
    };
    setMessages(prev => [...prev, userMsg]);
    setQuery('');
    setLoading(true);

    try {
      const res: ChatResponse = await chatWithRAG(query, 5, false);
      if (res.success) {
        setMessages(prev => [...prev, {
          id: `a-${Date.now()}`, type: 'assistant',
          content: res.answer, timestamp: new Date().toLocaleTimeString(),
          sources: res.sources,
        }]);
      } else {
        throw new Error(res.answer || 'No response');
      }
    } catch (err) {
      setMessages(prev => [...prev, {
        id: `e-${Date.now()}`, type: 'assistant',
        content: 'Sorry, I encountered an error processing your question.',
        timestamp: new Date().toLocaleTimeString(),
        error: err instanceof Error ? err.message : 'Unknown error',
      }]);
    } finally {
      setLoading(false);
    }
  };

  const suggestionQueries = [
    'What mystery books are available?',
    'Recommend a good sci-fi novel',
    'Which books have the highest rating?',
    'Tell me about fantasy books',
  ];

  return (
    <div style={{ display:'flex', flexDirection:'column', gap:24, maxWidth:900, margin:'0 auto' }}>

      {/* ── HEADER ── */}
      <div style={{
        borderRadius: 20, padding: '36px 40px',
        background: 'linear-gradient(135deg, rgba(168,85,247,0.15), rgba(99,102,241,0.12), rgba(6,182,212,0.07))',
        border: '1px solid rgba(168,85,247,0.25)',
        position: 'relative', overflow: 'hidden',
      }}>
        <div style={{ position:'absolute', top:-40, right:-40, width:160, height:160, borderRadius:'50%', background:'radial-gradient(circle, rgba(168,85,247,0.35), transparent 70%)', pointerEvents:'none' }} />
        <h1 style={{
          margin: '0 0 8px', fontSize:32, fontWeight:900,
          background: 'linear-gradient(135deg, #e9d5ff, #c4b5fd, #a5f3fc)',
          WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent',
          letterSpacing: '-0.03em',
        }}>
          ✦ AI Book Assistant
        </h1>
        <p style={{ margin:0, fontSize:15, color:'#64748b', lineHeight:1.6 }}>
          Ask anything about the book collection. Powered by RAG + AI.
        </p>
      </div>

      {/* ── EMBEDDING STATUS ── */}
      {embeddingStatus !== 'idle' && (
        <div style={{
          padding: '14px 20px', borderRadius: 12,
          display: 'flex', alignItems: 'center', gap: 12,
          background: embeddingStatus==='loading' ? 'rgba(99,102,241,0.1)'
                    : embeddingStatus==='success'  ? 'rgba(16,185,129,0.1)'
                    : 'rgba(244,63,94,0.1)',
          border: `1px solid ${embeddingStatus==='loading'?'rgba(99,102,241,0.3)':embeddingStatus==='success'?'rgba(16,185,129,0.3)':'rgba(244,63,94,0.3)'}`,
        }}>
          {embeddingStatus === 'loading' && (
            <span style={{ width:16,height:16,borderRadius:'50%',border:'2px solid rgba(99,102,241,0.3)',borderTop:'2px solid #6366f1',animation:'spin 0.9s linear infinite',display:'inline-block' }} />
          )}
          {embeddingStatus === 'success' && <span style={{ fontSize:16 }}>✅</span>}
          {embeddingStatus === 'error'   && <span style={{ fontSize:16 }}>❌</span>}
          <span style={{ fontSize:14, color: embeddingStatus==='success'?'#6ee7b7':embeddingStatus==='error'?'#fda4af':'#a5b4fc' }}>
            {embeddingMsg}
          </span>
        </div>
      )}

      {/* ── SETUP PANEL (no messages yet) ── */}
      {messages.length === 0 && (
        <div style={{
          background: '#16161f', border: '1px solid rgba(255,255,255,0.07)',
          borderRadius: 16, padding: '28px 32px',
        }}>
          <h3 style={{ margin:'0 0 6px', fontSize:16, fontWeight:700, color:'#f1f5f9' }}>
            🚀 First Time Setup
          </h3>
          <p style={{ margin:'0 0 18px', fontSize:14, color:'#64748b', lineHeight:1.6 }}>
            Generate embeddings to enable semantic search across all books. Required before asking questions.
          </p>
          <button
            onClick={handleGenerateEmbeddings}
            disabled={embeddingStatus === 'loading'}
            className="btn-neon"
            style={{ padding:'12px 24px', fontSize:14, display:'inline-flex', alignItems:'center', gap:8 }}
          >
            {embeddingStatus === 'loading' ? (
              <><span style={{ width:14,height:14,borderRadius:'50%',border:'2px solid rgba(255,255,255,0.3)',borderTop:'2px solid #fff',animation:'spin 0.9s linear infinite',display:'inline-block' }} /> Generating...</>
            ) : '✨ Generate Embeddings'}
          </button>

          {/* Suggestions */}
          <div style={{ marginTop: 28 }}>
            <p style={{ margin:'0 0 12px', fontSize:12, color:'#334155', fontWeight:600, textTransform:'uppercase', letterSpacing:'0.08em' }}>
              Try asking...
            </p>
            <div style={{ display:'flex', flexWrap:'wrap', gap:8 }}>
              {suggestionQueries.map(q => (
                <button key={q} onClick={() => setQuery(q)} style={{
                  padding:'8px 14px', borderRadius:99, fontSize:13,
                  background:'rgba(99,102,241,0.08)', border:'1px solid rgba(99,102,241,0.2)',
                  color:'#818cf8', cursor:'pointer', transition:'all 0.2s',
                }}
                  onMouseEnter={e=>{(e.currentTarget as HTMLElement).style.background='rgba(99,102,241,0.2)';}}
                  onMouseLeave={e=>{(e.currentTarget as HTMLElement).style.background='rgba(99,102,241,0.08)';}}
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* ── CHAT AREA ── */}
      <div style={{
        background: '#16161f', border: '1px solid rgba(255,255,255,0.07)',
        borderRadius: 16, minHeight: 380,
        display: 'flex', flexDirection: 'column',
        maxHeight: 520, overflowY: 'auto',
        padding: messages.length === 0 ? '32px' : '20px',
      }}>
        {messages.length === 0 && (
          <div style={{ flex:1, display:'flex', flexDirection:'column', alignItems:'center', justifyContent:'center', gap:12, color:'#334155' }}>
            <span style={{ fontSize:48 }}>💬</span>
            <p style={{ margin:0, fontSize:15, fontWeight:600, color:'#475569' }}>No messages yet</p>
            <p style={{ margin:0, fontSize:13 }}>Generate embeddings then ask a question!</p>
          </div>
        )}

        {messages.map((msg, i) => {
          const isUser = msg.type === 'user';
          return (
            <div key={msg.id} style={{
              display:'flex',
              justifyContent: isUser ? 'flex-end' : 'flex-start',
              marginBottom: 16,
              animation: `fadeUp 0.3s ease ${i===messages.length-1?'0':'0'}s both`,
            }}>
              {/* Avatar (assistant) */}
              {!isUser && (
                <div style={{
                  width:32, height:32, borderRadius:'50%', flexShrink:0,
                  background:'linear-gradient(135deg, #6366f1, #a855f7)',
                  display:'flex', alignItems:'center', justifyContent:'center',
                  fontSize:15, marginRight:10, alignSelf:'flex-end',
                  boxShadow:'0 0 12px rgba(99,102,241,0.4)',
                }}>✦</div>
              )}

              <div style={{ maxWidth: '72%', display:'flex', flexDirection:'column', gap:4, alignItems: isUser?'flex-end':'flex-start' }}>
                <div style={{
                  padding:'14px 18px', borderRadius: isUser ? '18px 18px 4px 18px' : '18px 18px 18px 4px',
                  background: isUser
                    ? 'linear-gradient(135deg, #6366f1, #a855f7)'
                    : msg.error ? 'rgba(244,63,94,0.1)' : 'rgba(255,255,255,0.05)',
                  border: isUser ? 'none' : msg.error ? '1px solid rgba(244,63,94,0.25)' : '1px solid rgba(255,255,255,0.07)',
                  boxShadow: isUser ? '0 4px 20px rgba(99,102,241,0.35)' : 'none',
                }}>
                  <p style={{ margin:0, fontSize:14, color: isUser?'#fff': msg.error?'#fda4af':'#e2e8f0', lineHeight:1.65, whiteSpace:'pre-wrap' }}>
                    {msg.content}
                  </p>
                  {msg.error && <p style={{ margin:'8px 0 0', fontSize:12, color:'#f87171', fontWeight:600 }}>⚠ {msg.error}</p>}

                  {/* Sources */}
                  {msg.sources && msg.sources.length > 0 && (
                    <div style={{ marginTop:16, paddingTop:14, borderTop:'1px solid rgba(255,255,255,0.08)' }}>
                      <p style={{ margin:'0 0 8px', fontSize:11, fontWeight:700, color:'#a5b4fc', letterSpacing:'0.06em', textTransform:'uppercase' }}>📚 Sources</p>
                      <div style={{ display:'flex', flexDirection:'column', gap:6 }}>
                        {msg.sources.map((src, idx) => (
                          <div key={idx} style={{
                            background:'rgba(255,255,255,0.04)', border:'1px solid rgba(255,255,255,0.07)',
                            borderRadius:8, padding:'8px 12px',
                          }}>
                            <p style={{ margin:'0 0 2px', fontSize:12, fontWeight:700, color:'#f1f5f9' }}>{src.title}</p>
                            <div style={{ display:'flex', justifyContent:'space-between', alignItems:'center' }}>
                              <span style={{ fontSize:11, color:'#64748b' }}>by {src.author}</span>
                              {src.relevance && (
                                <span style={{ fontSize:11, color:'#818cf8', fontWeight:600 }}>
                                  {(src.relevance * 100).toFixed(0)}% match
                                </span>
                              )}
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
                <span style={{ fontSize:11, color:'#334155', padding:'0 6px' }}>{msg.timestamp}</span>
              </div>

              {/* Avatar (user) */}
              {isUser && (
                <div style={{
                  width:32, height:32, borderRadius:'50%', flexShrink:0,
                  background:'linear-gradient(135deg, #a855f7, #ec4899)',
                  display:'flex', alignItems:'center', justifyContent:'center',
                  fontSize:15, marginLeft:10, alignSelf:'flex-end',
                }}>👤</div>
              )}
            </div>
          );
        })}

        {/* Typing indicator */}
        {loading && (
          <div style={{ display:'flex', justifyContent:'flex-start', marginBottom:16 }}>
            <div style={{ width:32,height:32,borderRadius:'50%',background:'linear-gradient(135deg,#6366f1,#a855f7)',display:'flex',alignItems:'center',justifyContent:'center',fontSize:15,marginRight:10,alignSelf:'flex-end' }}>✦</div>
            <div style={{
              background:'rgba(255,255,255,0.05)', border:'1px solid rgba(255,255,255,0.07)',
              borderRadius:'18px 18px 18px 4px', overflow:'hidden',
            }}>
              <TypingIndicator />
            </div>
          </div>
        )}

        <div ref={messagesEndRef} />
      </div>

      {/* ── INPUT ── */}
      <form onSubmit={handleSubmit} style={{ display:'flex', gap:12, alignItems:'stretch' }}>
        <input
          type="text"
          value={query}
          onChange={e => setQuery(e.target.value)}
          placeholder="Ask a question about books..."
          disabled={loading}
          className="input-dark"
          style={{
            flex:1, padding:'15px 20px', fontSize:15,
            background:'rgba(255,255,255,0.04)',
            border:'1px solid rgba(255,255,255,0.09)',
            borderRadius:14, color:'#f1f5f9',
          }}
        />
        <button
          type="submit"
          disabled={loading || !query.trim()}
          className="btn-neon"
          style={{
            padding:'15px 28px', fontSize:15,
            display:'flex', alignItems:'center', gap:8,
            opacity: (loading||!query.trim()) ? 0.5 : 1,
            cursor: (loading||!query.trim()) ? 'not-allowed' : 'pointer',
          }}
        >
          {loading ? (
            <><span style={{ width:16,height:16,borderRadius:'50%',border:'2px solid rgba(255,255,255,0.3)',borderTop:'2px solid #fff',animation:'spin 0.9s linear infinite',display:'inline-block' }}/> Thinking...</>
          ) : (
            <><span>↗</span> Send</>
          )}
        </button>
      </form>

      {/* Hints */}
      <p style={{ margin:0, fontSize:12, color:'#334155', textAlign:'center' }}>
        💡 Generate embeddings first, then ask about any book in the collection
      </p>

      <style>{`
        @keyframes fadeUp { from{opacity:0;transform:translateY(12px);}to{opacity:1;transform:translateY(0);} }
        @keyframes spin   { to{transform:rotate(360deg);} }
        .typing-dot { animation-name: typingDot; animation-duration: 1.2s; animation-timing-function: ease-in-out; animation-iteration-count: infinite; }
        .typing-dot:nth-child(1){animation-delay:0s;}
        .typing-dot:nth-child(2){animation-delay:0.2s;}
        .typing-dot:nth-child(3){animation-delay:0.4s;}
        @keyframes typingDot{0%,60%,100%{transform:translateY(0);opacity:0.4;}30%{transform:translateY(-6px);opacity:1;}}
      `}</style>
    </div>
  );
}
