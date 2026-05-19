'use client'

import { motion } from 'framer-motion'
import Link from 'next/link'

const navItems = [
  { id: 'overview', icon: '◉', label: 'Overview' },
  { id: 'repositories', icon: '⬡', label: 'Repositories' },
  { id: 'commits', icon: '◈', label: 'Commit Intelligence' },
  { id: 'insights', icon: '◆', label: 'AI Insights', badge: 5 },
  { id: 'architecture', icon: '◎', label: 'Architecture' },
  { id: 'prs', icon: '⟐', label: 'PR Predictions' },
  { id: 'team', icon: '◒', label: 'Team Analytics' },
]

interface SidebarProps {
  currentPage: string
  onNavigate: (page: any) => void
}

export function Sidebar({ currentPage, onNavigate }: SidebarProps) {
  return (
    <motion.aside
      initial={{ x: -100 }}
      animate={{ x: 0 }}
      transition={{ duration: 0.5 }}
      className="w-56 bg-gradient-to-b from-[rgba(8,10,15,0.99)] to-[rgba(13,16,23,0.97)] border-r border-[rgba(99,120,255,0.07)] flex flex-col overflow-hidden"
    >
      {/* Logo */}
      <div className="p-6 border-b border-[rgba(99,120,255,0.07)]">
        <div className="text-2xl font-bold bg-gradient-to-r from-cyan via-electric to-violet bg-clip-text text-transparent">
          ⬡ RepoScope
        </div>
        <div className="text-xs text-gray-500 mt-1 uppercase tracking-widest">Health Intelligence</div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 p-4 space-y-1 overflow-y-auto">
        <div className="text-xs font-semibold text-gray-600 uppercase tracking-wider px-3 py-2">Navigation</div>
        {navItems.map((item) => (
          <motion.button
            key={item.id}
            onClick={() => onNavigate(item.id)}
            whileHover={{ x: 4 }}
            className={`w-full flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-all ${
              currentPage === item.id
                ? 'bg-[rgba(99,120,255,0.15)] text-electric border border-[rgba(99,120,255,0.2)]'
                : 'text-gray-400 hover:bg-[rgba(99,120,255,0.08)] hover:text-gray-200'
            }`}
          >
            <span className="text-lg">{item.icon}</span>
            <span className="flex-1">{item.label}</span>
            {item.badge && (
              <span className="bg-red-500 text-white text-xs font-bold px-2 py-0.5 rounded-full">
                {item.badge}
              </span>
            )}
          </motion.button>
        ))}
      </nav>

      {/* User Area */}
      <div className="p-4 border-t border-[rgba(99,120,255,0.07)]">
        <motion.div
          whileHover={{ scale: 1.02 }}
          className="flex items-center gap-3 p-3 rounded-lg bg-[rgba(99,120,255,0.06)] border border-[rgba(99,120,255,0.1)] cursor-pointer"
        >
          <div className="w-8 h-8 rounded-full bg-gradient-to-r from-electric to-violet flex items-center justify-center text-white text-xs font-bold">
            AC
          </div>
          <div className="flex-1 min-w-0">
            <div className="text-sm font-semibold text-gray-100">Aryan C.</div>
            <div className="text-xs text-electric">Pro Plan</div>
          </div>
        </motion.div>
      </div>
    </motion.aside>
  )
}
