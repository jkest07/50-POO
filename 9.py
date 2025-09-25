"""
Ejercicio 9: Círculo Matemático
Implementa una clase `Circulo` con radio, métodos para área, circunferencia y comparar con otro círculo.
"""
import math

class Circulo:
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return math.pi * self.radio**2

    def circunferencia(self):
        return 2 * math.pi * self.radio

    def comparar(self, otro):
        return self.radio > otro.radio

# Uso práctico
c1 = Circulo(5)
c2 = Circulo(3)
print("Área c1:", c1.area(), "c1 > c2:", c1.comparar(c2))
