"""
Ejercicio 6: Rectángulo Geométrico
Implementa una clase `Rectangulo` con ancho y alto, métodos para calcular área, perímetro y verificar si es cuadrado.
"""
class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

    def perimetro(self):
        return 2 * (self.ancho + self.alto)

    def es_cuadrado(self):
        return self.ancho == self.alto

# Uso práctico
r = Rectangulo(4, 4)
print("Área:", r.area(), "Perímetro:", r.perimetro(), "Es cuadrado:", r.es_cuadrado())
