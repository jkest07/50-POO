"""
Ejercicio 44: Simulador de Bolsa de Valores
Desarrolla `Accion`, `Portafolio`, `Transaccion`, `Mercado` con fluctuaciones de precios.
"""
import random

class Accion:
    def __init__(self, simbolo, precio):
        self.simbolo = simbolo
        self.precio = precio

    def actualizar_precio(self):
        self.precio *= random.uniform(0.95, 1.05)

class Portafolio:
    def __init__(self):
        self.inversiones = {}

    def comprar(self, accion, cantidad):
        self.inversiones[accion.simbolo] = self.inversiones.get(accion.simbolo, 0) + cantidad

class Mercado:
    def __init__(self, acciones):
        self.acciones = acciones

    def mover(self):
        for a in self.acciones:
            a.actualizar_precio()

# Uso práctico
a1 = Accion("AAPL", 150)
m = Mercado([a1])
m.mover()
print("Nuevo precio AAPL:", a1.precio)
