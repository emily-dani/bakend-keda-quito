from ..interfaces.estacion_repository import IEstacionRepository
from ..models import Estacion

class EstacionRepository(IEstacionRepository):
    def listar_todas(self):
        return Estacion.objects.all().order_by('orden')

    def obtener_por_id(self, estacion_id):
        return Estacion.objects.filter(id=estacion_id).first()

    def crear(self, datos: dict, usuario):
        return Estacion.objects.create(**datos)

    def actualizar(self, estacion, datos: dict):
        for campo, valor in datos.items():
            setattr(estacion, campo, valor)
        estacion.save()
        return estacion

    def eliminar(self, estacion):
        estacion.delete()
