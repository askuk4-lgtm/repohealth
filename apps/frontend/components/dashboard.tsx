'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Sidebar } from './sidebar'
import { TopBar } from './topbar'
import { OverviewPage } from './pages/overview'
import { RepositoriesPage } from './pages/repositories'

type Page = 'overview' | 'repositories' | 'commits' | 'insights' | 'architecture' | 'prs' | 'team' | 'settings'

export function Dashboard() {
  const [currentPage, setCurrentPage] = useState<Page>('overview')
  const [showCopilot, setShowCopilot] = useState(false)

  const renderPage = () => {
    switch (currentPage) {
      case 'overview':
        return <OverviewPage />
      case 'repositories':
        return <RepositoriesPage />
      default:
        return <OverviewPage />
    }
  }

  return (
    <div className="flex h-screen overflow-hidden">
      <Sidebar currentPage={currentPage} onNavigate={setCurrentPage} />

      <div className="flex flex-col flex-1 overflow-hidden">
        <TopBar onToggleCopilot={() => setShowCopilot(!showCopilot)} />

        <main className="flex-1 overflow-y-auto">
          <motion.div
            initial={{ opacity: 0, y: 10 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
            className="p-7"
          >
            {renderPage()}
          </motion.div>
        </main>
      </div>

      {/* AI Copilot Panel */}
      <motion.div
        initial={{ x: 400 }}
        animate={{ x: showCopilot ? 0 : 400 }}
        transition={{ type: 'spring', stiffness: 300, damping: 30 }}
        className="fixed right-0 top-0 bottom-0 w-96 bg-[rgba(8,10,15,0.97)] border-l border-[rgba(99,120,255,0.07)] backdrop-blur-[30px] z-20 flex flex-col"
      >
        {/* Copilot implementation would go here */}
      </motion.div>
    </div>
  )
}
