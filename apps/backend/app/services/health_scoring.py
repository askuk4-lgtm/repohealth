"""Health scoring engine - Core intelligence"""

from typing import Dict, List, Tuple
from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)

@dataclass
class HealthMetrics:
    """Repository health metrics"""
    test_coverage: float  # 0-100
    maintainability: float  # 0-100
    architecture: float  # 0-100
    security: float  # 0-100
    bus_factor_score: float  # 0-100
    complexity: float  # 0-100
    technical_debt: float  # 0-100
    code_duplication: float  # 0-100

class HealthScoringEngine:
    """Calculate weighted repository health score"""
    
    # Default weights (sum = 100)
    DEFAULT_WEIGHTS = {
        "test_coverage": 30.0,
        "maintainability": 25.0,
        "architecture": 20.0,
        "security": 15.0,
        "bus_factor": 10.0,
    }
    
    def __init__(self, weights: Dict[str, float] = None):
        """Initialize with custom or default weights"""
        self.weights = weights or self.DEFAULT_WEIGHTS
        self._validate_weights()
    
    def _validate_weights(self):
        """Validate weights sum to 100"""
        total = sum(self.weights.values())
        assert abs(total - 100.0) < 0.01, f"Weights must sum to 100, got {total}"
    
    def calculate_health_score(self, metrics: HealthMetrics) -> float:
        """
        Calculate overall health score from weighted metrics
        
        Returns: Score from 0-100
        """
        weighted_score = (
            metrics.test_coverage * (self.weights["test_coverage"] / 100) +
            metrics.maintainability * (self.weights["maintainability"] / 100) +
            metrics.architecture * (self.weights["architecture"] / 100) +
            metrics.security * (self.weights["security"] / 100) +
            self._normalize_bus_factor(metrics.bus_factor_score) * (self.weights["bus_factor"] / 100)
        )
        
        # Clamp to 0-100
        return min(max(weighted_score, 0), 100)
    
    def _normalize_bus_factor(self, bus_factor_score: float) -> float:
        """Normalize bus factor to 0-100 scale"""
        return max(0, min(bus_factor_score, 100))
    
    def get_health_status(self, score: float) -> str:
        """Convert score to status"""
        if score >= 85:
            return "excellent"
        elif score >= 70:
            return "healthy"
        elif score >= 55:
            return "moderate"
        elif score >= 40:
            return "poor"
        else:
            return "critical"
    
    def calculate_metric_impact(self, 
                               old_metrics: HealthMetrics, 
                               new_metrics: HealthMetrics) -> Tuple[float, str]:
        """
        Calculate health change and direction
        
        Returns: (delta_score, direction)
        """
        old_score = self.calculate_health_score(old_metrics)
        new_score = self.calculate_health_score(new_metrics)
        delta = new_score - old_score
        
        if delta > 0.5:
            direction = "positive"
        elif delta < -0.5:
            direction = "negative"
        else:
            direction = "neutral"
        
        return delta, direction

class MetricsExtractor:
    """Extract metrics from code analysis"""
    
    @staticmethod
    def calculate_test_coverage(
        total_lines: int,
        covered_lines: int
    ) -> float:
        """Calculate test coverage percentage"""
        if total_lines == 0:
            return 0.0
        return (covered_lines / total_lines) * 100
    
    @staticmethod
    def calculate_maintainability_index(
        lines_of_code: int,
        cyclomatic_complexity: float,
        halstead_volume: float
    ) -> float:
        """
        Calculate Maintainability Index (Radon)
        
        MI = 171 - 5.2 * ln(Halstead Volume) - 0.23 * Cyclomatic Complexity - 16.2 * ln(LOC)
        Normalized to 0-100 scale
        """
        try:
            import math
            mi = 171 - (5.2 * math.log(max(halstead_volume, 1))) - \
                 (0.23 * cyclomatic_complexity) - \
                 (16.2 * math.log(max(lines_of_code, 1)))
            # Normalize to 0-100
            return max(0, min((mi / 171) * 100, 100))
        except:
            return 50.0
    
    @staticmethod
    def calculate_complexity_score(
        avg_cyclomatic_complexity: float,
        max_cyclomatic_complexity: float
    ) -> float:
        """
        Calculate complexity score (0-100, lower is better)
        
        Returns score where 100 = very simple, 0 = very complex
        """
        # Normalize: 1 = 100, 10 = 50, 20+ = 0
        avg_score = max(0, 100 - (avg_cyclomatic_complexity * 10))
        max_score = max(0, 100 - (max_cyclomatic_complexity * 5))
        return (avg_score + max_score) / 2
    
    @staticmethod
    def calculate_security_score(
        critical_vulnerabilities: int = 0,
        high_vulnerabilities: int = 0,
        medium_vulnerabilities: int = 0,
        low_vulnerabilities: int = 0,
        outdated_dependencies: int = 0
    ) -> float:
        """
        Calculate security score (0-100, higher is better)
        
        Deductions:
        - Critical: -25 each
        - High: -10 each
        - Medium: -3 each
        - Low: -1 each
        - Outdated deps: -1 per 10
        """
        score = 100.0
        score -= critical_vulnerabilities * 25
        score -= high_vulnerabilities * 10
        score -= medium_vulnerabilities * 3
        score -= low_vulnerabilities * 1
        score -= (outdated_dependencies / 10)
        
        return max(0, min(score, 100))
    
    @staticmethod
    def calculate_bus_factor_score(
        total_commits: int,
        top_contributor_commits: int,
        top_3_contributor_commits: int
    ) -> float:
        """
        Calculate bus factor score (0-100, higher is better)
        
        Bus factor = how many people would need to be hit by a bus
        to kill the project
        
        Scoring:
        - Top contributor < 20%: 100
        - 20-30%: 75
        - 30-40%: 50
        - 40-50%: 25
        - 50%+: 0
        """
        if total_commits == 0:
            return 50.0
        
        top_pct = (top_contributor_commits / total_commits) * 100
        
        if top_pct < 20:
            return 100.0
        elif top_pct < 30:
            return 75.0
        elif top_pct < 40:
            return 50.0
        elif top_pct < 50:
            return 25.0
        else:
            return max(0, 100 - (top_pct - 50))
    
    @staticmethod
    def calculate_technical_debt(
        long_functions: int = 0,  # Functions >50 lines
        high_complexity_files: int = 0,  # CC > 10
        duplicated_lines: int = 0,
        outdated_dependencies: int = 0,
        security_issues: int = 0,
        total_lines: int = 1
    ) -> float:
        """
        Calculate technical debt ratio (0-100, lower is better)
        
        Scoring inversely: technical debt is a problem
        """
        debt_score = 0.0
        debt_score += min(50, (long_functions / 10))
        debt_score += min(20, (high_complexity_files * 2))
        debt_score += min(15, (duplicated_lines / (total_lines / 100)))
        debt_score += min(10, (outdated_dependencies * 2))
        debt_score += min(5, security_issues * 0.5)
        
        # Convert to 0-100 where 100 = no debt
        tech_debt_ratio = min(debt_score, 100)
        return 100 - min(tech_debt_ratio, 100)

class CommitAnalyzer:
    """Analyze commit impact on health"""
    
    @staticmethod
    def extract_changes(diff: str) -> Dict:
        """Extract change statistics from diff"""
        additions = diff.count("\n+") - diff.count("\n+++")
        deletions = diff.count("\n-") - diff.count("\n---")
        
        return {
            "additions": additions,
            "deletions": deletions,
            "net_change": additions - deletions,
            "is_large": (additions + deletions) > 500
        }
    
    @staticmethod
    def is_risky_commit(
        message: str,
        additions: int,
        deletions: int,
        files_changed: int,
        has_tests: bool = False
    ) -> Tuple[bool, List[str]]:
        """Determine if commit is risky"""
        risks = []
        
        # Large commit without tests
        if (additions + deletions > 500) and not has_tests:
            risks.append("Large commit without tests")
        
        # Deletes more than it adds (potential break)
        if deletions > additions * 2:
            risks.append("Deletes significantly more than adds")
        
        # Many files changed
        if files_changed > 20:
            risks.append("Too many files changed")
        
        # Dangerous keywords
        dangerous_keywords = ["revert", "rollback", "hotfix", "quick fix"]
        if any(kw in message.lower() for kw in dangerous_keywords):
            risks.append("Contains risky keywords (hotfix/revert)")
        
        return len(risks) > 0, risks
