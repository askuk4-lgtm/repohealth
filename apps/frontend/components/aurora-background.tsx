'use client'

import { motion } from 'framer-motion'

export function AuroraBackground() {
  return (
    <>
      <div className="aurora-bg">
        <motion.div
          className="orb orb-1"
          animate={{ y: [0, -20, 0] }}
          transition={{ duration: 8, repeat: Infinity, ease: 'easeInOut' }}
        />
        <motion.div
          className="orb orb-2"
          animate={{ y: [0, 20, 0] }}
          transition={{ duration: 10, repeat: Infinity, ease: 'easeInOut' }}
        />
        <motion.div
          className="orb orb-3"
          animate={{ x: [-20, 20, -20], y: [0, -10, 0] }}
          transition={{ duration: 6, repeat: Infinity, ease: 'easeInOut', delay: 2 }}
        />
      </div>
      <div className="grid-bg" />
    </>
  )
}
