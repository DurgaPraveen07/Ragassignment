// pages/index.tsx
import Link from 'next/link';

const features = [
  {
    icon: '🔍',
    title: 'Smart Search',
    desc: 'Semantic search that understands meaning, not just keywords. Discover books by topic, mood, and concept.',
    color: '#6366f1',
  },
  {
    icon: '🤖',
    title: 'AI-Powered Q&A',
    desc: 'Ask any question and get intelligent answers backed by real sources from the collection.',
    color: '#a855f7',
  },
  {
    icon: '⚡',
    title: 'Fast & Local',
    desc: 'Lightning-fast RAG pipeline with local LLM. No cloud dependencies, complete privacy.',
    color: '#06b6d4',
  },
];

const steps = [
  { n: '01', label: 'Add Books',           desc: 'Populate the collection via scraper or API',      color: '#6366f1' },
  { n: '02', label: 'Generate Embeddings', desc: 'Convert text into semantic vector representations', color: '#a855f7' },
  { n: '03', label: 'Ask Anything',        desc: 'RAG retrieves and AI synthesizes the answer',      color: '#06b6d4' },
];

const techStack = [
  { name: 'Next.js 16',       sub: 'React frontend',       icon: '▲' },
  { name: 'Django REST',      sub: 'Python backend',        icon: '🐍' },
  { name: 'ChromaDB / FAISS', sub: 'Vector database',       icon: '🗃️' },
  { name: 'LM Studio',        sub: 'Local LLM inference',   icon: '🧠' },
];

export default function Home() {
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 80 }}>

      {/* ── HERO ── */}
      <section style={{ textAlign: 'center', paddingTop: 40, position: 'relative' }}>
        {/* Glow backdrop */}
        <div style={{ position:'absolute', top:-100, left:'50%', transform:'translateX(-50%)', width:600, height:400, borderRadius:'50%', background:'radial-gradient(ellipse, rgba(99,102,241,0.18) 0%, transparent 70%)', pointerEvents:'none' }} />

        {/* Badge */}
        <div style={{ display:'inline-flex', alignItems:'center', gap:8, padding:'6px 16px', borderRadius:99, background:'rgba(99,102,241,0.12)', border:'1px solid rgba(99,102,241,0.3)', marginBottom:24 }}>
          <span style={{ width:8, height:8, borderRadius:'50%', background:'#6366f1', display:'inline-block', boxShadow:'0 0 10px #6366f1', animation:'pulseDot 2s ease-in-out infinite' }} />
          <span style={{ fontSize:13, color:'#a5b4fc', fontWeight:600 }}>AI-Powered Book Intelligence</span>
        </div>

        <h1 style={{
          fontSize: 'clamp(36px, 6vw, 72px)',
          fontWeight: 900,
          lineHeight: 1.1,
          letterSpacing: '-0.04em',
          marginBottom: 24,
          color: '#f1f5f9',
        }}>
          Discover Books with{' '}
          <span style={{
            background: 'linear-gradient(135deg, #6366f1, #a855f7, #06b6d4)',
            WebkitBackgroundClip: 'text',
            WebkitTextFillColor: 'transparent',
          }}>
            Artificial Intelligence
          </span>
        </h1>

        <p style={{ fontSize:18, color:'#64748b', maxWidth:560, margin:'0 auto 40px', lineHeight:1.7 }}>
          Semantic search, RAG-powered Q&A, and AI-generated summaries for your entire book collection — running locally.
        </p>

        {/* CTAs */}
        <div style={{ display:'flex', gap:14, justifyContent:'center', flexWrap:'wrap' }}>
          <Link href="/dashboard" style={{
            display:'inline-flex', alignItems:'center', gap:10,
            padding:'15px 32px', borderRadius:14, textDecoration:'none',
            background:'linear-gradient(135deg, #6366f1, #a855f7)',
            color:'#fff', fontSize:16, fontWeight:700,
            boxShadow:'0 8px 30px rgba(99,102,241,0.4)',
            transition:'all 0.2s',
          }}>
            📚 Explore Books →
          </Link>
          <Link href="/qna" style={{
            display:'inline-flex', alignItems:'center', gap:10,
            padding:'15px 32px', borderRadius:14, textDecoration:'none',
            background:'rgba(255,255,255,0.05)', border:'1px solid rgba(255,255,255,0.12)',
            color:'#e2e8f0', fontSize:16, fontWeight:700,
            transition:'all 0.2s',
          }}>
            ✦ Ask AI Questions
          </Link>
        </div>
      </section>

      {/* ── FEATURES ── */}
      <section>
        <h2 style={{ textAlign:'center', fontSize:32, fontWeight:800, color:'#f1f5f9', marginBottom:40, letterSpacing:'-0.02em' }}>
          Everything you need
        </h2>
        <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fit, minmax(280px, 1fr))', gap:20 }}>
          {features.map(({ icon, title, desc, color }) => (
            <div key={title} style={{
              background:'#16161f', border:'1px solid rgba(255,255,255,0.07)',
              borderRadius:18, padding:'32px 28px',
              position:'relative', overflow:'hidden',
              transition:'all 0.28s ease',
            }}
              onMouseEnter={e => {
                (e.currentTarget as HTMLElement).style.transform = 'translateY(-5px)';
                (e.currentTarget as HTMLElement).style.borderColor = `${color}55`;
                (e.currentTarget as HTMLElement).style.boxShadow = `0 20px 50px rgba(0,0,0,0.4), 0 0 30px ${color}22`;
              }}
              onMouseLeave={e => {
                (e.currentTarget as HTMLElement).style.transform = 'translateY(0)';
                (e.currentTarget as HTMLElement).style.borderColor = 'rgba(255,255,255,0.07)';
                (e.currentTarget as HTMLElement).style.boxShadow = 'none';
              }}
            >
              <div style={{ position:'absolute', top:-30, right:-30, width:100, height:100, borderRadius:'50%', background:color, opacity:0.1, filter:'blur(20px)' }} />
              <div style={{ fontSize:36, marginBottom:18 }}>{icon}</div>
              <h3 style={{ margin:'0 0 10px', fontSize:19, fontWeight:700, color:'#f1f5f9' }}>{title}</h3>
              <p style={{ margin:0, fontSize:14, color:'#64748b', lineHeight:1.7 }}>{desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* ── HOW IT WORKS ── */}
      <section style={{
        background:'#16161f', border:'1px solid rgba(255,255,255,0.07)',
        borderRadius:20, padding:'48px 40px',
        position:'relative', overflow:'hidden',
      }}>
        <div style={{ position:'absolute', top:0, left:'50%', transform:'translateX(-50%)', width:400, height:2, background:'linear-gradient(90deg, transparent, rgba(99,102,241,0.5), transparent)' }} />

        <h2 style={{ textAlign:'center', fontSize:30, fontWeight:800, color:'#f1f5f9', marginBottom:48, letterSpacing:'-0.02em' }}>
          How it works
        </h2>

        <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fit, minmax(220px, 1fr))', gap:32 }}>
          {steps.map(({ n, label, desc, color }) => (
            <div key={n} style={{ display:'flex', flexDirection:'column', alignItems:'center', textAlign:'center', gap:14 }}>
              <div style={{
                width:56, height:56, borderRadius:16,
                background:`linear-gradient(135deg, ${color}30, ${color}15)`,
                border:`1px solid ${color}40`,
                display:'flex', alignItems:'center', justifyContent:'center',
                fontSize:18, fontWeight:900, color,
                boxShadow:`0 0 20px ${color}25`,
              }}>
                {n}
              </div>
              <div>
                <p style={{ margin:'0 0 6px', fontSize:16, fontWeight:700, color:'#f1f5f9' }}>{label}</p>
                <p style={{ margin:0, fontSize:13, color:'#64748b', lineHeight:1.6 }}>{desc}</p>
              </div>
            </div>
          ))}
        </div>
      </section>

      {/* ── TECH STACK ── */}
      <section style={{ textAlign:'center' }}>
        <p style={{ margin:'0 0 24px', fontSize:12, color:'#334155', fontWeight:600, textTransform:'uppercase', letterSpacing:'0.1em' }}>Powered By</p>
        <div style={{ display:'grid', gridTemplateColumns:'repeat(auto-fit, minmax(180px, 1fr))', gap:14 }}>
          {techStack.map(({ name, sub, icon }) => (
            <div key={name} style={{
              background:'rgba(255,255,255,0.03)', border:'1px solid rgba(255,255,255,0.07)',
              borderRadius:14, padding:'20px 16px',
              display:'flex', flexDirection:'column', alignItems:'center', gap:8,
              transition:'border-color 0.2s',
            }}
              onMouseEnter={e => (e.currentTarget as HTMLElement).style.borderColor = 'rgba(99,102,241,0.35)'}
              onMouseLeave={e => (e.currentTarget as HTMLElement).style.borderColor = 'rgba(255,255,255,0.07)'}
            >
              <span style={{ fontSize:24 }}>{icon}</span>
              <p style={{ margin:0, fontSize:14, fontWeight:700, color:'#e2e8f0' }}>{name}</p>
              <p style={{ margin:0, fontSize:12, color:'#475569' }}>{sub}</p>
            </div>
          ))}
        </div>
      </section>

      {/* ── FOOTER CTA ── */}
      <section style={{
        textAlign:'center', padding:'48px 0',
        borderTop:'1px solid rgba(255,255,255,0.06)',
      }}>
        <p style={{ margin:'0 0 8px', fontSize:13, color:'#475569' }}>Ready to dive in?</p>
        <h2 style={{ margin:'0 0 28px', fontSize:28, fontWeight:800, color:'#f1f5f9' }}>
          Start exploring your collection
        </h2>
        <Link href="/dashboard" style={{
          display:'inline-flex', alignItems:'center', gap:10,
          padding:'15px 36px', borderRadius:14, textDecoration:'none',
          background:'linear-gradient(135deg, #6366f1, #a855f7)',
          color:'#fff', fontSize:16, fontWeight:700,
          boxShadow:'0 8px 30px rgba(99,102,241,0.4)',
        }}>
          Get Started →
        </Link>
      </section>

      <style>{`
        @keyframes pulseDot {
          0%,100%{box-shadow:0 0 6px #6366f1;}
          50%{box-shadow:0 0 18px #6366f1;}
        }
      `}</style>
    </div>
  );
}
