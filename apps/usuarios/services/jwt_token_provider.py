from rest_framework_simplejwt.tokens import RefreshToken

from ..interfaces.token_provider import ITokenProvider


class JWTTokenProvider(ITokenProvider):
    def generar_para(self, usuario) -> dict:
        refresh = RefreshToken.for_user(usuario)
        return {
            'token': str(refresh.access_token),
            'refresh': str(refresh),
            'username': usuario.username,
            'email': usuario.email,
            'is_admin': usuario.is_staff,
        }
