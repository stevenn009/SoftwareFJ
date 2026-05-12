from abc import ABC, abstractmethod


class Servicio(ABC):

    def __init__(self, nombre, costo):

        self.nombre = nombre
        self.costo = costo

    @abstractmethod
    def calcular_costo(self):
        pass


class ReservaSala(Servicio):

    def __init__(self, nombre, costo, horas):

        super().__init__(nombre, costo)
        self.horas = horas

    def calcular_costo(self):

        return self.costo * self.horas


class AlquilerEquipo(Servicio):

    def __init__(self, nombre, costo, horas):

        super().__init__(nombre, costo)
        self.horas = horas

    def calcular_costo(self):

        return self.costo * self.horas
    
class AsesoriaEspecializado(Servicio):

    def __init__(self, nombre, costo, horas):

        super().__init__(nombre, costo)
        self.horas = horas

    def calcular_costo(self):

        return self.costo * self.horas