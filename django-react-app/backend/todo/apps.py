from django.apps import AppConfig
# Imports Django's AppConfig class, used to configure your app

# Defines configuration for the "todo" app
class TodoConfig(AppConfig):
    name = 'todo'
     # Tells Django the name of the application folder
    # This must match your app directory name ("todo")
