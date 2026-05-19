'use client'

import { useSession } from 'next-auth/react'
import { redirect } from 'next/navigation'
import { Dashboard } from '@/components/dashboard'
import { AuroraBackground } from '@/components/aurora-background'

export default function Home() {
  const { data: session, status } = useSession()

  if (status === 'loading') {
    return (
      <div className="flex items-center justify-center h-screen">
        <div className="text-center">
          <div className="mb-4 text-4xl">⬡</div>
          <h1 className="text-2xl font-bold">RepoScope</h1>
          <p className="text-gray-400 mt-2">Loading...</p>
        </div>
      </div>
    )
  }

  if (!session) {
    redirect('/auth/signin')
  }

  return (
    <>
      <AuroraBackground />
      <Dashboard />
    </>
  )
}
