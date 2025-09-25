# vehiculo_automovil.py

class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def describir(self):
        return f"Vehículo {self.marca} {self.modelo}"

    def encender(self):
        return "El vehículo está encendido"

    def apagar(self):
        return "El vehículo está apagado"


class Automovil(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)  # super() invoca al constructor de Vehiculo
        self.puertas = puertas

    def describir(self):
        return f"Automóvil {self.marca} {self.modelo}, {self.puertas} puertas"

    def tocar_bocina(self):
        return "¡Beep beep!"


# Ejemplo de uso
auto = Automovil("Toyota", "Corolla", 4)
print(auto.describir())
print(auto.encender())
print(auto.tocar_bocina())
