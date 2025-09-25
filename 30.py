"""
Ejercicio 30: Juego RPG Básico
Implementa `Personaje`, `Habilidad`, `Item` con sistema de combate y experiencia.
"""
class Habilidad:
    def __init__(self, nombre, poder):
        self.nombre = nombre
        self.poder = poder

class Item:
    def __init__(self, nombre, efecto):
        self.nombre = nombre
        self.efecto = efecto

class Personaje:
    def __init__(self, nombre, vida=100, ataque=10):
        self.nombre = nombre
        self.vida = vida
        self.ataque = ataque
        self.experiencia = 0

    def usar_habilidad(self, habilidad, enemigo):
        enemigo.vida -= habilidad.poder
        self.experiencia += 10
        return f"{self.nombre} usa {habilidad.nombre} contra {enemigo.nombre} causando {habilidad.poder} de daño."

    def usar_item(self, item):
        self.vida += item.efecto
        return f"{self.nombre} usa {item.nombre} y recupera {item.efecto} de vida."

    def atacar(self, enemigo):
        enemigo.vida -= self.ataque
        self.experiencia += 5
        return f"{self.nombre} ataca a {enemigo.nombre} causando {self.ataque} de daño."

# Uso práctico
p1 = Personaje("Guerrero")
p2 = Personaje("Mago", vida=80, ataque=15)

espada = Habilidad("Espadazo", 20)
pocion = Item("Poción", 15)

print(p1.usar_habilidad(espada, p2))
print(p2.usar_item(pocion))
print(p1.atacar(p2))
print("Vida de Mago:", p2.vida, "| XP Guerrero:", p1.experiencia)
