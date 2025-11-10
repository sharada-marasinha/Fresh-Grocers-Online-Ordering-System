"""
ASGI config for fresh_grocers project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fresh_grocers.settings')

application = get_asgi_application()
