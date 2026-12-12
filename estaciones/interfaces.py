from abc import ABC, abstractmethod

class IEstacionRepository(ABC):
    @abstractmethod
    def listar_todas(self): pass
    @abstractmethod
    def obtener_por_id(self, estacion_id): pass
    @abstractmethod
    def crear(self, datos: dict, usuario): pass
    @abstractmethod
    def eliminar(self, estacion): pass

class IUnidadRepository(ABC):
    @abstractmethod
    def listar_todas(self, solo_activas: bool = False): pass
    @abstractmethod
    def obtener_por_id(self, unidad_id): pass
    @abstractmethod
    def crear(self, datos: dict, usuario): pass
    @abstractmethod
    def eliminar(self, unidad): pass