class DispositivoMecatronico(object):
    def __init__(self, nombre, codigo, voltajeOperacion, estado):
        self.nombre = nombre
        self.codigo = codigo
        self.voltajeOperacion = voltajeOperacion
        self.estado = estado

    def encender(self):
        self.estado = "Activo"

    def apagar(self):
        self.estado = "Inactivo"

    def mostrarInformacion(self):
        return (f"Dispositivo: {self.nombre}\n"
                f"Código: {self.codigo}\n"
                f"Voltaje de operación: {self.voltajeOperacion}V\n"
                f"Estado: {self.estado}")
        
