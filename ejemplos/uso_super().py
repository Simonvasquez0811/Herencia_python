# uso_super.py

class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

    def mostrar(self):
        return f"Vehículo de marca {self.marca}"


class Automovil(Vehiculo):
    def __init__(self, marca, modelo):
        super().__init__(marca)  # Llamada al constructor de Vehiculo
        self.modelo = modelo

    def mostrar(self):
        return f"Automóvil {self.marca} modelo {self.modelo}"


# Ejemplo de uso
auto = Automovil("Mazda", "3")
print(auto.mostrar())
