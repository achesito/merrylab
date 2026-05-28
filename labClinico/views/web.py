from django.shortcuts import render

def renderRegistro(request):
    return render(request, 'index.html')

def renderConsultarRegistro(request):
    return render(request,'consultarRegistro.html')

def renderAgregarPaciente(request):
    return render(request, 'agregarPaciente.html')