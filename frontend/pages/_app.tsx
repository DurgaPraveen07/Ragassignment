// pages/_app.tsx
import type { AppProps } from 'next/app';
import Head from 'next/head';
import Navigation from '../components/Navigation';
import '../styles/globals.css';

export default function App({ Component, pageProps }: AppProps) {
  return (
    <>
      <Head>
        <title>Document Intelligence Platform</title>
        <meta name="description" content="AI-powered book discovery, semantic search, and Q&A platform" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📚</text></svg>" />
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous" />
      </Head>

      <div style={{ minHeight: '100vh', background: '#0a0a0f' }}>
        <Navigation />
        <main style={{
          maxWidth: 1200,
          margin: '0 auto',
          padding: '40px 24px 80px',
        }}>
          <Component {...pageProps} />
        </main>
      </div>
    </>
  );
}
