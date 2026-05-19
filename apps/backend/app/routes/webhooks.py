"""Webhook handlers for GitHub events"""

from fastapi import APIRouter, Request, HTTPException
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/github/push")
async def handle_push_event(request: Request):
    """Handle GitHub push webhook"""
    payload = await request.json()
    
    logger.info(f"Received push event for {payload.get('repository', {}).get('name')}")
    
    # Queue analysis
    repo_url = payload.get("repository", {}).get("full_name")
    if repo_url:
        from app.tasks.analysis import analyze_push
        analyze_push.delay(repo_url)
    
    return {"status": "received"}

@router.post("/github/pull_request")
async def handle_pr_event(request: Request):
    """Handle GitHub pull request webhook"""
    payload = await request.json()
    
    action = payload.get("action")
    logger.info(f"Received PR event: {action}")
    
    if action in ["opened", "synchronize"]:
        from app.tasks.analysis import analyze_pr
        pr_number = payload.get("pull_request", {}).get("number")
        repo_url = payload.get("repository", {}).get("full_name")
        
        if pr_number and repo_url:
            analyze_pr.delay(repo_url, pr_number)
    
    return {"status": "received"}
