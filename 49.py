"""
Ejercicio 49: Sistema de Inteligencia Artificial
Implementa `Neurona`, `Red`, `Entrenamiento`, `Prediccion` para ML básico.
"""
import random

class Neurona:
    def __init__(self, pesos):
        self.pesos = pesos

    def activar(self, entradas):
        return sum(p*e for p, e in zip(self.pesos, entradas))

class Red:
    def __init__(self, neuronas):
        self.neuronas = neuronas

    def predecir(self, entradas):
        return [n.activar(entradas) for n in self.neuronas]

# Uso práctico
n1 = Neurona([0.5, -0.2])
red = Red([n1])
print("Predicción:", red.predecir([1, 2]))
