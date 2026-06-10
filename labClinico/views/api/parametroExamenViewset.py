from rest_framework import  status, request
from rest_framework.response import Response
from rest_framework import viewsets
import json
from ...models import ParametroExamen
from ...serializer import *

class ParametroExamenViewset(viewsets.ModelViewSet):
    queryset = ParametroExamen.objects.all()
    serializer_class = parametroExamenSerializer
    
    def create(self, request, *args, **kwargs):
        es_muchos = isinstance(request.data, list)
        serializer = self.get_serializer(data=request.data, many=es_muchos)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)