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