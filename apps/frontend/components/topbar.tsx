'use client'

import { motion } from 'framer-motion'

interface TopBarProps {
  onToggleCopilot: () => void
}

export function TopBar({ onToggleCopilot }: TopBarProps) {
  return (
    <motion.div
      initial={{ y: -50 }}
      animate={{ y: 0 }}
      transition={{ duration: 0.5 }}
      className="sticky top-0 z-10 bg-gradient-to-b from-[rgba(8,10,15,0.95)] to-[rgba(8,10,15,0.7)] backdrop-blur-[20px] border-b border-[rgba(99,120,255,0.07)] px-7 h-16 flex items-center justify-between"
    >
      <div>
        <h1 className="text-lg font-bold text-gray-100">Overview</h1>
        <p className="text-xs text-gray-500">acme-corp · 4 repositories</p>
      </div>

      <div className="flex items-center gap-4">
        <input
          type="text"
          placeholder="Search repos, commits, files… (⌘K)"
          readOnly
          className="hidden md:block px-3 py-2 bg-[rgba(13,16,23,0.8)] border border-[rgba(99,120,255,0.1)] rounded-lg text-sm text-gray-400 focus:outline-none focus:border-electric"
        />

        <motion.button
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
          onClick={onToggleCopilot}
          className="p-2 hover:bg-[rgba(99,120,255,0.1)] rounded-lg transition-colors"
          title="AI Copilot"
        >
          🤖
        </motion.button>

        <motion.button
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.95 }}
          className="p-2 hover:bg-[rgba(99,120,255,0.1)] rounded-lg transition-colors relative"
          title="Notifications"
        >
          🔔
          <span className="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full" />
        </motion.button>

        <div className="w-8 h-8 rounded-full bg-gradient-to-r from-electric to-violet flex items-center justify-center text-white text-xs font-bold cursor-pointer">
          AC
        </div>
      </div>
    </motion.div>
  )
}
