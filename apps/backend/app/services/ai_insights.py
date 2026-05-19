"""AI-powered insights generation"""

import logging
from typing import List, Dict, Any
from datetime import datetime

logger = logging.getLogger(__name__)

class AIInsightsEngine:
    """Generate AI-powered insights using GPT"""
    
    def __init__(self, openai_api_key: str = None, model: str = "gpt-4-turbo-preview"):
        try:
            import openai
            openai.api_key = openai_api_key
            self.client = openai.OpenAI(api_key=openai_api_key)
        except:
            self.client = None
        
        self.model = model
    
    async def generate_repo_insights(self, repo_data: Dict[str, Any]) -> Dict[str, List[str]]:
        """Generate insights for repository"""
        
        if not self.client:
            return await self._generate_mock_insights(repo_data)
        
        try:
            # Prepare context
            context = self._prepare_context(repo_data)
            
            # Generate insights
            prompt = f"""Analyze this repository and provide 5-7 key insights about health, quality, and risks.
            
{context}

Format your response as a structured list with:
- 1-2 CRITICAL issues (if any)
- 1-2 WARNINGS
- 1-2 OPPORTUNITIES
- 1 POSITIVE trend (if applicable)

Be specific and actionable."""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are an expert code reviewer and architecture analyst."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            
            return self._parse_insights(response.choices[0].message.content)
            
        except Exception as e:
            logger.error(f"AI insights generation failed: {e}")
            return await self._generate_mock_insights(repo_data)
    
    async def explain_health_change(self, 
                                   repo_name: str,
                                   old_score: float,
                                   new_score: float,
                                   commits: List[Dict]) -> str:
        """Explain why health score changed"""
        
        if not self.client:
            return "Health score analysis requires OpenAI API key"
        
        try:
            # Summarize recent commits
            recent = [f"- {c['message'][:60]}" for c in commits[-5:]]
            recent_text = "\n".join(recent)
            
            prompt = f"""The health score for '{repo_name}' changed from {old_score:.1f} to {new_score:.1f}.

Recent commits:
{recent_text}

Explain in 2-3 sentences why the health likely changed."""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.5,
                max_tokens=200
            )
            
            return response.choices[0].message.content
            
        except Exception as e:
            logger.error(f"Explanation generation failed: {e}")
            return f"Health score changed by {new_score - old_score:.1f} points"
    
    async def suggest_fixes(self, insight_title: str, description: str) -> List[str]:
        """Suggest fixes for an issue"""
        
        if not self.client:
            return ["Review the issue manually", "Check documentation", "Consult team"]
        
        try:
            prompt = f"""For this repository issue:
            
Title: {insight_title}
Description: {description}

Suggest 3-4 concrete, actionable fixes or improvements. Be specific and technical."""
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=300
            )
            
            # Parse fixes
            lines = response.choices[0].message.content.split("\n")
            fixes = [l.strip() for l in lines if l.strip() and any(c.isalpha() for c in l)]
            
            return fixes[:4]
            
        except Exception as e:
            logger.error(f"Fix suggestion failed: {e}")
            return []
    
    def _prepare_context(self, repo_data: Dict[str, Any]) -> str:
        """Prepare context for AI analysis"""
        return f"""Repository: {repo_data.get('name', 'unknown')}
Current Health Score: {repo_data.get('health_score', 0):.1f}/100
Status: {repo_data.get('health_status', 'unknown')}

Metrics:
- Test Coverage: {repo_data.get('test_coverage', 0):.1f}%
- Maintainability: {repo_data.get('maintainability_index', 0):.1f}/100
- Complexity: {repo_data.get('complexity_score', 0):.1f}/100
- Security: {repo_data.get('security_score', 0):.1f}/100
- Bus Factor: {repo_data.get('bus_factor', 0)}/10

Stats:
- Commits: {repo_data.get('total_commits', 0)}
- Contributors: {repo_data.get('contributors_count', 0)}
- Tech Debt: {repo_data.get('tech_debt_ratio', 0):.1f}%
"""
    
    def _parse_insights(self, text: str) -> Dict[str, List[str]]:
        """Parse AI response into structured insights"""
        insights = {
            "critical": [],
            "warning": [],
            "opportunity": [],
            "positive": []
        }
        
        current_type = None
        for line in text.split("\n"):
            line = line.strip()
            if not line:
                continue
            
            if "CRITICAL" in line.upper():
                current_type = "critical"
            elif "WARNING" in line.upper():
                current_type = "warning"
            elif "OPPORTUNITY" in line.upper():
                current_type = "opportunity"
            elif "POSITIVE" in line.upper():
                current_type = "positive"
            elif current_type and line.startswith(("-", "*", "•")):
                insights[current_type].append(line.lstrip("-* •").strip())
        
        return insights
    
    async def _generate_mock_insights(self, repo_data: Dict[str, Any]) -> Dict[str, List[str]]:
        """Generate mock insights when AI is unavailable"""
        health = repo_data.get("health_score", 0)
        
        insights = {
            "critical": [],
            "warning": [],
            "opportunity": [],
            "positive": []
        }
        
        # Critical issues
        if repo_data.get("test_coverage", 100) < 30:
            insights["critical"].append("Test coverage critically low (<30%)")
        if repo_data.get("bus_factor", 10) <= 1:
            insights["critical"].append("Bus factor risk: knowledge concentrated in 1 person")
        
        # Warnings
        if repo_data.get("complexity_score", 100) < 40:
            insights["warning"].append("Code complexity elevated")
        if repo_data.get("security_score", 100) < 60:
            insights["warning"].append("Security score needs attention")
        
        # Opportunities
        if repo_data.get("maintainability_index", 0) > 80:
            insights["opportunity"].append("Consider refactoring for improved clarity")
        
        # Positive
        if health >= 75:
            insights["positive"].append("Repository health trending positively")
        
        return insights
