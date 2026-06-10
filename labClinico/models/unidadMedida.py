from django.db import models

class unidadMedidaQuerySet(models.QuerySet):
    def todos(self):
        return self.all()

class unidadMedidaManager(models.Manager):
    def get_queryset(self):
        return unidadMedidaQuerySet(self.model, using=self.db)
    

class UnidadMedida(models.Model):
    idUnidad = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, null=False, unique=True)
    magnitud = models.CharField(max_length=50, null=False)
    
    objects = unidadMedidaQuerySet.as_manager()
    