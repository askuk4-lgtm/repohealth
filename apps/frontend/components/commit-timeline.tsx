'use client'

import { useState } from 'react'
import { motion, AnimatePresence } from 'framer-motion'

interface Commit {
  sha: string
  message: string
  author: string
  date: string
  impact: number
}

export function CommitTimeline() {
  const commits: Commit[] = [
    {
      sha: '4f8a2b1',
      message: 'refactor: extract auth middleware',
      author: 'Sarah Chen',
      date: '2 hours ago',
      impact: 4.2
    },
    {
      sha: '7c3e9f2',
      message: 'feat: add rate limiting with Redis',
      author: 'Marcus Dev',
      date: '5 hours ago',
      impact: 2.1
    },
    {
      sha: '2a1d4e7',
      message: 'fix: database connection pool',
      author: 'Alex K.',
      date: '1 day ago',
      impact: -1.8
    }
  ]

  const [selected, setSelected] = useState<string | null>(null)

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="space-y-3"
    >
      {commits.map((commit, index) => (
        <motion.div
          key={commit.sha}
          initial={{ opacity: 0, x: -20 }}
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: index * 0.1 }}
          onClick={() => setSelected(selected === commit.sha ? null : commit.sha)}
          className="cursor-pointer"
        >
          <motion.div
            layout
            className={`p-3 rounded-lg border transition-all ${
              selected === commit.sha
                ? 'bg-[rgba(99,120,255,0.2)] border-[rgba(99,120,255,0.3)]'
                : 'bg-[rgba(99,120,255,0.05)] border-[rgba(99,120,255,0.1)] hover:border-[rgba(99,120,255,0.2)]'
            }`}
          >
            <div className="flex items-start justify-between gap-3 mb-2">
              <div className="flex-1 min-w-0">
                <div className="flex gap-2 items-center mb-1">
                  <code className="text-xs bg-[rgba(99,120,255,0.1)] px-2 py-1 rounded text-electric">
                    {commit.sha}
                  </code>
                  <span className={`text-xs font-bold px-2 py-1 rounded ${
                    commit.impact > 0 ? 'bg-green-500/20 text-green-400' : 'bg-red-500/20 text-red-400'
                  }`}>
                    {commit.impact > 0 ? '+' : ''}{commit.impact}
                  </span>
                </div>
                <p className="text-sm font-semibold truncate">{commit.message}</p>
              </div>
            </div>

            <div className="flex justify-between items-center text-xs text-gray-400">
              <span>{commit.author}</span>
              <span>{commit.date}</span>
            </div>

            <AnimatePresence>
              {selected === commit.sha && (
                <motion.div
                  initial={{ opacity: 0, height: 0 }}
                  animate={{ opacity: 1, height: 'auto' }}
                  exit={{ opacity: 0, height: 0 }}
                  className="mt-3 pt-3 border-t border-[rgba(99,120,255,0.1)]"
                >
                  <div className="grid grid-cols-2 gap-2 text-xs">
                    <div>
                      <p className="text-gray-500">Additions</p>
                      <p className="font-semibold text-green">+234</p>
                    </div>
                    <div>
                      <p className="text-gray-500">Deletions</p>
                      <p className="font-semibold text-red">-178</p>
                    </div>
                  </div>
                </motion.div>
              )}
            </AnimatePresence>
          </motion.div>
        </motion.div>
      ))}
    </motion.div>
  )
}
