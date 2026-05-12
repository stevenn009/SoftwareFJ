class Reserva:

    def __init__(self, cliente, servicio):

        if cliente is None:
            raise ValueError("Cliente inválido")

        if servicio is None:
            raise ValueError("Servicio inválido")

        self.cliente = cliente
        self.servicio = servicio
        self.estado = "Pendiente"

    def confirmar(self):

        self.estado = "Confirmada"
        
    def cancelar(self):

        self.estado = "Cancelada"

    def mostrar(self):

        return (
            f"{self.cliente.nombre} | "
            f"{self.servicio.nombre} | "
            f"{self.estado}"
        )