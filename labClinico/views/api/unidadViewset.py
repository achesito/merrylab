from rest_framework import response,status, request
from rest_framework import viewsets
import json
from ...models import UnidadMedida
from ...serializer import *

class unidadMedidaViewset(viewsets.ModelViewSet):
    queryset = UnidadMedida.objects.all()
    serializer_class = unidadMedidaSerializer