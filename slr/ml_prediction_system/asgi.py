"""
ASGI config for ml_prediction_system project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ml_prediction_system.settings')

application = get_asgi_application()
