"""
Ejercicio 23: Juego de Cartas
Implementa `Carta`, `Baraja`, `Mano` para crear un juego básico de cartas con mezclar y repartir.
"""
import random

class Carta:
    def __init__(self, valor, palo):
        self.valor = valor
        self.palo = palo

    def __repr__(self):
        return f"{self.valor} de {self.palo}"

class Baraja:
    def __init__(self):
        valores = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        palos = ["Corazones", "Diamantes", "Tréboles", "Picas"]
        self.cartas = [Carta(v, p) for v in valores for p in palos]
        random.shuffle(self.cartas)

    def repartir(self, n):
        return [self.cartas.pop() for _ in range(n)]

class Mano:
    def __init__(self, cartas):
        self.cartas = cartas

# Uso práctico
baraja = Baraja()
mano = Mano(baraja.repartir(5))
print("Cartas en la mano:", mano.cartas)
