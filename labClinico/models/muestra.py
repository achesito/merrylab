from django.db import models
from .unidadMedida import UnidadMedida
class Muestra(models.Model):
    idMuestra = models.AutoField(primary_key=True)
    tipo = models.CharField(max_length=50, unique=False, null=False)
    fechaTomada = models.DateField(null=False)
    consistencia = models.CharField(max_length=50, unique=False, null=False)
    fechaRecibida = models.DateField(null=False)
    cantidad = models.IntegerField(null=False)
    unidad = models.ForeignKey(UnidadMedida, on_delete=models.CASCADE)