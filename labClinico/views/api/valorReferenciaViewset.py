from rest_framework import response,status
from rest_framework import request
from rest_framework import viewsets
from ...models.valorReferencia import ValorReferencia
from ...serializer import *

class valorReferenciaViewset(viewsets.ModelViewSet):
    queryset = ValorReferencia.objects.all()
    serializer_class = valorReferenciaSerializer

