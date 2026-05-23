from django.shortcuts import render

# import view sets from the REST framework
from rest_framework import viewsets

# import the TodoSerializer from the serializer file
from .serializers import TodoSerializer

# import the Todo model from the models file
from .models import Todo

# create a class for the Todo model viewsets
class TodoView(viewsets.ModelViewSet):
    # ModelViewSet gives you full CRUD functionality automatically:
    # - list (GET all)
    # - retrieve (GET one)
    # - create (POST)
    # - update (PUT/PATCH)
    # - delete (DELETE)


    # create a serializer class and 
    # assign it to the TodoSerializer class
    serializer_class = TodoSerializer
     # Tells Django REST Framework how to convert data (model ↔ JSON)

    # define a variable and populate it 
    # with the Todo list objects
    # Defines which data this API works with
    # "all()" means it will handle all Todo records in the database
    queryset = Todo.objects.all()


    """
    This file is the core of your API logic.

It connects:

Database (models)
Serializer (JSON conversion)
API endpoints (HTTP requests)
    """