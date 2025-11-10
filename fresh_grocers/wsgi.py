"""
WSGI config for fresh_grocers project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fresh_grocers.settings')

application = get_wsgi_application()
