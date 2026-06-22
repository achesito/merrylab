from django.db import models
from .examen import Examen
from .parametro import Parametro 

class resultadoQueryset(models.QuerySet):
    def todos(self):
        return self.all()
    
    def paramValores(self, items):
        elements = self.todos().filter(idResultado__in=items)
        return elements
        
class Resultado(models.Model):
    idResultado = models.AutoField(primary_key=True)
    valor = models.CharField(max_length=40, null=False, unique=False)
    examen = models.ForeignKey(Examen, on_delete=models.CASCADE)
    parametro = models.ForeignKey(Parametro, on_delete=models.CASCADE)
    
    objects = resultadoQueryset.as_manager()