# animales.py

class Animal:
    def hablar(self):
        return "El animal hace un sonido"


class Perro(Animal):
    def hablar(self):
        return "Guau guau"


class Gato(Animal):
    def hablar(self):
        return "Miau"


# Ejemplo de polimorfismo
animales = [Perro(), Gato(), Animal()]
for animal in animales:
    print(animal.hablar())
