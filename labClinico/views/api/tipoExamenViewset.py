from rest_framework import response,status, request
from rest_framework import viewsets
from rest_framework.response import Response 
import json
from ...models.tipoExamen import TipoExamen, tipoExamenQueryet
from ...serializer import *

class tipoExamenViewset(viewsets.ModelViewSet):
    serializer_class = tipoExamenSerializer
    
    def get_queryset(self):
        query: tipoExamenQueryet = TipoExamen.objects
        return query.todos()
    
    def list(self, request, *args, **kwargs):
        start = request.GET.get('start')
        order = request.GET.get('order')
        data = {}
        level = 0
        if (start == None or order == None):
            data = self.get_queryset().todos()
            serializer = self.get_serializer(data, many=True)
            return Response(serializer.data)
        else:
            if(int(start) == 0):
                level = (self.get_queryset().todos().count % int(order)) if self.get_queryset().todos().count() < int(order) else int(order)
            else:
                result = self.get_queryset().todos().count() - (int(order) * int(start))
                level = int(order) + (int(order) * int(start)) if result > int(order) else self.get_queryset().todos().count()
            items = self.get_queryset().todos()[(int(order) * int(start)) : level]
            serializer = self.get_serializer(items, many=True)
            data = {
                'items' : serializer.data,
                'total' : self.get_queryset().todos().count()
            }
            return Response(data)