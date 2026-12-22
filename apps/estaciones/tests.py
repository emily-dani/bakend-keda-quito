from unittest.mock import Mock

from django.test import SimpleTestCase
from django.urls import reverse

from .services import EstacionService, UnidadService


class EndpointRouteTests(SimpleTestCase):
    def test_routes_keep_their_existing_paths(self):
        self.assertEqual(reverse('login'), '/api/usuarios/login/')
        self.assertEqual(reverse('registro'), '/api/usuarios/registro/')
        self.assertEqual(reverse('estaciones-list-create'), '/api/estaciones/')
        self.assertEqual(reverse('estaciones-detail', args=[4]), '/api/estaciones/4/')
        self.assertEqual(reverse('unidades-list-create'), '/api/unidades/')
        self.assertEqual(reverse('unidades-detail', args=[7]), '/api/unidades/7/')


class ServiceUpdateTests(SimpleTestCase):
    def test_actualizar_estacion_delega_en_repositorio(self):
        estacion = object()
        repository = Mock()
        repository.obtener_por_id.return_value = estacion
        repository.actualizar.return_value = estacion
        service = EstacionService(repository)
        datos = {'nombre': 'Centro'}

        result = service.actualizar_estacion(4, datos)

        self.assertIs(result, estacion)
        repository.actualizar.assert_called_once_with(estacion, datos)

    def test_actualizar_unidad_inexistente_lanza_error(self):
        repository = Mock()
        repository.obtener_por_id.return_value = None

        with self.assertRaisesMessage(LookupError, 'Unidad no encontrada.'):
            UnidadService(repository).actualizar_unidad(9, {'activa': False})

        repository.actualizar.assert_not_called()
