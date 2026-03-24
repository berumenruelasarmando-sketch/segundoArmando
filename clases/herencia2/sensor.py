from clases.herencia1.DispositivoMecanico import DispositivoMecatronico

class Sensor(DispositivoMecatronico):
    def __init__(self, nombre, codigo, voltajeOperacion, estado, tipoSensor):
        super().__init__(nombre, codigo, voltajeOperacion, estado)
        self.tipoSensor = tipoSensor

    def leerDato(self):
        return "Lectura realizada: 25°C"

    def mostrarInformacion(self):
        base = super().mostrarInformacion()
        return f"{base}\nTipo de sensor: {self.tipoSensor}"

