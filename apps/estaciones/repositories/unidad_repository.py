from ..interfaces.unidad_repository import IUnidadRepository
from ..models import Unidad


class UnidadRepository(IUnidadRepository):
    def listar_todas(self, solo_activas: bool = False):
        if solo_activas:
            return Unidad.objects.filter(activa=True)
        return Unidad.objects.all()

    def obtener_por_id(self, unidad_id):
        return Unidad.objects.filter(id=unidad_id).first()

    def crear(self, datos: dict, usuario):
        return Unidad.objects.create(**datos)

    def actualizar(self, unidad, datos: dict):
        for campo, valor in datos.items():
            setattr(unidad, campo, valor)
        unidad.save()
        return unidad

    def eliminar(self, unidad):
        unidad.delete()
