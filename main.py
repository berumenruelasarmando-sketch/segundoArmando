from clases.herencia2.sensor import Sensor
from clases.herencia2.actuador import Actuador

def main():
    sensor = Sensor("Sensor de temperatura", "D001", 5, "Activo", "Temperatura")
    print(sensor.mostrarInformacion())
    print(sensor.leerDato())
    print()

    actuador =Actuador("Motor eléctrico", "D002", 24, "Activo", "Motor")
    print(actuador.mostrarInformacion())
    print(actuador.ejecutarAccion())

if __name__ =="__main__":
    main()

