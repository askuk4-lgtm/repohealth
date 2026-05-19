"""Pydantic schemas for API requests/responses"""

from pydantic import BaseModel, EmailStr, HttpUrl
from datetime import datetime
from typing import Optional, List, Dict, Any

# User schemas
class UserCreate(BaseModel):
    email: EmailStr
    name: str

class UserResponse(BaseModel):
    id: str
    email: str
    name: Optional[str]
    avatar_url: Optional[str]
    plan: str
    created_at: datetime
    
    class Config:
        from_attributes = True

# Repository schemas
class RepositoryCreate(BaseModel):
    github_url: str
    name: str
    description: Optional[str] = None

class RepositoryUpdate(BaseModel):
    description: Optional[str] = None
    is_active: Optional[bool] = None

class HealthMetrics(BaseModel):
    test_coverage: float
    maintainability_index: float
    complexity_score: float
    security_score: float
    bus_factor: int
    tech_debt_ratio: float

class RepositoryResponse(BaseModel):
    id: str
    name: str
    owner: str
    description: Optional[str]
    language: Optional[str]
    current_health_score: float
    health_status: str
    
    # Metrics
    test_coverage: float
    maintainability_index: float
    complexity_score: float
    security_score: float
    bus_factor: int
    
    # Stats
    total_commits: int
    contributors_count: int
    stars_count: int
    
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# Commit schemas
class CommitResponse(BaseModel):
    sha: str
    message: str
    author_name: str
    author_email: str
    commit_date: datetime
    
    health_delta: float
    health_direction: str
    files_changed: int
    additions: int
    deletions: int
    complexity_delta: float
    coverage_delta: float
    
    ai_summary: Optional[str]
    
    class Config:
        from_attributes = True

class CommitListResponse(BaseModel):
    items: List[CommitResponse]
    total: int
    page: int
    per_page: int

# Health schemas
class HealthScoreResponse(BaseModel):
    repository_id: str
    score: float
    status: str
    updated_at: datetime
    
    # Components
    test_coverage: float
    maintainability: float
    architecture: float
    security: float
    bus_factor_score: float
    
    # Trend
    week_delta: float
    month_delta: float

class HealthTimelineEntry(BaseModel):
    timestamp: datetime
    score: float

class HealthTimelineResponse(BaseModel):
    repository_id: str
    period: str  # 30d, 90d, all
    entries: List[HealthTimelineEntry]
    current_score: float
    average_score: float
    trend: str  # up, down, stable

# Insight schemas
class InsightResponse(BaseModel):
    id: str
    insight_type: str
    title: str
    description: str
    recommendation: Optional[str]
    priority: int
    created_at: datetime
    
    class Config:
        from_attributes = True

class InsightsListResponse(BaseModel):
    critical: List[InsightResponse]
    warning: List[InsightResponse]
    opportunity: List[InsightResponse]
    positive: List[InsightResponse]

# PR Prediction schemas
class PRPredictionRequest(BaseModel):
    branch: str
    base_branch: str
    title: Optional[str] = None
    description: Optional[str] = None

class PRRiskFactor(BaseModel):
    factor: str
    severity: str  # low, medium, high
    description: str

class PRPredictionResponse(BaseModel):
    repository_id: str
    branch: str
    predicted_health_delta: float
    risk_level: str
    risk_factors: List[PRRiskFactor]
    merge_safe: bool
    recommendation: str

# Team analytics schemas
class ContributorResponse(BaseModel):
    name: str
    email: str
    commits: int
    percentage: float
    avatar_url: Optional[str]

class BusFactorEntry(BaseModel):
    repository_id: str
    bus_factor: int
    risk_level: str
    top_contributors: List[str]

class TeamAnalyticsResponse(BaseModel):
    repository_id: str
    total_contributors: int
    top_contributors: List[ContributorResponse]
    bus_factor_analysis: BusFactorEntry
    avg_commits_per_contributor: float

# Workspace schemas
class WorkspaceCreate(BaseModel):
    name: str
    slug: str
    description: Optional[str] = None

class WorkspaceResponse(BaseModel):
    id: str
    name: str
    slug: str
    description: Optional[str]
    created_at: datetime
    
    class Config:
        from_attributes = True

# Error schemas
class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None
    timestamp: datetime = datetime.utcnow()
