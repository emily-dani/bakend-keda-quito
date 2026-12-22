from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient

from .services import UsuarioService


class UsuarioServiceTests(TestCase):
    def test_login_normaliza_username_y_devuelve_tokens(self):
        class Repository:
            def autenticar(self, username, password):
                self.credentials = (username, password)
                return object()

        class TokenProvider:
            def generar_para(self, usuario):
                return {'token': 'access', 'refresh': 'refresh'}

        repository = Repository()
        result = UsuarioService(repository, TokenProvider()).iniciar_sesion(' ana ', 'clave')

        self.assertEqual(repository.credentials, ('ana', 'clave'))
        self.assertEqual(result, {'token': 'access', 'refresh': 'refresh'})

    def test_registro_normaliza_datos_y_devuelve_payload_de_tokens(self):
        class Repository:
            def existe_username(self, username):
                self.username = username
                return False

            def existe_email(self, email):
                self.email = email
                return False

            def crear(self, username, email, password):
                self.created = (username, email, password)
                return object()

        class TokenProvider:
            def generar_para(self, usuario):
                return {'token': 'access', 'refresh': 'refresh'}

        repository = Repository()
        result = UsuarioService(repository, TokenProvider()).registrar(
            ' ana ', ' ANA@EXAMPLE.COM ', 'Clave123'
        )

        self.assertEqual(repository.created, ('ana', 'ana@example.com', 'Clave123'))
        self.assertEqual(result, {'token': 'access', 'refresh': 'refresh'})

    def test_registro_rechaza_datos_obligatorios(self):
        with self.assertRaisesMessage(ValueError, 'Usuario, correo y contraseña obligatorios'):
            UsuarioService().registrar('', '', '')


class UsuarioEndpointContractTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    @patch('apps.usuarios.controllers.auth_controller.UsuarioService')
    def test_login_conserva_ruta_entrada_y_respuesta(self, service_class):
        service_class.return_value.iniciar_sesion.return_value = {
            'token': 'access',
            'refresh': 'refresh',
            'username': 'ana',
            'email': 'ana@example.com',
            'is_admin': False,
        }

        response = self.client.post(
            reverse('login'),
            {'username': 'ana', 'password': 'Clave123'},
            format='json',
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            set(response.data),
            {'token', 'refresh', 'username', 'email', 'is_admin'},
        )
        service_class.return_value.iniciar_sesion.assert_called_once_with('ana', 'Clave123')

    @patch('apps.usuarios.controllers.auth_controller.UsuarioService')
    def test_registro_conserva_campos_de_respuesta(self, service_class):
        service_class.return_value.registrar.return_value = {
            'token': 'access',
            'refresh': 'refresh',
            'username': 'ana',
            'email': 'ana@example.com',
            'is_admin': False,
        }

        response = self.client.post(
            reverse('registro'),
            {'username': 'ana', 'email': 'ana@example.com', 'password': 'Clave123'},
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            set(response.data),
            {'token', 'refresh', 'username', 'email', 'is_admin'},
        )

    @patch('apps.usuarios.controllers.auth_controller.UsuarioService')
    def test_login_invalido_conserva_respuesta_error(self, service_class):
        service_class.return_value.iniciar_sesion.return_value = None

        response = self.client.post(
            reverse('login'),
            {'username': 'ana', 'password': 'incorrecta'},
            format='json',
        )

        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.data, {'error': 'Credenciales incorrectas'})
