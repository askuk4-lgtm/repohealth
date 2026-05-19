'use client'

import { motion } from 'framer-motion'
import { HealthTimeline } from '@/components/charts/health-timeline'
import { HealthRing } from '@/components/charts/health-ring'

export function OverviewPage() {
  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.1,
        delayChildren: 0.2,
      },
    },
  }

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: { type: 'spring', stiffness: 300, damping: 30 },
    },
  }

  return (
    <motion.div
      variants={containerVariants}
      initial="hidden"
      animate="visible"
      className="space-y-6"
    >
      {/* CTA Banner */}
      <motion.div
        variants={itemVariants}
        className="card bg-gradient-to-r from-[rgba(99,120,255,0.12)] to-[rgba(124,58,237,0.12)] border-[rgba(99,120,255,0.2)]"
      >
        <div className="flex items-center gap-6">
          <span className="text-4xl">🚀</span>
          <div className="flex-1">
            <h3 className="text-lg font-bold text-white">Health improved +5.2 pts this week</h3>
            <p className="text-sm text-gray-400 mt-1">
              api-gateway is trending up after the auth middleware refactor. data-pipeline needs attention — 3 critical issues found.
            </p>
          </div>
          <button className="btn-primary whitespace-nowrap">
            View Insights →
          </button>
        </div>
      </motion.div>

      {/* Global Stats */}
      <motion.div variants={itemVariants} className="grid grid-cols-1 md:grid-cols-4 gap-4">
        {[
          { label: 'Avg Health Score', value: '71.5', delta: '+2.4%', color: 'from-cyan to-electric' },
          { label: 'Commits This Week', value: '47', delta: '-12%', color: 'from-violet to-magenta' },
          { label: 'Open Issues', value: '33', delta: '→ no change', color: 'from-red to-amber' },
          { label: 'Avg Test Coverage', value: '71%', delta: '+3.2%', color: 'from-green to-cyan' },
        ].map((stat) => (
          <motion.div
            key={stat.label}
            whileHover={{ y: -2 }}
            className="card border-[rgba(99,120,255,0.1)]"
          >
            <div className={`h-1 bg-gradient-to-r ${stat.color} rounded-full mb-3`} />
            <p className="metric-label">{stat.label}</p>
            <p className="stat-value text-white mt-2">{stat.value}</p>
            <p className={`text-xs font-semibold mt-2 ${stat.delta.includes('+') ? 'text-green' : 'text-red'}`}>
              {stat.delta}
            </p>
          </motion.div>
        ))}
      </motion.div>

      {/* Charts */}
      <motion.div variants={itemVariants} className="grid grid-cols-1 lg:grid-cols-3 gap-4">
        <div className="lg:col-span-2">
          <HealthTimeline />
        </div>
        <div>
          <HealthRing />
        </div>
      </motion.div>
    </motion.div>
  )
}
