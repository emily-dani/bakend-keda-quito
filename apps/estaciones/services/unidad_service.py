from ..repositories.unidad_repository import UnidadRepository


class UnidadService:
    def __init__(self, repository=None):
        self.repository = repository or UnidadRepository()

    def obtener_unidades(self, es_admin: bool):
        return self.repository.listar_todas(solo_activas=not es_admin)

    def obtener_por_id(self, unidad_id):
        return self.repository.obtener_por_id(unidad_id)

    def registrar_unidad(self, datos: dict, usuario):
        return self.repository.crear(datos, usuario)

    def actualizar_unidad(self, unidad_id, datos: dict):
        unidad = self.obtener_por_id(unidad_id)
        if not unidad:
            raise LookupError("Unidad no encontrada.")
        return self.repository.actualizar(unidad, datos)

    def borrar_unidad(self, unidad_id, usuario):
        unidad = self.repository.obtener_por_id(unidad_id)
        if not unidad:
            raise LookupError("Unidad no encontrada.")
        self.repository.eliminar(unidad)
