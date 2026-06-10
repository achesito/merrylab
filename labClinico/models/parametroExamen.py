from django.db import models
from .tipoExamen import TipoExamen
from .parametro import Parametro

class ParametroExamen(models.Model):
    idParametroExamen = models.AutoField(primary_key=True)
    parametro = models.ForeignKey(Parametro,on_delete=models.CASCADE, null=False)
    tipoExamen = models.ForeignKey(TipoExamen, on_delete=models.CASCADE, null=False)