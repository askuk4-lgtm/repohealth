"""Commit endpoints"""

from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db, Commit, Repository
from app.schemas import CommitResponse, CommitListResponse

router = APIRouter()

@router.get("/commits", response_model=CommitListResponse)
async def list_commits(
    repo_id: str,
    skip: int = Query(0),
    limit: int = Query(50),
    db: Session = Depends(get_db)
):
    """List commits for a repository"""
    query = db.query(Commit).filter(Commit.repository_id == repo_id)
    
    total = query.count()
    commits = query.order_by(Commit.commit_date.desc()).offset(skip).limit(limit).all()
    
    return CommitListResponse(
        items=commits,
        total=total,
        page=skip // limit + 1 if limit > 0 else 1,
        per_page=limit
    )

@router.get("/commits/{commit_sha}", response_model=CommitResponse)
async def get_commit(
    commit_sha: str,
    db: Session = Depends(get_db)
):
    """Get commit details"""
    commit = db.query(Commit).filter(Commit.sha == commit_sha).first()
    
    if not commit:
        return {"error": "Commit not found"}, 404
    
    return commit

@router.get("/commits/top-impact")
async def get_top_impact_commits(
    repo_id: str,
    limit: int = Query(10),
    db: Session = Depends(get_db)
):
    """Get commits with highest health impact"""
    commits = db.query(Commit)\
        .filter(Commit.repository_id == repo_id)\
        .order_by(Commit.health_delta.desc())\
        .limit(limit)\
        .all()
    
    return {"commits": commits}
