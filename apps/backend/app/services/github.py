"""GitHub integration and repository analysis"""

import os
import aiohttp
from typing import Optional, Dict, Any, List
from datetime import datetime, timedelta
import logging
from gitpython import Repo as GitRepo
import tempfile
import shutil

logger = logging.getLogger(__name__)

class GitHubAPI:
    """GitHub API client"""
    
    BASE_URL = "https://api.github.com"
    
    def __init__(self, access_token: str = None):
        self.access_token = access_token
        self.headers = {
            "Accept": "application/vnd.github.v3+json",
        }
        if access_token:
            self.headers["Authorization"] = f"token {access_token}"
    
    async def get_repository(self, owner: str, repo: str) -> Dict[str, Any]:
        """Get repository information"""
        async with aiohttp.ClientSession() as session:
            url = f"{self.BASE_URL}/repos/{owner}/{repo}"
            async with session.get(url, headers=self.headers) as resp:
                if resp.status == 200:
                    return await resp.json()
                logger.error(f"Failed to get repo: {resp.status}")
                return None
    
    async def get_commits(self, owner: str, repo: str, since: datetime = None, per_page: int = 100) -> List[Dict]:
        """Get repository commits"""
        async with aiohttp.ClientSession() as session:
            url = f"{self.BASE_URL}/repos/{owner}/{repo}/commits"
            params = {"per_page": per_page}
            if since:
                params["since"] = since.isoformat()
            
            commits = []
            async with session.get(url, headers=self.headers, params=params) as resp:
                if resp.status == 200:
                    commits = await resp.json()
                    
            return commits
    
    async def get_pull_requests(self, owner: str, repo: str, state: str = "open") -> List[Dict]:
        """Get pull requests"""
        async with aiohttp.ClientSession() as session:
            url = f"{self.BASE_URL}/repos/{owner}/{repo}/pulls"
            params = {"state": state, "per_page": 100}
            
            async with session.get(url, headers=self.headers, params=params) as resp:
                if resp.status == 200:
                    return await resp.json()
                return []
    
    async def get_contributors(self, owner: str, repo: str) -> List[Dict]:
        """Get repository contributors"""
        async with aiohttp.ClientSession() as session:
            url = f"{self.BASE_URL}/repos/{owner}/{repo}/contributors"
            params = {"per_page": 100}
            
            contributors = []
            async with session.get(url, headers=self.headers, params=params) as resp:
                if resp.status == 200:
                    contributors = await resp.json()
            
            return contributors
    
    async def get_code_scanning_alerts(self, owner: str, repo: str) -> List[Dict]:
        """Get code scanning alerts (requires appropriate permissions)"""
        async with aiohttp.ClientSession() as session:
            url = f"{self.BASE_URL}/repos/{owner}/{repo}/code-scanning/alerts"
            params = {"state": "open"}
            
            async with session.get(url, headers=self.headers, params=params) as resp:
                if resp.status == 200:
                    return await resp.json()
                return []

class RepositoryAnalyzer:
    """Analyze repository code metrics"""
    
    def __init__(self, github_api: GitHubAPI):
        self.github_api = github_api
    
    async def clone_and_analyze(self, 
                              repo_url: str, 
                              branch: str = "main") -> Dict[str, Any]:
        """Clone repository and perform analysis"""
        temp_dir = None
        try:
            temp_dir = tempfile.mkdtemp()
            
            # Clone repository
            logger.info(f"Cloning {repo_url}...")
            git_repo = GitRepo.clone_from(repo_url, temp_dir)
            git_repo.heads[branch].checkout()
            
            # Run analysis
            metrics = await self._analyze_directory(temp_dir)
            
            return metrics
            
        except Exception as e:
            logger.error(f"Analysis failed: {e}")
            raise
        finally:
            if temp_dir and os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
    
    async def _analyze_directory(self, directory: str) -> Dict[str, Any]:
        """Analyze a directory for code metrics"""
        try:
            import radon
            from radon.complexity import cc_visit
            from radon.metrics import mi_visit
            from pathlib import Path
            
            py_files = list(Path(directory).rglob("*.py"))
            
            complexities = []
            mi_scores = []
            loc_total = 0
            
            for py_file in py_files:
                # Skip common directories
                if any(skip in str(py_file) for skip in [".venv", "venv", "__pycache__", ".git", "node_modules"]):
                    continue
                
                try:
                    with open(py_file) as f:
                        code = f.read()
                        loc_total += len(code.split("\n"))
                        
                        # Complexity
                        cc = cc_visit(code)
                        complexities.extend([c.complexity for c in cc])
                        
                        # Maintainability Index
                        mi = mi_visit(code, multi=True)
                        if mi:
                            mi_scores.append(mi[0])
                except:
                    pass
            
            return {
                "total_loc": loc_total,
                "avg_complexity": sum(complexities) / len(complexities) if complexities else 0,
                "max_complexity": max(complexities) if complexities else 0,
                "avg_maintainability": sum(mi_scores) / len(mi_scores) if mi_scores else 50,
                "analyzed_files": len(py_files)
            }
            
        except ImportError:
            logger.warning("Radon not installed, skipping deep analysis")
            return {}
    
    async def analyze_commit_diff(self, 
                                 repo_path: str,
                                 commit_sha: str) -> Dict[str, Any]:
        """Analyze a specific commit diff"""
        try:
            repo = GitRepo(repo_path)
            commit = repo.commit(commit_sha)
            
            # Get diff
            diff_index = commit.parents[0].diff(commit) if commit.parents else commit.diff(None)
            
            stats = {
                "additions": 0,
                "deletions": 0,
                "files_changed": 0,
                "files": []
            }
            
            for diff in diff_index:
                stats["files_changed"] += 1
                if diff.new_file:
                    stats["additions"] += len(diff.b_blob.data_stream.read().decode().split("\n"))
                else:
                    # Simplified: count +/- lines
                    stats["additions"] += diff.diff.count(b"\n+")
                    stats["deletions"] += diff.diff.count(b"\n-")
            
            return stats
            
        except Exception as e:
            logger.error(f"Commit analysis failed: {e}")
            return {}

class GitHubOAuthHandler:
    """Handle GitHub OAuth flow"""
    
    def __init__(self, client_id: str, client_secret: str, callback_url: str):
        self.client_id = client_id
        self.client_secret = client_secret
        self.callback_url = callback_url
    
    def get_authorization_url(self, state: str) -> str:
        """Generate GitHub authorization URL"""
        scopes = "repo,user,read:user"
        return (
            f"https://github.com/login/oauth/authorize?"
            f"client_id={self.client_id}&"
            f"redirect_uri={self.callback_url}&"
            f"scope={scopes}&"
            f"state={state}"
        )
    
    async def exchange_code_for_token(self, code: str) -> Optional[Dict[str, str]]:
        """Exchange authorization code for access token"""
        async with aiohttp.ClientSession() as session:
            url = "https://github.com/login/oauth/access_token"
            data = {
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "code": code,
            }
            headers = {"Accept": "application/json"}
            
            async with session.post(url, data=data, headers=headers) as resp:
                if resp.status == 200:
                    result = await resp.json()
                    if "access_token" in result:
                        return result
        
        return None
    
    async def get_user_info(self, access_token: str) -> Optional[Dict[str, Any]]:
        """Get authenticated user info"""
        api = GitHubAPI(access_token)
        
        async with aiohttp.ClientSession() as session:
            url = "https://api.github.com/user"
            headers = {"Authorization": f"token {access_token}", "Accept": "application/json"}
            
            async with session.get(url, headers=headers) as resp:
                if resp.status == 200:
                    return await resp.json()
        
        return None
