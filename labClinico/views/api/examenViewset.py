from rest_framework import  status, request
from rest_framework import viewsets
from rest_framework.decorators import action
import json
from rest_framework.response import Response
from ...models.examen import examenQuerySet, Examen
from ...serializer import *

class examenViewset(viewsets.ModelViewSet):
    serializer_class = examenSerializer
    
    def get_queryset(self):
        query : examenQuerySet = Examen.objects
        return query.todos()
    
    def list(self, request, *args, **kwargs):
        start = request.GET.get('start')
        order = request.GET.get('order')
        elements = []
        level = 0
        if (int(start) == 0):
            level = (self.get_queryset().todos().count % int(order)) if self.get_queryset().todos().count() < int(order) else int(order)
        else:
            result = self.get_queryset().todos().count() - (int(order) * int(start))
            level = int(order) + (int(order) * int(start)) if result > int(order) else self.get_queryset().todos().count()
        items = self.get_queryset().todos()[(int(order) * int(start)) : level]
        for n in items:
            elements.append({
                'id' : n.idExamen,
                'estado' : n.estado,
                'nombre' : self.get_queryset().get_tipo(n.tipoExamen),
                'paciente' : self.get_queryset().get_paciente(n.paciente),
                'fecha' : n.fecha
            })
        return Response({
            'items' : elements,
            'total' : self.get_queryset().todos().count()  
        })
    