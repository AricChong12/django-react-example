"""
WSGI config for backend project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""
# import libs
import os

from django.core.wsgi import get_wsgi_application
# Sets the default Django settings module for the project
# This tells Django where your settings file is located
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend.settings')
# Creates the WSGI application object
# This object is used by WSGI servers (like Gunicorn) to serve your Django app
application = get_wsgi_application()
