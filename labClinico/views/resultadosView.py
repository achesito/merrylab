from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.authentication import BasicAuthentication
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.utils.timezone import datetime
from xhtml2pdf import pisa

class examenPdfView(APIView):
    authentication_classes = []
    permission_classes = [AllowAny]

    def post(self, request):
        list_element = request.data
        render = 'resultadosExamen.html'
        print("dsaad");
        print(list_element['elements']['items'])
        data = {
            "establishment" : list_element['establishment'],
            "paciente" : list_element['paciente'],
            "examen" : list_element['examen'],
            "elements" : list_element['elements']['items'],
        }
        html = render_to_string(
            render,
            context=data,
            request=request
        )
        response = HttpResponse(content_type="application/pdf")
        pisa.CreatePDF(html, dest=response)
        return response