from django.db import models
class Recepcionista(models.Model):
    nombre = models.CharField(max_length=50)
    correo = models.CharField(max_length=60)
    nombreUsuario = models.CharField(max_length=50)
    contrasenya = models.CharField(max_length=40)