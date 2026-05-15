from django.urls import include
from django.urls import path
from .views.web import *

urlpatterns = [
    path('', renderConsultarRegistro),
    path('index.html/', renderRegistro, name='registroUsuarios')
]


