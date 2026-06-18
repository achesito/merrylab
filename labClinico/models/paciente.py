from django.db import models

class pacienteQueryset(models.QuerySet):
    def todos(self):
        return self.all()

class Paciente(models.Model):
    idPaciente = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50, unique=False, null=False)
    sexo = models.CharField(max_length=15, unique=False, null=False)
    fechaNacimiento = models.DateField(unique=False, null=False)
    correoElectronico = models.CharField(max_length=80, unique=False, null=True)
    dui = models.CharField(max_length=20, unique=True, null=True)
    apellido = models.CharField(max_length=50, unique=False, null=False)
    apellidoMaterno = models.CharField(max_length=50, unique=False, null=False)
    
    objects = pacienteQueryset.as_manager()