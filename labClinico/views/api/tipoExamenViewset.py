from rest_framework import response,status, request
from rest_framework import viewsets
from rest_framework.response import Response 
from rest_framework.decorators import action
import json
from ...models.tipoExamen import TipoExamen, tipoExamenQueryet
from ...serializer import *

class tipoExamenViewset(viewsets.ModelViewSet):
    serializer_class = tipoExamenSerializer
    
    def get_queryset(self):
        query : tipoExamenQueryet = TipoExamen.objects
        return query.todos()
    
    def list(self, request, *args, **kwargs):
        start = request.GET.get('start')
        order = request.GET.get('order')
        data = {}
        level = 0
        if (start == None or order == None):
            data = self.get_queryset()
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
        
    @action(detail=False, methods=['get'], url_path='filters')
    def getByFilters(self, request):
        params = []
        level = 0
        start = request.GET.get('start')
        order = request.GET.get('order')
        nombre = request.GET.get('nombre')
        patologia = request.GET.get('patologia')
        costoMenor = request.GET.get('costoMenor')
        costoMayor = request.GET.get('costoMayor')
        query = """
        SELECT *
        FROM "labClinico_tipoexamen" AS tp
        WHERE """
        print("\n")
        if (nombre != "any" and nombre != None and nombre != ""):
            nombre = f"{nombre}%"
            query += "tp.nombre LIKE %s" 
            params.append(nombre)
        if (patologia != "any" and patologia != None and patologia != ""):
            query += " AND tp.patologia = %s"
            params.append(patologia)
        if (costoMenor != "any" and costoMenor != None and costoMenor != ""):
            query += " AND tp.costo > %s"
            params.append(costoMenor)
        if (costoMayor != "any" and costoMayor != None and costoMayor != ""):
            query += " AND tp.costo < %s"
            params.append(costoMayor)
        elements = self.get_queryset().todos().raw(query, params)
        if (int(start) == 0):
            level = (len(elements) % int(order)) if len(elements) < int(order) else int(order)
        else:
            result = len(elements) - (int(order) * int(start))
            level = int(order) + (int(order) * int(start)) if result > int(order) else len(elements)
        data = elements[(int(order) * int(start)) : level]
        print(query)
        print(patologia + "adasd")
        print("\n")
        print(params)
        serializer = self.get_serializer(data, many=True)
        return Response({
            'items' : serializer.data,
            'total' : len(self.get_queryset().todos().raw(query, params))
        })