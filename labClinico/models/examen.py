from django.db import models
from .tipoExamen import TipoExamen
from .muestra import Muestra
# from .perfil import Perfil
class Examen(models.Model):
    idExamen = models.AutoField(primary_key=True)
    fecha = models.DateField(null=False)
    fechaEntrega = models.DateField(null=False)
    estado = models.CharField(max_length=50, null=False, unique=False)
    nombreResponsable = models.CharField(max_length=70, unique=False, null=False)
    tipoExamen = models.ForeignKey(TipoExamen, on_delete=models.CASCADE)
    muestra = models.ForeignKey(Muestra, on_delete=models.CASCADE)
    perfil = models.ForeignKey('labClinico.Perfil', on_delete=models.CASCADE)