from django.db import models
# from .examen import Examen
from .paciente import Paciente
class Perfil(models.Model):
    titulo = models.CharField(max_length=50, unique=False, null=False)
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    fechaConstruccion = models.DateField(null=False)