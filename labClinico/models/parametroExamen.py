from django.db import models
from .tipoExamen import TipoExamen
from .parametro import Parametro

class paramExamenQuerySet(models.QuerySet):
    def todos(self):
        return self.all()
    
    def getParametros(self, id):
        data = self.filter(tipoExamen=id)
        elements = data.select_related('parametro')
        elementos = []
        print(str(len(data)) + "verga")
        for n in elements:
            elementos.append(n.parametro)
        return elementos

class ParametroExamen(models.Model):
    idParametroExamen = models.AutoField(primary_key=True)
    parametro = models.ForeignKey(Parametro,on_delete=models.CASCADE, null=False)
    tipoExamen = models.ForeignKey(TipoExamen, on_delete=models.CASCADE, null=False)
    
    objects = paramExamenQuerySet.as_manager()