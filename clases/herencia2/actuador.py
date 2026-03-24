from clases.herencia1.DispositivoMecanico import DispositivoMecatronico

class Actuador(DispositivoMecatronico):
    def __init__(self, nombre, codigo, voltajeOperacion, estado, tipoActuador):
        super().__init__(nombre, codigo, voltajeOperacion, estado)
        self.tipoActuador = tipoActuador

    def ejecutarAccion(self):
        return "El actuador está ejecutando una acción"

    def mostrarInformacion(self):
        base = super().mostrarInformacion()
        return f"{base}\nTipo de actuador: {self.tipoActuador}"

