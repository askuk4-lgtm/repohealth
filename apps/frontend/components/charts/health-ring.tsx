'use client'

export function HealthRing() {
  const score = 71.5
  const percentage = (score / 100) * 100

  return (
    <div className="card border-[rgba(99,120,255,0.1)] flex flex-col items-center justify-center">
      <div className="metric-label">Overall Health</div>
      
      <div className="relative w-40 h-40 mt-6">
        <svg viewBox="0 0 160 160" className="w-full h-full">
          <circle cx="80" cy="80" r="70" fill="none" stroke="rgba(99,120,255,0.1)" strokeWidth="8" />
          <circle
            cx="80"
            cy="80"
            r="70"
            fill="none"
            stroke="url(#gradient)"
            strokeWidth="8"
            strokeDasharray={`${(percentage / 100) * 440} 440`}
            strokeLinecap="round"
            transform="rotate(-90 80 80)"
          />
          <defs>
            <linearGradient id="gradient" x1="0%" y1="0%" x2="100%" y2="100%">
              <stop offset="0%" stopColor="#10f08a" />
              <stop offset="100%" stopColor="#00d4ff" />
            </linearGradient>
          </defs>
        </svg>
        
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <div className="stat-value text-green">{score.toFixed(1)}</div>
          <div className="metric-label mt-1">Good</div>
        </div>
      </div>

      <div className="flex gap-6 mt-8 text-center w-full">
        <div className="flex-1">
          <div className="stat-value text-green">3</div>
          <div className="metric-label">Healthy</div>
        </div>
        <div className="flex-1">
          <div className="stat-value text-amber">1</div>
          <div className="metric-label">Warning</div>
        </div>
        <div className="flex-1">
          <div className="stat-value text-red">0</div>
          <div className="metric-label">Critical</div>
        </div>
      </div>
    </div>
  )
}
