// pages/qna/index.tsx

import QnA from '../../components/QnA';
import Head from 'next/head';

export default function QnAPage() {
  return (
    <>
      <Head>
        <title>Ask Questions - Document Intelligence Platform</title>
        <meta name="description" content="Ask questions about books and get AI-powered answers with relevant sources" />
      </Head>
      <div className="h-[calc(100vh-200px)]">
        <QnA />
      </div>
    </>
  );
}
