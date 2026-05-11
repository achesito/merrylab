from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'login.html')
def signUp(request):
    return render(request,'signup.html')