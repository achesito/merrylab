from rest_framework import  status, request
from rest_framework.response import Response
from rest_framework import viewsets
from rest_framework.decorators import action
import json
from ...models.parametroExamen import paramExamenQuerySet, ParametroExamen
from ...serializer import *

class ParametroExamenViewset(viewsets.ModelViewSet):
    serializer_class = parametroExamenSerializer
    
    def get_queryset(self):
        query: paramExamenQuerySet = ParametroExamen.objects
        return query.todos() 
    
    def create(self, request, *args, **kwargs):
        es_muchos = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=es_muchos)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
    
    @action(detail=False,methods=['get'], url_path='tipoExamen')
    def getParametros(self, request):
        items = self.get_queryset().getParametros(request.GET.get('tipoExamen'))
        print(request.GET.get('tipoExamen'))
        elements = parametroSerializer(items, many=True, context={'request': request})
        return Response(elements.data)
