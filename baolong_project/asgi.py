"""ASGI config for baolong_project."""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "baolong_project.settings")
application = get_asgi_application()

