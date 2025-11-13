# video_service/celery.py
import os
from celery import Celery

# This is a crucial line. It sets the default Django settings
# module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'video_service.settings')

# Create the Celery app instance
app = Celery('video_service')

# This tells Celery to load its configuration from our 'settings.py'
# The 'namespace='CELERY'' part means all Celery settings
# in settings.py must be prefixed with 'CELERY_' (which we just did)
app.config_from_object('django.conf:settings', namespace='CELERY')

# This is the magic. It tells Celery to automatically
# look for files named 'tasks.py' in all of our 'INSTALLED_APPS' (like 'api').
app.autodiscover_tasks()