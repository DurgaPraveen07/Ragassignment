// src/components/Navigation.tsx

'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { FiHome, FiMessageCircle, FiGithub } from 'react-icons/fi';

export default function Navigation() {
  const pathname = usePathname();

  const isActive = (path: string) => {
    return pathname === path || pathname.startsWith(path + '/');
  };

  return (
    <nav className="bg-gradient-to-r from-gray-900 to-gray-800 text-white shadow-lg sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-16">
          {/* Logo/Title */}
          <Link href="/" className="flex items-center gap-2 text-xl font-bold hover:text-blue-400 transition-colors">
            <span className="text-2xl">📚</span>
            <span>Document Intelligence</span>
          </Link>

          {/* Navigation Links */}
          <div className="flex items-center gap-1">
            {/* Dashboard Link */}
            <Link
              href="/dashboard"
              className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
                isActive('/dashboard')
                  ? 'bg-blue-600 text-white'
                  : 'text-gray-300 hover:bg-gray-700 hover:text-white'
              }`}
            >
              <FiHome className="text-lg" />
              <span className="hidden sm:inline">Dashboard</span>
            </Link>

            {/* QnA Link */}
            <Link
              href="/qna"
              className={`flex items-center gap-2 px-4 py-2 rounded-lg transition-all ${
                isActive('/qna')
                  ? 'bg-purple-600 text-white'
                  : 'text-gray-300 hover:bg-gray-700 hover:text-white'
              }`}
            >
              <FiMessageCircle className="text-lg" />
              <span className="hidden sm:inline">Q&A</span>
            </Link>

            {/* GitHub Link */}
            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              className="flex items-center gap-2 px-4 py-2 rounded-lg text-gray-300 hover:bg-gray-700 hover:text-white transition-all ml-2"
            >
              <FiGithub className="text-lg" />
              <span className="hidden sm:inline text-sm">GitHub</span>
            </a>
          </div>
        </div>
      </div>
    </nav>
  );
}
