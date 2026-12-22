from ..repositories.estacion_repository import EstacionRepository

class EstacionService:
    def __init__(self, repository=None):
        self.repository = repository or EstacionRepository()

    def obtener_estaciones(self):
        return self.repository.listar_todas()

    def obtener_por_id(self, estacion_id):
        return self.repository.obtener_por_id(estacion_id)

    def registrar_estacion(self, datos: dict, usuario):
        if datos.get('orden', 0) <= 0:
            raise ValueError("El orden de la parada debe ser mayor a 0.")
        return self.repository.crear(datos, usuario)

    def actualizar_estacion(self, estacion_id, datos: dict):
        estacion = self.obtener_por_id(estacion_id)
        if not estacion:
            raise LookupError("Estación no encontrada.")
        return self.repository.actualizar(estacion, datos)

    def borrar_estacion(self, estacion_id, usuario):
        estacion = self.repository.obtener_por_id(estacion_id)
        if not estacion:
            raise LookupError("Estación no encontrada.")
        self.repository.eliminar(estacion)