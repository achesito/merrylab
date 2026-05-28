from django.db import models
from .unidadMedida import UnidadMedida
from .valorReferencia import ValorReferencia
class Parametro(models.Model):
    idParametro = models.AutoField(primary_key=True)
    nombreParametro = models.CharField(max_length=50, unique=False, null=False)
    unidad = models.ForeignKey(UnidadMedida, on_delete=models.CASCADE)
    valorReferencia = models.ForeignKey(ValorReferencia, null=False, on_delete=models.CASCADE)