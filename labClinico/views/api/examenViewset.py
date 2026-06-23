from rest_framework import  status, request
from rest_framework import viewsets
from rest_framework.decorators import action
import json
from rest_framework.response import Response
from ...models.examen import examenQuerySet, Examen
from ...serializer import *
from django.http import HttpResponse
from django.template.loader import get_template
from xhtml2pdf import pisa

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
            level = (self.get_queryset().todos().count() % int(order)) if self.get_queryset().todos().count() < int(order) else int(order)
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
        
    @action(detail=False, methods=['get'], url_path='pacienteExamen')
    def getByPaciente(self, request):
        paciente1 = request.GET.get('paciente')
        pacient = self.get_queryset().filter(paciente=paciente1).select_related('paciente').first()
        element = {
            'nombre' : pacient.paciente.nombre,
            'apellido' : pacient.paciente.apellido,
            'apellidoMaterno' : pacient.paciente.apellidoMaterno,
            'fecha' : pacient.paciente.fechaNacimiento,
            'correo' : pacient.paciente.correoElectronico,
            'dui' : pacient.paciente.dui
        }
        return Response({
            'paciente' : element
        })
    
    @action(detail=False, methods=['get'], url_path='filters')
    def getByFilters(self, request):
        params = []
        level = 0
        start = request.GET.get('start')
        order = request.GET.get('order')
        nombre = request.GET.get('nombre')
        apellido = request.GET.get('apellido')
        apellidoMaterno = request.GET.get('apellidoMaterno')
        tipoExamen = request.GET.get('tipoExamen')
        fechaInicio = request.GET.get('inicioFecha')
        fechaFin = request.GET.get('finFecha')
        items = []
        query = """
        SELECT e."idExamen", p.nombre, p.apellido, e.fecha, e.estado, tp.nombre as titulo
        FROM "labClinico_examen" e
        INNER JOIN "labClinico_paciente" AS p 
        ON p."idPaciente" = e."paciente_id"
        INNER JOIN "labClinico_tipoexamen" tp ON
        tp."idTipo" = e."tipoExamen_id"
        WHERE """
        print(apellido)
        print(apellidoMaterno)
        print(nombre)
        print("\n")
        if (tipoExamen != "any" and tipoExamen != None and tipoExamen != ""):
            query += "tp.nombre = %s"
            params.append(tipoExamen)
        if (nombre != "any" and nombre != None and nombre != ""):
            print(nombre)
            query += " AND p.nombre = %s"
            params.append(nombre)
        if (apellido != "any" and apellido != None and apellido != ""):
            print(nombre)
            query += " AND p.apellido = %s"
            params.append(apellido)
        if (apellidoMaterno != "any" and apellidoMaterno != None and apellidoMaterno != ""):
            print(nombre)
            query += " AND p.apellidoMaterno = %s"
            params.append(apellidoMaterno)
        if (fechaInicio != "" and fechaInicio != None):
            params.append(fechaInicio)
        if (fechaFin != "" and fechaFin != None):
            params.append(fechaFin)
        line = lambda x, y : "AND e.fecha >= %s" if x != None and str(y) == "" else " AND e.fecha <= %s" if x == "" and y != None else " AND e.fecha >= %s" + " AND e.fecha <= %s"  if x != None and y != None else ""
        if (len(line(fechaInicio, fechaFin)) > 0):
            print(line(fechaInicio, fechaFin))
            query += line(fechaInicio, fechaFin)
        elements = self.get_queryset().todos().raw(query, params)
        if (int(start) == 0):
            level = (len(elements) % int(order)) if len(elements) < int(order) else int(order)
        else:
            result = len(elements) - (int(order) * int(start))
            level = int(order) + (int(order) * int(start)) if result > int(order) else len(self.get_queryset().todos().raw(query, params))
        data = elements[(int(order) * int(start)) : level]
        for n in data:
            items.append({
                'paciente' : n.nombre + " " + n.apellido,
                'nombre' : n.titulo,
                'fecha' : n.fecha,
                'estado' : n.estado,
                'id' : n.idExamen
            })
        return Response({
            'items' : items,
            'total' : len(self.get_queryset().todos().raw(query, params))
        })
    