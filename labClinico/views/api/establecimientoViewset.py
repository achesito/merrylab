from rest_framework import viewsets, status
import json
from rest_framework.response import Response
from ...models import Laboratorio
from ...serializer import establishmentSerializer

class EstablishmentViewSet(viewsets.ModelViewSet):
    queryset = Laboratorio.objects.all()
    serializer_class = establishmentSerializer
    