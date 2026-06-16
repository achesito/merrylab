from rest_framework import  status, request
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action
import json
from ...models.examen import examenQuerySet, Examen
from ...serializer import *

class examenViewset(viewsets.ModelViewSet):
    serializer_class = examenSerializer
    
    def get_queryset(self):
        query : examenQuerySet = Examen.objects
        return query.todos()
    
    