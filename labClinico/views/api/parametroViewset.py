from rest_framework import status, request
from rest_framework.response import Response
from rest_framework import viewsets
import json
from ...models import Parametro
from django.db import transaction
from ...serializer import *

class parametroViewset(viewsets.ModelViewSet):
    queryset = Parametro.objects.all()
    serializer_class = parametroSerializer
    
    def create(self, request, *args, **kwargs):
        is_many = isinstance(request.data, list)
        #si solo es un registro hace la insercion por defecto
        if not is_many:
            return super().create(request, *args, **kwargs)
        serializer = self.get_serializer(data=request.data, many=True)
        #se desactiva las validaciones de unicidad para prevenir el comportamiento por defecto de django
        for field in serializer.child.fields.values():
            field.validators = [v for v in field.validators if not hasattr(v, 'queryset')]
        #se valida el serializador
        serializer.is_valid(raise_exception=True)
        #se obtienen las instancias para el modelo desde el serializador
        model_class = self.get_serializer().Meta.model
        instancias = [model_class(**item) for item in serializer.validated_data]
        #usamos una transaccion para garantizar que se ejecuten todos los create que hagan falta, si al caso
        #ya existiera el registro, lo ignora y pasa con otro
        with transaction.atomic():
            model_class.objects.bulk_create(instancias, ignore_conflicts=True)
        #extra todos los nombres de los parametros, que nunca deben ser 100% identicos
        valores_enviados = [item['nombreParametro'] for item in serializer.validated_data]
        #busca los existentes en la base de datos + los que se acaban de agregar y los retorna todos
        registros_finales = model_class.objects.filter(nombreParametro__in=valores_enviados)
        serializer_salida = self.get_serializer(registros_finales, many=True)
        headers = self.get_success_headers(serializer_salida.data)
        return Response(serializer_salida.data, status=status.HTTP_200_OK, headers=headers)