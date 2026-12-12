from .repositories import EstacionRepository, UnidadRepository

class EstacionService:
    def __init__(self, repository=None):
        self.repository = repository or EstacionRepository()

    def obtener_estaciones(self):
        return self.repository.listar_todas()

    def registrar_estacion(self, datos: dict, usuario):
        if datos.get('orden', 0) <= 0:
            raise ValueError("El orden de la parada debe ser mayor a 0.")
        return self.repository.crear(datos, usuario)

    def borrar_estacion(self, estacion_id, usuario):
        estacion = self.repository.obtener_por_id(estacion_id)
        if not estacion:
            raise LookupError("Estación no encontrada.")
        if estacion.creado_por and estacion.creado_por != usuario and not usuario.is_superuser:
            raise PermissionError("Solo el dueño puede eliminar esta estación.")
        self.repository.eliminar(estacion)

class UnidadService:
    def __init__(self, repository=None):
        self.repository = repository or UnidadRepository()

    def obtener_unidades(self, es_admin: bool):
        return self.repository.listar_todas(solo_activas=not es_admin)

    def registrar_unidad(self, datos: dict, usuario):
        return self.repository.crear(datos, usuario)

    def borrar_unidad(self, unidad_id, usuario):
        unidad = self.repository.obtener_por_id(unidad_id)
        if not unidad:
            raise LookupError("Unidad no encontrada.")
        if unidad.creado_por and unidad.creado_por != usuario and not usuario.is_superuser:
            raise PermissionError("Solo el dueño puede eliminar esta unidad.")
        self.repository.eliminar(unidad)