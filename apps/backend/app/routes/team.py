"""Team analytics endpoints"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db, Repository, Commit
from app.schemas import TeamAnalyticsResponse, ContributorResponse

router = APIRouter()

@router.get("/repos/{repo_id}/team", response_model=TeamAnalyticsResponse)
async def get_team_analytics(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Get team analytics for repository"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    # Get contributor stats
    commits = db.query(Commit).filter(Commit.repository_id == repo_id).all()
    
    contributor_stats = {}
    for commit in commits:
        if commit.author_name not in contributor_stats:
            contributor_stats[commit.author_name] = {
                "name": commit.author_name,
                "email": commit.author_email,
                "commits": 0
            }
        contributor_stats[commit.author_name]["commits"] += 1
    
    # Sort by commits
    sorted_contributors = sorted(
        contributor_stats.values(),
        key=lambda x: x["commits"],
        reverse=True
    )
    
    total_commits = len(commits)
    top_contributors = [
        ContributorResponse(
            name=c["name"],
            email=c["email"],
            commits=c["commits"],
            percentage=(c["commits"] / total_commits * 100) if total_commits > 0 else 0
        )
        for c in sorted_contributors[:10]
    ]
    
    return TeamAnalyticsResponse(
        repository_id=repo_id,
        total_contributors=len(contributor_stats),
        top_contributors=top_contributors,
        bus_factor_analysis={
            "repository_id": repo_id,
            "bus_factor": repo.bus_factor,
            "risk_level": "critical" if repo.bus_factor <= 1 else "high" if repo.bus_factor <= 2 else "moderate" if repo.bus_factor <= 3 else "healthy",
            "top_contributors": [c.name for c in top_contributors[:3]]
        },
        avg_commits_per_contributor=total_commits / len(contributor_stats) if contributor_stats else 0
    )
