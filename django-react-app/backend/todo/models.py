# import libs
from django.db import models

# data schema
class Todo(models.Model):
    title = models.CharField(max_length=150)
    # A short text field (VARCHAR in SQL)
    # max_length=150 means title cannot exceed 150 characters
    description = models.CharField(max_length=500)
    # Another text field for details (max 500 characters)
    completed = models.BooleanField(default=False)
     # A True/False field
    # default=False means new todos are not completed by default

    # Controls how the object is displayed in admin panel or shell
    def __str__(self):
        # Shows the todo title instead of object memory address
        return self.title