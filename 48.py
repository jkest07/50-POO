"""
Ejercicio 48: Simulador de Ecosistema
Crea `Animal`, `Planta`, `Ambiente`, `CadenaAlimenticia` con interacciones complejas.
"""
class Animal:
    def __init__(self, nombre, dieta):
        self.nombre = nombre
        self.dieta = dieta

class Planta:
    def __init__(self, especie):
        self.especie = especie

class Ambiente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.animales = []
        self.plantas = []

class CadenaAlimenticia:
    def __init__(self):
        self.relaciones = {}

    def agregar_relacion(self, depredador, presa):
        self.relaciones[depredador] = presa

# Uso práctico
lobo = Animal("Lobo", "Carnívoro")
conejo = Animal("Conejo", "Herbívoro")
planta = Planta("Zanahoria")
bosque = Ambiente("Bosque")
bosque.animales.extend([lobo, conejo])
bosque.plantas.append(planta)
print("Animales en el bosque:", [a.nombre for a in bosque.animales])
