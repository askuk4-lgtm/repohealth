"""Insights endpoints"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, Repository, Insight
from app.schemas import InsightsListResponse, InsightResponse

router = APIRouter()

@router.get("/repos/{repo_id}/insights", response_model=InsightsListResponse)
async def get_insights(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Get AI insights for repository"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # Fetch insights by type
    critical = db.query(Insight).filter(
        Insight.repository_id == repo_id,
        Insight.insight_type == "critical",
        Insight.is_active == True
    ).all()
    
    warning = db.query(Insight).filter(
        Insight.repository_id == repo_id,
        Insight.insight_type == "warning",
        Insight.is_active == True
    ).all()
    
    opportunity = db.query(Insight).filter(
        Insight.repository_id == repo_id,
        Insight.insight_type == "opportunity",
        Insight.is_active == True
    ).all()
    
    positive = db.query(Insight).filter(
        Insight.repository_id == repo_id,
        Insight.insight_type == "positive",
        Insight.is_active == True
    ).all()
    
    return InsightsListResponse(
        critical=critical,
        warning=warning,
        opportunity=opportunity,
        positive=positive
    )

@router.post("/repos/{repo_id}/insights/regenerate")
async def regenerate_insights(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Force regeneration of insights"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # Queue insight generation
    from app.tasks.analysis import generate_insights
    generate_insights.delay(repo_id)
    
    return {
        "status": "queued",
        "message": f"Insight generation queued for {repo.name}",
        "repository_id": repo_id
    }
