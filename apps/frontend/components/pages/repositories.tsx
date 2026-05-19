'use client'

import { motion } from 'framer-motion'

export function RepositoriesPage() {
  const repos = [
    { id: 'r1', name: 'api-gateway', health: 78, status: 'healthy', desc: 'Core API gateway with rate limiting' },
    { id: 'r2', name: 'data-pipeline', health: 52, status: 'warning', desc: 'Streaming data ingestion' },
    { id: 'r3', name: 'frontend-app', health: 91, status: 'excellent', desc: 'Next.js customer dashboard' },
    { id: 'r4', name: 'auth-service', health: 65, status: 'moderate', desc: 'OAuth2 + JWT authentication' },
  ]

  const healthColor = (score: number) => {
    if (score >= 85) return 'from-green to-cyan'
    if (score >= 70) return 'from-cyan to-electric'
    if (score >= 55) return 'from-amber to-orange'
    return 'from-red to-pink'
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold">Repositories</h1>
        <p className="text-gray-400 mt-1">Monitor health across all your connected repos</p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        {repos.map((repo) => (
          <motion.div
            key={repo.id}
            whileHover={{ y: -4 }}
            className="card border-[rgba(99,120,255,0.1)] cursor-pointer"
          >
            <div className={`h-1 bg-gradient-to-r ${healthColor(repo.health)} rounded-full mb-4`} />
            <div className="flex justify-between items-start gap-4 mb-3">
              <div>
                <h3 className="font-bold text-white">{repo.name}</h3>
                <p className="text-sm text-gray-400 mt-1">{repo.desc}</p>
              </div>
              <div className="text-right flex-shrink-0">
                <p className="stat-value text-white">{repo.health}</p>
              </div>
            </div>

            <div className="flex gap-2 mt-4">
              <button className="btn-secondary text-xs">Commits</button>
              <button className="btn-secondary text-xs">Ask AI</button>
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  )
}
