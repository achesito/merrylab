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
    
    @action(detail=False, methods=['get'], url_path='numExamen')
    def getByExamen(self, request):
        exa = request.GET.get('examen')
        items = self.get_queryset().todos().filter(examen=exa)
        serializer = self.get_serializer(items, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['post'], url_path='obtenerTodos')
    def obtenerTodos(self, request):
        elements = request.data
        data = []
        items = self.get_queryset().paramValores(elements)
        for n in items:
            i = self.get_queryset().filter(parametro=n.parametro).select_related('parametro').first()
            unidad = i.parametro.unidad.nombre if i.parametro.unidad else "N/A"
            v = self.get_queryset().filter(parametro=n.parametro).select_related('parametro').first()
            
            if v.parametro.valorReferencia:
                valor = str(v.parametro.valorReferencia.valorMinimo) + " - " + str(v.parametro.valorReferencia.valorMaximo)
            else:
                valor = "N/A"  # Sin valores de referencia
            
            data.append({
                'nombre' : i.parametro.nombreParametro,
                'valor' : n.valor,
                'unidad' : unidad,
                'referencia' : valor
            })
        return Response({
            'items' : data
        })
    @action(detail=False, methods=['get'], url_path='todos')
    def resultados(self, request):
        exam = request.GET.get('examen')
        results = self.get_queryset().filter(examen=exam)
        serializer = self.get_serializer(results, many=True)
        return Response(serializer.data)
    
    