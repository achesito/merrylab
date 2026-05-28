from django.urls import include
from django.urls import path
from .views.web import *

urlpatterns = [
    path('', renderConsultarRegistro),
    path('index/', renderRegistro, name='registroUsuarios'),
    path('paciente/', renderAgregarPaciente)
]
