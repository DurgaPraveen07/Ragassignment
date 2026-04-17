// src/app/qna/page.tsx

import QnA from '@/components/QnA';

export const metadata = {
  title: 'Ask Questions - Document Intelligence Platform',
  description: 'Ask questions about books and get AI-powered answers with relevant sources',
};

export default function QnAPage() {
  return (
    <div className="h-[calc(100vh-200px)]">
      <QnA />
    </div>
  );
}
