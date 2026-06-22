from django.urls import include
from django.urls import path
from .views.web import *
from .views.resultadosView import examenPdfView
from rest_framework.routers import DefaultRouter
from labClinico.views.api.valorReferenciaViewset import valorReferenciaViewset
from labClinico.views.api.unidadViewset import unidadMedidaViewset
from labClinico.views.api.tipoExamenViewset import tipoExamenViewset
from labClinico.views.api.parametroViewset import parametroViewset
from labClinico.views.api.parametroExamenViewset import ParametroExamenViewset
from labClinico.views.api.examenViewset import examenViewset
from labClinico.views.api.resultadoViewset import resultadoViewset
from labClinico.views.api.pacienteViewset import pacienteViewset
<<<<<<< HEAD
from labClinico.views.api.establecimientoViewset import EstablishmentViewSet
=======
from labClinico.views.api.loginViewset import LoginAPIView
from labClinico.views.api.loginViewset import LogoutAPIView

>>>>>>> dfbb0d70c4a559c5cc4fdd70d2dc30d722fabf4b

router = DefaultRouter()
router.register(r'valorReferencia',valorReferenciaViewset, basename='valorReferencia')
router.register(r'unidadMedida',unidadMedidaViewset, basename='unidadMedida'),
router.register(r'tipoExamen',tipoExamenViewset,basename='tipoExamen'),
router.register(r'parametro', parametroViewset, basename='parametro'),
router.register(r'parametroExamen', ParametroExamenViewset, basename='parametroExamen'),
router.register(r'examen', examenViewset, basename='examen'),
router.register(r'resultado', resultadoViewset, basename='resultado'),
router.register(r'paciente', pacienteViewset, basename='paciente'),
router.register(r'establishment', EstablishmentViewSet)


urlpatterns = [
    path('login/', LoginAPIView.as_view(), name='login'),
    # path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('logout/', LogoutAPIView.as_view(), name='logout'),
    path('consultarRegistro/1', renderConsultarRegistro),
    path('consultarRegistro/<int:entity>/', renderConsultar),
    path('tipoexamen/<int:entity>/', renderExamenTipo),
    path('examen/<int:entity>/', renderExamen),
    path('agregarPaciente/<int:entity>/', renderPaciente),
    path('index/', renderRegistro, name='registroUsuarios'),
    path('tipoexamen/', renderTipoExamen),
    path('valorReferencia/', renderAgregarValor),
    path('api/',include(router.urls)),
    path('agregarExamen/', renderAgregarExamen, name='agregarExamen'),
    path('agregarPaciente/', renderAgregarPaciente),
    path('agregarEstablecimiento/', renderEstablecimiento),
<<<<<<< HEAD
    path('consultarRegistro/pacienteFilter/', pacienteFilter),
    path('consultarRegistro/tipoFilter/', tipoFilter),
    path('consultarRegistro/examenFilter/', examenFilter),
    path('laboratorio/',renderEstablecimiento),
    path('resultadosExamen/', examenPdfView.as_view())
=======
    path('', renderLogin)
>>>>>>> dfbb0d70c4a559c5cc4fdd70d2dc30d722fabf4b
]
