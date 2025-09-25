"""
Ejercicio 1: Mi Primera Mascota
Crea una clase `Mascota` con atributos nombre, especie, edad y método `presentarse()`.
Instancia 3 mascotas diferentes.
"""
class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def presentarse(self):
        return f"Hola, soy {self.nombre}, un {self.especie} de {self.edad} años."

# Uso práctico
m1 = Mascota("Luna", "gato", 3)
m2 = Mascota("Roco", "perro", 5)
m3 = Mascota("Nemo", "pez", 1)
for m in (m1, m2, m3):
    print(m.presentarse())
