// components/Navigation.tsx
'use client';

import Link from 'next/link';
import { useRouter } from 'next/router';
import { useState } from 'react';

export default function Navigation() {
  const router = useRouter();
  const [mobileOpen, setMobileOpen] = useState(false);

  const isActive = (path: string) =>
    router.pathname === path || router.pathname.startsWith(path + '/');

  const links = [
    { href: '/dashboard', label: 'Dashboard', icon: '◈' },
    { href: '/qna',       label: 'Ask AI',     icon: '✦' },
  ];

  return (
    <nav
      style={{
        background: 'rgba(10,10,15,0.85)',
        backdropFilter: 'blur(20px)',
        WebkitBackdropFilter: 'blur(20px)',
        borderBottom: '1px solid rgba(255,255,255,0.07)',
        position: 'sticky',
        top: 0,
        zIndex: 50,
      }}
    >
      <div style={{ maxWidth: 1200, margin: '0 auto', padding: '0 24px' }}>
        <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between', height: 64 }}>

          {/* Logo */}
          <Link href="/" style={{ textDecoration: 'none', display: 'flex', alignItems: 'center', gap: 10 }}>
            <span style={{
              width: 36, height: 36,
              background: 'linear-gradient(135deg, #6366f1, #a855f7)',
              borderRadius: 10,
              display: 'flex', alignItems: 'center', justifyContent: 'center',
              fontSize: 18,
              boxShadow: '0 0 20px rgba(99,102,241,0.4)',
            }}>📚</span>
            <span style={{
              fontSize: 18, fontWeight: 700,
              background: 'linear-gradient(135deg, #6366f1, #a855f7, #06b6d4)',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              letterSpacing: '-0.02em',
            }}>
              DocIntelligence
            </span>
          </Link>

          {/* Desktop Links */}
          <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
            {links.map(({ href, label, icon }) => {
              const active = isActive(href);
              return (
                <Link
                  key={href}
                  href={href}
                  style={{
                    display: 'flex', alignItems: 'center', gap: 8,
                    padding: '8px 18px', borderRadius: 10,
                    textDecoration: 'none', fontWeight: 600, fontSize: 14,
                    transition: 'all 0.2s',
                    background: active
                      ? 'linear-gradient(135deg, rgba(99,102,241,0.25), rgba(168,85,247,0.2))'
                      : 'transparent',
                    color: active ? '#a5b4fc' : '#94a3b8',
                    border: active ? '1px solid rgba(99,102,241,0.35)' : '1px solid transparent',
                    boxShadow: active ? '0 0 20px rgba(99,102,241,0.2)' : 'none',
                  }}
                >
                  <span style={{ fontSize: 16 }}>{icon}</span>
                  {label}
                </Link>
              );
            })}

            {/* GitHub badge */}
            <a
              href="https://github.com"
              target="_blank"
              rel="noopener noreferrer"
              style={{
                marginLeft: 8, padding: '8px 18px', borderRadius: 10,
                textDecoration: 'none', color: '#64748b', fontSize: 14,
                border: '1px solid rgba(255,255,255,0.07)',
                display: 'flex', alignItems: 'center', gap: 6,
                transition: 'all 0.2s',
              }}
              onMouseEnter={e => {
                (e.currentTarget as HTMLElement).style.color = '#f1f5f9';
                (e.currentTarget as HTMLElement).style.borderColor = 'rgba(255,255,255,0.2)';
              }}
              onMouseLeave={e => {
                (e.currentTarget as HTMLElement).style.color = '#64748b';
                (e.currentTarget as HTMLElement).style.borderColor = 'rgba(255,255,255,0.07)';
              }}
            >
              <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
                <path d="M12 0C5.374 0 0 5.373 0 12c0 5.302 3.438 9.8 8.207 11.387.599.111.793-.261.793-.577v-2.234c-3.338.726-4.033-1.416-4.033-1.416-.546-1.387-1.333-1.756-1.333-1.756-1.089-.745.083-.729.083-.729 1.205.084 1.839 1.237 1.839 1.237 1.07 1.834 2.807 1.304 3.492.997.107-.775.418-1.305.762-1.604-2.665-.305-5.467-1.334-5.467-5.931 0-1.311.469-2.381 1.236-3.221-.124-.303-.535-1.524.117-3.176 0 0 1.008-.322 3.301 1.23A11.509 11.509 0 0 1 12 5.803c1.02.005 2.047.138 3.006.404 2.291-1.552 3.297-1.23 3.297-1.23.653 1.653.242 2.874.118 3.176.77.84 1.235 1.911 1.235 3.221 0 4.609-2.807 5.624-5.479 5.921.43.372.823 1.102.823 2.222v3.293c0 .319.192.694.801.576C20.566 21.797 24 17.3 24 12c0-6.627-5.373-12-12-12z"/>
              </svg>
              GitHub
            </a>
          </div>
        </div>
      </div>
    </nav>
  );
}
