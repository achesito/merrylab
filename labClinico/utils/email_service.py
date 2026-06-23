# labClinico/utils/email_service.py
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

class EmailService:
    @staticmethod
    def enviar_confirmacion_examen(paciente, examen, tipo_examen):
        """
        Envía correo de confirmación cuando se crea un examen
        """
        if not paciente.correoElectronico:
            logger.warning(f'Paciente {paciente.idPaciente} sin correo, se omite envío')
            return False

        try:
            # Datos para el template
            context = {
                'nombre_paciente': f"{paciente.nombre} {paciente.apellido}",
                'tipo_examen': tipo_examen.nombre,
                'fecha_examen': examen.fecha.strftime('%d/%m/%Y'),
                'fecha_entrega': examen.fechaEntrega.strftime('%d/%m/%Y') if examen.fechaEntrega else 'Por definir',
                'responsable': examen.nombreResponsable,
                'laboratorio': examen.laboratorio.nombre,
            }
            
            # Renderizar HTML del correo
            html_message = render_to_string('emails/confirmacion_examen.html', context)
            plain_message = strip_tags(html_message)
            
            # Crear y enviar correo
            email = EmailMultiAlternatives(
                subject=f'Confirmación de Examen - {tipo_examen.nombre}',
                body=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[paciente.correoElectronico]
            )
            email.attach_alternative(html_message, "text/html")
            
            # Enviar
            email.send(fail_silently=False)
            logger.info(f'Correo enviado a {paciente.correoElectronico}')
            return True
            
        except Exception as e:
            logger.error(f'Error enviando correo: {str(e)}')
            return False
    
    @staticmethod
    def enviar_resultados_examen(paciente, examen, tipo_examen, pdf_content=None):
        """
        Envía correo con resultados del examen (opcionalmente con PDF)
        """
        if not paciente.correoElectronico:
            logger.warning(f'Paciente {paciente.idPaciente} sin correo, se omite envío')
            return False

        try:
            context = {
                'nombre_paciente': f"{paciente.nombre} {paciente.apellido}",
                'tipo_examen': tipo_examen.nombre,
                'fecha_examen': examen.fecha.strftime('%d/%m/%Y'),
                'fecha_entrega': examen.fechaEntrega.strftime('%d/%m/%Y'),
                'responsable': examen.nombreResponsable,
            }
            
            html_message = render_to_string('emails/resultados_examen.html', context)
            plain_message = strip_tags(html_message)
            
            email = EmailMultiAlternatives(
                subject=f'Resultados de Examen - {tipo_examen.nombre}',
                body=plain_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[paciente.correoElectronico]
            )
            email.attach_alternative(html_message, "text/html")
            
            # Adjuntar PDF si existe
            if pdf_content:
                email.attach(
                    f'resultados_{examen.idExamen}.pdf',
                    pdf_content,
                    'application/pdf'
                )
            
            email.send(fail_silently=False)
            logger.info(f'Resultados enviados a {paciente.correoElectronico}')
            return True
            
        except Exception as e:
            logger.error(f'Error enviando resultados: {str(e)}')
            return False