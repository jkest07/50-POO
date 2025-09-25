"""
Ejercicio 18: Formas Geométricas
Diseña jerarquía: `Forma` -> `Poligono` -> (`Triangulo`, `Cuadrado`, `Pentagono`) con área y perímetro.
"""
import math

class Forma:
    def area(self): pass
    def perimetro(self): pass

class Poligono(Forma):
    def __init__(self, lados):
        self.lados = lados

class Triangulo(Poligono):
    def __init__(self, base, altura):
        super().__init__(3)
        self.base = base
        self.altura = altura

    def area(self): return (self.base * self.altura) / 2
    def perimetro(self): return self.base * 3

class Cuadrado(Poligono):
    def __init__(self, lado):
        super().__init__(4)
        self.lado = lado

    def area(self): return self.lado**2
    def perimetro(self): return self.lado * 4

class Pentagono(Poligono):
    def __init__(self, lado):
        super().__init__(5)
        self.lado = lado

    def area(self): return (5 * self.lado**2) / (4 * math.tan(math.pi/5))
    def perimetro(self): return self.lado * 5

# Uso práctico
print("Área cuadrado:", Cuadrado(4).area())
