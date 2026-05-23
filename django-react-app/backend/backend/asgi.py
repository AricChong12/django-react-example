"""
ASGI config for backend project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

# import libs
import os

from django.core.asgi import get_asgi_application

# Sets the default Django settings module.
# If DJANGO_SETTINGS_MODULE is not already set in the environment,
# it will use 'backend.settings' (your project settings file)

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')

# Creates and exposes the ASGI application callable
# This is what the ASGI server (like Uvicorn or Daphne) uses to run your Django app
application = get_asgi_application()
