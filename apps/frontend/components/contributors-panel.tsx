'use client'

import { motion } from 'framer-motion'

interface Contributor {
  name: string
  commits: number
  percentage: number
}

export function ContributorsPanel() {
  const contributors: Contributor[] = [
    { name: 'Sarah Chen', commits: 312, percentage: 67 },
    { name: 'Marcus Dev', commits: 98, percentage: 21 },
    { name: 'Priya M.', commits: 44, percentage: 9 },
    { name: 'Alex K.', commits: 14, percentage: 3 }
  ]

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="space-y-4"
    >
      {contributors.map((contributor) => (
        <motion.div
          key={contributor.name}
          whileHover={{ x: 2 }}
          className="flex items-center gap-3"
        >
          <div className="w-10 h-10 rounded-full bg-gradient-to-r from-electric to-violet flex items-center justify-center text-white text-xs font-bold flex-shrink-0">
            {contributor.name.substring(0, 2).toUpperCase()}
          </div>
          
          <div className="flex-1 min-w-0">
            <div className="flex justify-between items-center mb-1">
              <p className="font-semibold text-sm">{contributor.name}</p>
              <p className="text-xs text-gray-400">{contributor.commits}</p>
            </div>
            
            <div className="w-full h-2 bg-[rgba(99,120,255,0.1)] rounded-full overflow-hidden">
              <motion.div
                initial={{ width: 0 }}
                animate={{ width: `${contributor.percentage}%` }}
                transition={{ duration: 0.8, delay: 0.1 }}
                className="h-full bg-gradient-to-r from-electric to-violet"
              />
            </div>
            
            <p className="text-xs text-gray-500 mt-1">{contributor.percentage}% of commits</p>
          </div>
        </motion.div>
      ))}
    </motion.div>
  )
}
