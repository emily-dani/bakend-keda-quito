from .interfaces import IEstacionRepository, IUnidadRepository
from .models import Estacion, Unidad

class EstacionRepository(IEstacionRepository):
    def listar_todas(self):
        return Estacion.objects.all().order_by('orden')

    def obtener_por_id(self, estacion_id):
        return Estacion.objects.filter(id=estacion_id).first()

    def crear(self, datos: dict, usuario):
        return Estacion.objects.create(**datos, creado_por=usuario)

    def eliminar(self, estacion):
        estacion.delete()

class UnidadRepository(IUnidadRepository):
    def listar_todas(self, solo_activas: bool = False):
        if solo_activas:
            return Unidad.objects.filter(activa=True)
        return Unidad.objects.all()

    def obtener_por_id(self, unidad_id):
        return Unidad.objects.filter(id=unidad_id).first()

    def crear(self, datos: dict, usuario):
        return Unidad.objects.create(**datos, creado_por=usuario)

    def eliminar(self, unidad):
        unidad.delete()