"""
RepoScope Backend - FastAPI Application
AI-powered repository health monitoring engine
"""

import os
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager

from app.config import settings
from app.database import init_db, get_db
from app.routes import (
    health, 
    repos, 
    commits, 
    insights, 
    prs, 
    team, 
    github_oauth,
    webhooks
)
from app.services.background_jobs import init_celery
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    logger.info("🚀 Starting RepoScope backend...")
    await init_db()
    init_celery()
    logger.info("✅ Database and Celery initialized")
    yield
    logger.info("🛑 Shutting down RepoScope backend...")

app = FastAPI(
    title="RepoScope API",
    description="AI Repository Health Monitoring Platform",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error"}
    )

# Health check endpoint
@app.get("/health")
async def health_check():
    """Service health check"""
    return {
        "status": "healthy",
        "service": "reposcope-api",
        "version": "1.0.0"
    }

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["Health"])
app.include_router(repos.router, prefix="/api/v1", tags=["Repositories"])
app.include_router(commits.router, prefix="/api/v1", tags=["Commits"])
app.include_router(insights.router, prefix="/api/v1", tags=["Insights"])
app.include_router(prs.router, prefix="/api/v1", tags=["Pull Requests"])
app.include_router(team.router, prefix="/api/v1", tags=["Team Analytics"])
app.include_router(github_oauth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(webhooks.router, prefix="/api/v1/webhooks", tags=["Webhooks"])

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "RepoScope API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
