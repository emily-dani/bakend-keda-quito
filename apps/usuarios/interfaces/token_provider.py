from abc import ABC, abstractmethod


class ITokenProvider(ABC):
    @abstractmethod
    def generar_para(self, usuario) -> dict:
        pass
