"""Utility functions"""

import uuid
from datetime import datetime

def generate_id() -> str:
    """Generate unique ID"""
    return str(uuid.uuid4())

def get_timestamp() -> datetime:
    """Get current timestamp"""
    return datetime.utcnow()

def paginate(total: int, skip: int, limit: int) -> dict:
    """Calculate pagination info"""
    return {
        "total": total,
        "skip": skip,
        "limit": limit,
        "pages": (total + limit - 1) // limit,
        "current_page": (skip // limit) + 1 if limit > 0 else 1
    }

def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp value between min and max"""
    return max(min_val, min(value, max_val))

def percentage_change(old: float, new: float) -> float:
    """Calculate percentage change"""
    if old == 0:
        return 0
    return ((new - old) / old) * 100
