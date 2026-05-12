class Cliente:

    def __init__(self, nombre, correo, telefono):

        self.__nombre = nombre
        self.__correo = correo
        self.__telefono = telefono

        self.validar()

    # =========================
    # VALIDACIONES
    # =========================
    def validar(self):

        if self.__nombre == "":
            raise ValueError("Nombre vacío")

        if "@" not in self.__correo:
            raise ValueError("Correo inválido")

        if not self.__telefono.isdigit():
            raise ValueError("Teléfono inválido")

    # =========================
    # GETTERS
    # =========================
    @property
    def nombre(self):
        return self.__nombre

    @property
    def correo(self):
        return self.__correo

    @property
    def telefono(self):
        return self.__telefono

    # =========================
    # MOSTRAR
    # =========================
    def mostrar(self):

        return f"{self.__nombre} - {self.__correo} - {self.__telefono}"