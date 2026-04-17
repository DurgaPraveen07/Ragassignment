// pages/dashboard/index.tsx

import Dashboard from '../../components/Dashboard';
import Head from 'next/head';

export default function DashboardPage() {
  return (
    <>
      <Head>
        <title>Book Dashboard - Document Intelligence Platform</title>
        <meta name="description" content="Browse and explore books in our collection with advanced search and filtering" />
      </Head>
      <Dashboard />
    </>
  );
}
