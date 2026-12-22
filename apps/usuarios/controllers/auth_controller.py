from rest_framework import status
from rest_framework.decorators import api_view, permission_classes, throttle_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.throttling import AnonRateThrottle

from ..services.usuario_service import UsuarioService


class LoginRateThrottle(AnonRateThrottle):
    scope = 'login'


@api_view(['POST'])
@permission_classes([AllowAny])
@throttle_classes([LoginRateThrottle])
def login_view(request):
    resultado = UsuarioService().iniciar_sesion(
        request.data.get('username', ''),
        request.data.get('password', ''),
    )
    if resultado is None:
        return Response(
            {'error': 'Credenciales incorrectas'},
            status=status.HTTP_401_UNAUTHORIZED
        )
    return Response(resultado)


@api_view(['POST'])
@permission_classes([AllowAny])
def registro_view(request):
    try:
        resultado = UsuarioService().registrar(
            request.data.get('username', ''),
            request.data.get('email', ''),
            request.data.get('password', ''),
        )
    except ValueError as error:
        return Response({'error': str(error)}, status=status.HTTP_400_BAD_REQUEST)
    return Response(resultado, status=status.HTTP_201_CREATED)
