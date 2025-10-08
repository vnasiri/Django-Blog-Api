import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myblog.settings.dev')

celery = Celery('myblog')

celery.config_from_object('django.conf:settings', namespace='CELERY')

celery.autodiscover_tasks()