'use client'

import { motion } from 'framer-motion'
import { useEffect, useState } from 'react'

interface Insight {
  id: string
  title: string
  description: string
  type: 'critical' | 'warning' | 'opportunity' | 'positive'
}

export function InsightsPanel() {
  const [insights, setInsights] = useState<Insight[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Fetch insights
    const mockInsights: Insight[] = [
      {
        id: '1',
        title: 'Bus factor risk detected',
        description: '78% of auth-service commits come from a single contributor',
        type: 'critical'
      },
      {
        id: '2',
        title: 'Complexity spike in data-pipeline',
        description: 'Cyclomatic complexity increased 34% in 2 weeks',
        type: 'warning'
      },
      {
        id: '3',
        title: 'Test coverage gap',
        description: 'Payment processing module has 23% coverage',
        type: 'opportunity'
      }
    ]
    
    setInsights(mockInsights)
    setLoading(false)
  }, [])

  const typeColors = {
    critical: 'bg-red-500/10 border-red-500/20 text-red-400',
    warning: 'bg-amber-500/10 border-amber-500/20 text-amber-400',
    opportunity: 'bg-cyan-500/10 border-cyan-500/20 text-cyan-400',
    positive: 'bg-green-500/10 border-green-500/20 text-green-400'
  }

  const typeIcons = {
    critical: '🔴',
    warning: '⚠️',
    opportunity: '💡',
    positive: '✅'
  }

  if (loading) {
    return <div className="text-gray-400">Loading insights...</div>
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="space-y-3"
    >
      {insights.map((insight) => (
        <motion.div
          key={insight.id}
          whileHover={{ x: 4 }}
          className={`p-4 border rounded-lg ${typeColors[insight.type]}`}
        >
          <div className="flex gap-3">
            <span className="text-xl flex-shrink-0">{typeIcons[insight.type]}</span>
            <div className="flex-1">
              <h4 className="font-semibold text-sm mb-1">{insight.title}</h4>
              <p className="text-xs opacity-75">{insight.description}</p>
            </div>
          </div>
        </motion.div>
      ))}
    </motion.div>
  )
}
