from django.db import models
class ValorReferencia(models.Model):
    idValor = models.AutoField(primary_key=True)
    edadMinima = models.IntegerField(null=False)
    edadMaxima = models.IntegerField(null=False)
    sexo = models.CharField(max_length=50, unique=False, null=False)
    valorMaximo = models.IntegerField(null=False)
    valorMinimo = models.IntegerField(null=False)