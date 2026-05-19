"""Repository endpoints"""

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import uuid

from app.database import get_db, Repository, Workspace
from app.schemas import RepositoryResponse, RepositoryCreate, RepositoryUpdate

router = APIRouter()

@router.get("/repos", response_model=List[RepositoryResponse])
async def list_repositories(
    workspace_id: Optional[str] = Query(None),
    status: Optional[str] = Query(None, regex="^(healthy|warning|critical)$"),
    skip: int = Query(0),
    limit: int = Query(10),
    db: Session = Depends(get_db)
):
    """List repositories"""
    query = db.query(Repository)
    
    if workspace_id:
        query = query.filter(Repository.workspace_id == workspace_id)
    
    if status:
        query = query.filter(Repository.health_status == status)
    
    repos = query.offset(skip).limit(limit).all()
    
    return repos

@router.get("/repos/{repo_id}", response_model=RepositoryResponse)
async def get_repository(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Get repository details"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    return repo

@router.post("/repos", response_model=RepositoryResponse)
async def create_repository(
    data: RepositoryCreate,
    workspace_id: str,
    db: Session = Depends(get_db)
):
    """Create new repository"""
    # Verify workspace exists
    workspace = db.query(Workspace).filter(Workspace.id == workspace_id).first()
    if not workspace:
        raise HTTPException(status_code=404, detail="Workspace not found")
    
    # Check max repos per workspace
    from app.config import settings
    count = db.query(Repository).filter(Repository.workspace_id == workspace_id).count()
    if count >= settings.MAX_REPOS_PER_WORKSPACE:
        raise HTTPException(status_code=400, detail="Max repositories reached for workspace")
    
    # Extract owner/repo from URL
    if "github.com" in data.github_url:
        parts = data.github_url.rstrip("/").split("/")
        owner = parts[-2]
        name = parts[-1].replace(".git", "")
    else:
        raise HTTPException(status_code=400, detail="Invalid GitHub URL")
    
    # Create repository
    repo = Repository(
        id=str(uuid.uuid4()),
        workspace_id=workspace_id,
        github_url=data.github_url,
        name=name,
        owner=owner,
        description=data.description
    )
    
    db.add(repo)
    db.commit()
    db.refresh(repo)
    
    # Queue initial analysis
    from app.tasks.analysis import analyze_repository_health
    analyze_repository_health.delay(repo.id)
    
    return repo

@router.patch("/repos/{repo_id}", response_model=RepositoryResponse)
async def update_repository(
    repo_id: str,
    data: RepositoryUpdate,
    db: Session = Depends(get_db)
):
    """Update repository"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    if data.description is not None:
        repo.description = data.description
    
    if data.is_active is not None:
        repo.is_active = data.is_active
    
    db.commit()
    db.refresh(repo)
    
    return repo

@router.delete("/repos/{repo_id}")
async def delete_repository(
    repo_id: str,
    db: Session = Depends(get_db)
):
    """Delete repository"""
    repo = db.query(Repository).filter(Repository.id == repo_id).first()
    
    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")
    
    db.delete(repo)
    db.commit()
    
    return {"status": "deleted", "repository_id": repo_id}
