from django.db import models
from .parametro import Parametro
class TipoExamen(models.Model):
    idTipo = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, unique=True, null=False)
    patologia = models.CharField(max_length=50, unique=True, null=False)
    costo = models.DecimalField(max_digits=10, decimal_places=3)