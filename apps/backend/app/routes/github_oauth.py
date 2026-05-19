"""GitHub OAuth endpoints"""

from fastapi import APIRouter, Query, HTTPException
import uuid
import secrets

router = APIRouter()

@router.get("/github/login")
async def github_login():
    """Initiate GitHub OAuth flow"""
    from app.config import settings
    from app.services.github import GitHubOAuthHandler
    
    handler = GitHubOAuthHandler(
        settings.GITHUB_CLIENT_ID,
        settings.GITHUB_CLIENT_SECRET,
        settings.GITHUB_CALLBACK_URL
    )
    
    state = secrets.token_urlsafe(32)
    
    # Store state in session/cache (would be Redis in production)
    # cache.set(f"oauth_state:{state}", True, 600)
    
    auth_url = handler.get_authorization_url(state)
    
    return {"authorization_url": auth_url, "state": state}

@router.get("/github/callback")
async def github_callback(
    code: str = Query(...),
    state: str = Query(...)
):
    """GitHub OAuth callback"""
    from app.config import settings
    from app.services.github import GitHubOAuthHandler
    
    handler = GitHubOAuthHandler(
        settings.GITHUB_CLIENT_ID,
        settings.GITHUB_CLIENT_SECRET,
        settings.GITHUB_CALLBACK_URL
    )
    
    # Exchange code for token
    token_data = await handler.exchange_code_for_token(code)
    
    if not token_data:
        raise HTTPException(status_code=400, detail="Failed to get access token")
    
    # Get user info
    user_info = await handler.get_user_info(token_data["access_token"])
    
    if not user_info:
        raise HTTPException(status_code=400, detail="Failed to get user info")
    
    # Would store user and token in database here
    
    return {
        "access_token": token_data["access_token"],
        "user": {
            "id": user_info.get("id"),
            "username": user_info.get("login"),
            "email": user_info.get("email"),
            "name": user_info.get("name")
        }
    }
