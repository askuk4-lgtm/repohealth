"""Database setup and models"""

from sqlalchemy import create_engine, Column, String, Integer, Float, DateTime, Boolean, JSON, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import logging

from app.config import settings

logger = logging.getLogger(__name__)

# Database engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=settings.DEBUG,
    pool_pre_ping=True,
    max_overflow=20,
    pool_size=10
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Models
class User(Base):
    """User model"""
    __tablename__ = "users"
    
    id = Column(String, primary_key=True)
    email = Column(String, unique=True, nullable=False, index=True)
    github_id = Column(String, unique=True, nullable=True)
    github_username = Column(String, unique=True, nullable=True)
    github_token = Column(String, nullable=True)  # Encrypted in production
    name = Column(String, nullable=True)
    avatar_url = Column(String, nullable=True)
    plan = Column(String, default="free")  # free, pro, enterprise
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    workspaces = relationship("Workspace", back_populates="owner")

class Workspace(Base):
    """Workspace/Organization model"""
    __tablename__ = "workspaces"
    
    id = Column(String, primary_key=True)
    name = Column(String, nullable=False)
    owner_id = Column(String, ForeignKey("users.id"), nullable=False)
    slug = Column(String, unique=True, nullable=False, index=True)
    description = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    owner = relationship("User", back_populates="workspaces")
    repositories = relationship("Repository", back_populates="workspace", cascade="all, delete-orphan")

class Repository(Base):
    """Repository model"""
    __tablename__ = "repositories"
    
    id = Column(String, primary_key=True)
    workspace_id = Column(String, ForeignKey("workspaces.id"), nullable=False, index=True)
    github_url = Column(String, nullable=False)
    name = Column(String, nullable=False)
    owner = Column(String, nullable=False)  # GitHub owner
    description = Column(String, nullable=True)
    language = Column(String, nullable=True)
    default_branch = Column(String, default="main")
    
    # Health metrics
    current_health_score = Column(Float, default=0.0)
    health_status = Column(String, default="analyzing")  # analyzing, healthy, warning, critical
    health_updated_at = Column(DateTime, nullable=True)
    
    # Additional metrics
    test_coverage = Column(Float, default=0.0)
    maintainability_index = Column(Float, default=0.0)
    complexity_score = Column(Float, default=0.0)
    security_score = Column(Float, default=0.0)
    bus_factor = Column(Integer, default=1)
    tech_debt_ratio = Column(Float, default=0.0)
    
    # Stats
    total_commits = Column(Integer, default=0)
    contributors_count = Column(Integer, default=0)
    stars_count = Column(Integer, default=0)
    forks_count = Column(Integer, default=0)
    open_issues = Column(Integer, default=0)
    
    # Metadata
    is_active = Column(Boolean, default=True)
    webhook_id = Column(String, nullable=True)
    last_analysis = Column(DateTime, nullable=True)
    last_sync = Column(DateTime, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    workspace = relationship("Workspace", back_populates="repositories")
    commits = relationship("Commit", back_populates="repository", cascade="all, delete-orphan")
    health_timeline = relationship("HealthTimeline", back_populates="repository", cascade="all, delete-orphan")

class Commit(Base):
    """Commit model"""
    __tablename__ = "commits"
    
    id = Column(String, primary_key=True)
    repository_id = Column(String, ForeignKey("repositories.id"), nullable=False, index=True)
    sha = Column(String, nullable=False, unique=True, index=True)
    message = Column(Text, nullable=False)
    author_name = Column(String, nullable=False)
    author_email = Column(String, nullable=False)
    commit_date = Column(DateTime, nullable=False, index=True)
    
    # Health impact
    health_delta = Column(Float, default=0.0)
    health_direction = Column(String, default="neutral")  # positive, negative, neutral
    
    # Changes
    files_changed = Column(Integer, default=0)
    additions = Column(Integer, default=0)
    deletions = Column(Integer, default=0)
    complexity_delta = Column(Float, default=0.0)
    coverage_delta = Column(Float, default=0.0)
    
    # Analysis
    analysis_complete = Column(Boolean, default=False)
    analysis_data = Column(JSON, nullable=True)
    ai_summary = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    
    repository = relationship("Repository", back_populates="commits")

class HealthTimeline(Base):
    """Health score timeline"""
    __tablename__ = "health_timeline"
    
    id = Column(String, primary_key=True)
    repository_id = Column(String, ForeignKey("repositories.id"), nullable=False, index=True)
    score = Column(Float, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)
    
    repository = relationship("Repository", back_populates="health_timeline")

class Insight(Base):
    """AI-generated insights"""
    __tablename__ = "insights"
    
    id = Column(String, primary_key=True)
    repository_id = Column(String, ForeignKey("repositories.id"), nullable=False, index=True)
    insight_type = Column(String, nullable=False)  # critical, warning, opportunity, positive
    title = Column(String, nullable=False)
    description = Column(Text, nullable=False)
    recommendation = Column(Text, nullable=True)
    priority = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PullRequest(Base):
    """Pull request model"""
    __tablename__ = "pull_requests"
    
    id = Column(String, primary_key=True)
    repository_id = Column(String, ForeignKey("repositories.id"), nullable=False)
    github_number = Column(Integer, nullable=False)
    title = Column(String, nullable=False)
    description = Column(Text, nullable=True)
    branch = Column(String, nullable=False)
    
    # Predictions
    predicted_health_delta = Column(Float, default=0.0)
    risk_level = Column(String, default="low")  # low, medium, high
    risk_factors = Column(JSON, nullable=True)
    merge_safe = Column(Boolean, default=True)
    
    # Metadata
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

async def init_db():
    """Initialize database"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    logger.info("✅ Database initialized")

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
