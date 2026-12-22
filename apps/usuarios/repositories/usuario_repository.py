from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from ..interfaces.usuario_repository import IUsuarioRepository


class DjangoUsuarioRepository(IUsuarioRepository):
    def autenticar(self, username: str, password: str):
        return authenticate(username=username, password=password)

    def existe_username(self, username: str) -> bool:
        return User.objects.filter(username__iexact=username).exists()

    def existe_email(self, email: str) -> bool:
        return User.objects.filter(email__iexact=email).exists()

    def crear(self, username: str, email: str, password: str):
        return User.objects.create_user(username=username, email=email, password=password)
