from django.db import models
from datetime import date
from .tipoExamen import TipoExamen
from .laboratorio import Laboratorio
from .paciente import Paciente

class examenQuerySet(models.QuerySet):
    def todos(self):
        return self.all()

class Examen(models.Model):
    idExamen = models.AutoField(primary_key=True)
    fecha = models.DateField(null=False)
    fechaEntrega = models.DateField(null=True, default=date.today)
    estado = models.CharField(max_length=50, null=False, unique=False)
    nombreResponsable = models.CharField(max_length=70, unique=False, null=False)
    tipoExamen = models.ForeignKey(TipoExamen, on_delete=models.CASCADE)
    laboratorio = models.ForeignKey(Laboratorio, on_delete=models.CASCADE)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    
    objects = examenQuerySet.as_manager()