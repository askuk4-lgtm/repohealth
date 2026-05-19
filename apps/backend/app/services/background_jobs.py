"""Celery setup"""

from celery import Celery
from app.config import settings

celery_app = Celery("reposcope")

celery_app.conf.update(
    broker_url=settings.CELERY_BROKER_URL,
    result_backend=settings.CELERY_RESULT_BACKEND,
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
)

def init_celery():
    """Initialize Celery"""
    celery_app.autodiscover_tasks(["app.tasks"])
