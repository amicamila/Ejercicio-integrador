from abc import ABC, abstractmethod

class Usuario(ABC):
    def __init__(self, nombre):
        self._nombre = nombre

    @abstractmethod
    def descripcion(self):
        pass