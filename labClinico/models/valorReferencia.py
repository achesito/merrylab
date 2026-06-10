from django.db import models

class valorReferenciaQuerySet(models.QuerySet):
    def todos(self):
        return self.all()

class valorReferenciaManager(models.Manager):
    def get_queryset(self):
        return valorReferenciaQuerySet(self.model, using=self.db)

class ValorReferencia(models.Model):
    idValor = models.AutoField(primary_key=True)
    edadMinima = models.IntegerField(null=False)
    edadMaxima = models.IntegerField(null=False)
    sexo = models.CharField(max_length=50, unique=False, null=False)
    valorMaximo = models.IntegerField(null=False)
    valorMinimo = models.IntegerField(null=False)
    
    objects = valorReferenciaQuerySet.as_manager()