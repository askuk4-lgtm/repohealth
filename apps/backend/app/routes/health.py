"""Health endpoints"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import Optional

from app.database import get_db, Repository, HealthTimeline
from app.schemas import HealthScoreResponse, HealthTimelineResponse, HealthTimelineEntry
from app.services.health_scoring import HealthScoringEngine, HealthMetrics

router = APIRouter()

@router.get("/repos/{repo_id}/health", response_model=HealthScoreResponse)
async def get_repo_health(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Get repository health score"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    return HealthScoreResponse(
        repository_id=repo_id,
        score=repo.current_health_score,
        status=repo.health_status,
        updated_at=repo.health_updated_at or datetime.utcnow(),
        test_coverage=repo.test_coverage,
        maintainability=repo.maintainability_index,
        architecture=repo.complexity_score,  # Simplified
        security=repo.security_score,
        bus_factor_score=repo.bus_factor,
        week_delta=0.0,
        month_delta=0.0
    )

@router.get("/repos/{repo_id}/health/timeline", response_model=HealthTimelineResponse)
async def get_health_timeline(
    repo_id: str,
    period: str = Query("30d", regex="^(30d|90d|all)$"),
    db: Session = Depends(get_db)
):
    """Get repository health score timeline"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # Calculate time range
    if period == "30d":
        since = datetime.utcnow() - timedelta(days=30)
    elif period == "90d":
        since = datetime.utcnow() - timedelta(days=90)
    else:
        since = datetime.min
    
    # Fetch timeline
    timeline = db.query(HealthTimeline).filter(
        HealthTimeline.repository_id == repo_id,
        HealthTimeline.timestamp >= since
    ).order_by(HealthTimeline.timestamp).all()
    
    entries = [
        HealthTimelineEntry(
            timestamp=entry.timestamp,
            score=entry.score
        )
        for entry in timeline
    ]
    
    # Calculate stats
    scores = [e.score for e in entries]
    avg_score = sum(scores) / len(scores) if scores else 0
    
    return HealthTimelineResponse(
        repository_id=repo_id,
        period=period,
        entries=entries,
        current_score=repo.current_health_score,
        average_score=avg_score,
        trend="up" if scores[-1] > scores[0] if len(scores) > 1 else "stable"
    )

@router.post("/repos/{repo_id}/health/recalculate")
async def recalculate_health(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Trigger health recalculation"""
    from app.tasks.analysis import analyze_repository_health
    
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # Queue analysis task
    analyze_repository_health.delay(repo_id)
    
    return {
        "status": "queued",
        "message": f"Health recalculation queued for {repo.name}",
        "repository_id": repo_id
    }

@router.get("/health/system")
async def system_health():
    """System health check"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "version": "1.0.0"
    }
