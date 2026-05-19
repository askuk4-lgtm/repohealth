'use client'

export function HealthTimeline() {
  return (
    <div className="card border-[rgba(99,120,255,0.1)]">
      <div className="flex justify-between items-center mb-4">
        <div>
          <h3 className="metric-label">Health Timeline</h3>
          <h2 className="text-lg font-bold text-white">72 → 78 pts</h2>
        </div>
        <div className="flex gap-2">
          <button className="btn-secondary text-xs">30d</button>
          <button className="btn-secondary text-xs">90d</button>
          <button className="btn-secondary text-xs">All</button>
        </div>
      </div>
      
      <div className="h-48 flex items-end justify-between gap-1 px-2">
        {[72, 68, 71, 75, 73, 70, 65, 62, 60, 64, 69, 74, 78].map((score, i) => (
          <div
            key={i}
            className="flex-1 bg-gradient-to-t from-electric to-cyan rounded-t opacity-60 hover:opacity-100 transition-opacity"
            style={{ height: `${(score / 80) * 100}%` }}
            title={`${score} pts`}
          />
        ))}
      </div>
    </div>
  )
}
