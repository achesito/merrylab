from rest_framework import response,status, request
from rest_framework import viewsets
import json
from ...models import TipoExamen
from ...serializer import *

class tipoExamenViewset(viewsets.ModelViewSet):
    queryset = TipoExamen.objects.all()
    serializer_class = tipoExamenSerializer