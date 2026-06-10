from django.db import models
class Recepcionista(models.Model):
    id_recepcionista = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    correo = models.CharField(max_length=60)
    nombreUsuario = models.CharField(max_length=50)
    contrasenya = models.CharField(max_length=40)