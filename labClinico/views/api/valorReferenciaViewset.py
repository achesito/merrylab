from rest_framework import response,status
from rest_framework import request
from rest_framework import viewsets
from ...models.valorReferencia import ValorReferencia, valorReferenciaQuerySet
from ...serializer import *
from rest_framework.response import Response

class valorReferenciaViewset(viewsets.ModelViewSet):
    serializer_class = valorReferenciaSerializer
    
    def get_queryset(self):
        query : valorReferenciaQuerySet = ValorReferencia.objects
        return query.todos()
    
    def create(self, request, *args, **kwargs):
        edadMin = request.POST.get('edadMinima')
        edadMax = request.POST.get('edadMaxima')
        valorMin = request.POST.get('valorMinimo')
        valorMax = request.POST.get('valorMaximo')
        sex = request.POST.get('sexo')
        element = self.get_queryset().filter(edadMinima=edadMin, edadMaxima=edadMax, valorMinimo=valorMin, valorMaximo=valorMax, sexo=sex).first()
        if (element != None):
            return Response({'error' : 'este valor de referencia ya existe'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            serializer = self.get_serializer(data=request.data, many=False)
            serializer.is_valid(raise_exception=True)
            self.perform_create(serializer)
            headers = self.get_success_headers(serializer.data)
            return Response(serializer.data, status=status.HTTP_201_CREATED, headers=headers)
            
