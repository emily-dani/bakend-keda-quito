import re

from ..interfaces.token_provider import ITokenProvider
from ..interfaces.usuario_repository import IUsuarioRepository
from ..repositories.usuario_repository import DjangoUsuarioRepository
from .jwt_token_provider import JWTTokenProvider


def validar_password_segura(password: str, username: str = ""):
    if len(password) < 8:
        return "La contraseña debe tener al menos 8 caracteres."
    if password.isdigit():
        return "La contraseña no puede contener solo números."
    if not re.search(r"[A-Za-zÁÉÍÓÚáéíóúÑñ]", password):
        return "La contraseña debe incluir al menos una letra o palabra."
    if not re.search(r"\d", password):
        return "La contraseña debe incluir al menos un número."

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
    if username and password.lower() == username.lower():
        return "La contraseña no puede ser igual a tu nombre de usuario."
    return None


class UsuarioService:
    def __init__(
        self,
        repository: IUsuarioRepository = None,
        token_provider: ITokenProvider = None,
    ):
        self.repository = repository or DjangoUsuarioRepository()
        self.token_provider = token_provider or JWTTokenProvider()

    def iniciar_sesion(self, username: str, password: str):
        usuario = self.repository.autenticar(username.strip(), password)
        if usuario is None:
            return None
        return self.token_provider.generar_para(usuario)

    def registrar(self, username: str, email: str, password: str) -> dict:
        username = username.strip()
        email = email.strip().lower()
        if not username or not email or not password:
            raise ValueError('Usuario, correo y contraseña obligatorios')

        error_password = validar_password_segura(password, username)
        if error_password:
            raise ValueError(error_password)
        if self.repository.existe_username(username):
            raise ValueError(
                'Este nombre de usuario ya está ocupado. Por favor, regístrate con otro.'
            )
        if self.repository.existe_email(email):
            raise ValueError('Este correo electrónico ya está registrado.')

        usuario = self.repository.crear(username, email, password)
        return self.token_provider.generar_para(usuario)
