from django.db import models
class Laboratorio(models.Model):
    idLaboratorio = models.AutoField(primary_key=True)
    correoElectronico = models.CharField(max_length=80, unique=False, null=False)
    urbanizacion = models.CharField(max_length=50)
    ciudad = models.CharField(max_length=30)
    referencia = models.CharField(max_length=30)
    nombre = models.CharField(max_length=50)