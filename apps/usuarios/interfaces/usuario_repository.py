from abc import ABC, abstractmethod


class IUsuarioRepository(ABC):
    @abstractmethod
    def autenticar(self, username: str, password: str):
        pass

    @abstractmethod
    def existe_username(self, username: str) -> bool:
        pass

    @abstractmethod
    def existe_email(self, email: str) -> bool:
        pass

    @abstractmethod
    def crear(self, username: str, email: str, password: str):
        pass
