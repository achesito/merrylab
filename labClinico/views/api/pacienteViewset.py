from rest_framework import viewsets
from rest_framework import status
from rest_framework.permissions import IsAuthenticated 
from ...models.paciente import pacienteQueryset, Paciente
from ...serializer import *
from rest_framework.response import Response
from rest_framework.decorators import action

class pacienteViewset(viewsets.ModelViewSet):
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated]  
    
    def get_queryset(self):
        query: pacienteQueryset = Paciente.objects
        return query.todos()
    
    def list(self, request, *args, **kwargs):
        start = request.GET.get('start')
        order = request.GET.get('order')
        level = 0
        if(int(start) == 0):
            level = (self.get_queryset().todos().count % int(order)) if self.get_queryset().todos().count() < int(order) else int(order)
        else:
            result = self.get_queryset().todos().count() - (int(order) * int(start))
            level = int(order) + (int(order) * int(start)) if result > int(order) else self.get_queryset().todos().count()
        items = self.get_queryset().todos()[(int(order) * int(start)) : level]
        serializer = self.get_serializer(items, many=True)
        return Response({
            'items' : serializer.data,
            'total' : self.get_queryset().todos().count()  
        })    
                
    @action(detail=False, methods=['get'], url_path='getByData')
    def getByData(self, request):
        Dui = request.GET.get('dui')
        nomb = request.GET.get('nombre')
        apellido_pat = request.GET.get('apellidoPaterno')
        apellido_mat = request.GET.get('apellidoMat')
        fecha = request.GET.get('fecha')
        mail = request.GET.get('correo')
        if (nomb != "any" and apellido_mat != "any" and apellido_pat != "any" and (fecha != "" and fecha != "NULL") ):
            if(Dui == "any" and mail == "any"):
                return Response({'error': 'invalid params'}, status=status.HTTP_400_BAD_REQUEST)
            else:
                if (mail != "any" and Dui == "any"):
                    resp = self.get_queryset().filter(nombre=nomb,apellido=apellido_pat,apellidoMaterno=apellido_mat,fechaNacimiento=fecha,correo=mail).get()
                else:
                    resp = self.get_queryset().filter(dui=Dui).get()
                    dat = self.get_serializer(resp, many=False)
                return Response({
                    'item' : dat.data,
                    'status' : 400
                })    
        else:
            return Response({'error': 'invalid params'}, status=status.HTTP_400_BAD_REQUEST)