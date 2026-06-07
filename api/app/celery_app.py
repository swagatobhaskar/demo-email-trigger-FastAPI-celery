import os
from celery import Celery

celery_app = Celery(
    "worker",
    broker=os.getenv('CELERY_BROKER_URL'),
    backend=os.getenv('CELERY_RESULT_BACKEND'),
)

celery_app.conf.task_routes = {
    "app.tasks.*": {"queue": "default"}
}

# This tells Celery to look for 'tasks.py' inside the 'app' module
celery_app.autodiscover_tasks(["app.tasks"], force=True)

celery_app.conf.update(
    task_track_started=True,
    result_expires=3600,
)
