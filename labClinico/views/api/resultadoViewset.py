from rest_framework import  status, request
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action
import json
from ...models.resultado import Resultado, resultadoQueryset
from ...serializer import *

class resultadoViewset(viewsets.ModelViewSet):
    serializer_class = resultadoSerializer
    
    def get_queryset(self):
        query : resultadoQueryset = Resultado.objects
        return query.todos()
    
    def create(self, request, *args, **kwargs):
        is_many = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=is_many)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    