from django.shortcuts import render

def renderRegistro(request):
    return render(request, 'index.html')

def renderConsultarRegistro(request):
    return render(request,'consultarRegistro.html')

def renderAgregarPaciente(request):
    return render(request, 'agregarPaciente.html')

def renderTipoExamen(request):
    return render(request, 'agregarTipoExamen.html')

def renderAgregarValor(request):
    return render(request, 'agregarValorReferencia.html')

def renderAgregarExamen(request):
    return render(request, 'agregarExamen.html')

def renderConsultar(request, entity):
    return render(request, 'consultarRegistro.html', {'entity' : entity})

def renderExamenTipo(request, entity):
    return render(request, 'agregarTipoExamen.html', {'entity' : entity})

def renderExamen(request, entity):
    return render(request, 'agregarExamen.html', {'entity' : entity})

def renderPaciente(request, entity):
    return render(request, 'agregarPaciente.html', {'entity' : entity})

def renderEstablecimiento(request):
    return render(request, 'agregarEstablecimiento.html')

<<<<<<< HEAD
def pacienteFilter(request):
    nombre = request.GET.get('nombre')
    apellido = request.GET.get('apellido')
    apellidoMaterno = request.GET.get('apellidoMaterno')
    sexo = request.GET.get('sexo')
    fechaNacimiento = request.GET.get('fechaNacimiento')
    dui = request.GET.get('dui')
    return render(request,'consultarRegistro.html' ,{
        'nombre' : nombre,
        'primer-apellido' : apellido,
        'segundo-apellido' : apellidoMaterno,
        'sexo' : sexo,
        'fechaNacimiento' : fechaNacimiento,
        'dui' : dui 
    })
    
def tipoFilter(request):
    nombre = request.GET.get('nombre')
    patologia = request.GET.get('patologia')
    costoMenor = request.GET.get('costoMenor')
    costoMayor = request.GET.get('costoMayor')
    return render(request, 'consultarRegistro.html', {
        'nombre' : nombre,
        'patologia' : patologia,
        'costoMenor' : costoMenor,
        'costoMayor' : costoMayor
    })
    
def examenFilter(request):
    nombre = request.GET.get('nombre')
    apellido = request.GET.get('apellido')
    apellidoMaterno = request.GET.get('apellidoMaterno')
    tipoExamen = request.GET.get('tipoExamen')
    fechaInicio = request.GET.get('inicioFecha')
    fechaFin = request.GET.get('finFecha')
    return render(request, 'consultarRegistro.html', {
        'nombre' : nombre,
        'apellido' : apellido,
        'apellidoMaterno' : apellidoMaterno,
        'tipoExamen' : tipoExamen,
        'fechaInicio' : fechaInicio,
        'fechaFin' : fechaFin
    })

def renderLaboratorio(request):
    return render(request,'agregarEstablecimient.html')
=======
def renderLogin(request):
    return render(request,'login.html')
>>>>>>> dfbb0d70c4a559c5cc4fdd70d2dc30d722fabf4b
