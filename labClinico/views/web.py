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

def renderLogin(request):
    return render(request,'login.html')