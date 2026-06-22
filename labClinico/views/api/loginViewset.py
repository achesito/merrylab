from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.authtoken.models import Token
from django.conf import settings

class LoginAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get('username') or request.data.get('userName')
        password = request.data.get('password')
        
        if not username or not password:
            return Response(
                {"error": "Usuario y contraseña son requeridos."}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        USUARIO_PERMITIDO = getattr(settings, 'LOGIN_USER_ALLOWED', 'adminLab')
        PASSWORD_PERMITIDA = getattr(settings, 'LOGIN_PASSWORD', 'admin123')
        
        if username.strip() != USUARIO_PERMITIDO:
            return Response(
                {"error": "Acceso denegado."}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        if password != PASSWORD_PERMITIDA:
            return Response(
                {"error": "Contraseña incorrecta."}, 
                status=status.HTTP_401_UNAUTHORIZED
            )
        
        from django.contrib.auth.models import User
        user, created = User.objects.get_or_create(username=username)
        token, created = Token.objects.get_or_create(user=user)
        
        return Response({
            "message": "Login exitoso",
            "token": token.key,
            "user": user.username
        }, status=status.HTTP_200_OK)


class LogoutAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            request.user.auth_token.delete()
            return Response(
                {"message": "Sesión cerrada correctamente"}, 
                status=status.HTTP_200_OK
            )
        except Exception as e:
            return Response(
                {"error": str(e)}, 
                status=status.HTTP_400_BAD_REQUEST
            )