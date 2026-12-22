from abc import ABC, abstractmethod


class IUnidadRepository(ABC):
    @abstractmethod
    def listar_todas(self, solo_activas: bool = False): pass

    @abstractmethod
    def obtener_por_id(self, unidad_id): pass

    @abstractmethod
    def crear(self, datos: dict, usuario): pass

    @abstractmethod
    def actualizar(self, unidad, datos: dict): pass

    @abstractmethod
    def eliminar(self, unidad): pass
