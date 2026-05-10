from django.db import models
class UnidadMedida(models.Model):
    idUnidad = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, null=False, unique=True)
    magnitud = models.CharField(max_length=50, null=False)