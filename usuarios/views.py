import re
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle
from rest_framework_simplejwt.tokens import RefreshToken


class LoginRateThrottle(AnonRateThrottle):
    scope = 'login'


def validar_password_segura(password: str, username: str = ""):
    if len(password) < 8:
        return "La contraseña debe tener al menos 8 caracteres."

    # No puede ser solo números (evita 12345678, 87654321, etc.)
    if password.isdigit():
        return "La contraseña no puede contener solo números."

    # Debe incluir al menos una letra o palabra
    if not re.search(r"[A-Za-zÁÉÍÓÚáéíóúÑñ]", password):
        return "La contraseña debe incluir al menos una letra o palabra."

    # Debe incluir al menos un número
    if not re.search(r"\d", password):
        return "La contraseña debe incluir al menos un número."

    # Bloquea contraseñas demasiado comunes
    comunes = {
        "12345678",
        "87654321",
        "123456789",
        "987654321",
        "password",
        "password1",
        "contraseña",
        "qwerty123",
    }
    if password.lower() in comunes:
        return "Esa contraseña es demasiado común. Usa una más segura."

    # Evita que sea igual al nombre de usuario
    if username and password.lower() == username.lower():
        return "La contraseña no puede ser igual a tu nombre de usuario."

    return None


@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([LoginRateThrottle])
def login_view(request):
    username = request.data.get('username', '').strip()
    password = request.data.get('password', '')
    user = authenticate(username=username, password=password)

    if user is None:
        return Response(
            {'error': 'Credenciales incorrectas'},
            status=status.HTTP_401_UNAUTHORIZED
        )

    refresh = RefreshToken.for_user(user)
    return Response({
        'token': str(refresh.access_token),
        'refresh': str(refresh),
        'username': user.username,
        'email': user.email,
        'is_admin': user.is_staff,
    })


@api_view(['POST'])
@permission_classes([AllowAny])
def registro_view(request):
    username = request.data.get('username', '').strip()
    email = request.data.get('email', '').strip().lower()
    password = request.data.get('password', '')

    if not username or not email or not password:
        return Response(
            {'error': 'Usuario, correo y contraseña obligatorios'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Validar seguridad de la contraseña
    error_password = validar_password_segura(password, username)
    if error_password:
        return Response(
            {'error': error_password},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Evita usuarios duplicados
    if User.objects.filter(username__iexact=username).exists():
        return Response(
            {'error': 'Este nombre de usuario ya está ocupado. Por favor, regístrate con otro.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Evita correos duplicados
    if User.objects.filter(email__iexact=email).exists():
        return Response(
            {'error': 'Este correo electrónico ya está registrado.'},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_user(username=username, email=email, password=password)
    refresh = RefreshToken.for_user(user)
    return Response({
        'token': str(refresh.access_token),
        'refresh': str(refresh),
        'username': user.username,
        'email': user.email,
        'is_admin': user.is_staff,
    }, status=status.HTTP_201_CREATED)