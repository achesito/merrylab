from django.db import models
from .unidadMedida import UnidadMedida
from .valorReferencia import valorReferencia
class Parametro(models.Model):
    idParametro = models.AutoField(primary_key=True)
    nombreParametro = models.CharField(max_length=50, unique=False, null=False)
    unidad = models.ForeignKey(UnidadMedida)
    valorReferencia = models.ForeignKey(valorReferencia, null=False)