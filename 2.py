"""
Ejercicio 2: Calculadora Simple
Diseña una clase `Calculadora` con métodos para sumar, restar, multiplicar y dividir.
Incluye validación para división por cero.
"""
class Calculadora:
    @staticmethod
    def sumar(a, b): return a + b
    @staticmethod
    def restar(a, b): return a - b
    @staticmethod
    def multiplicar(a, b): return a * b
    @staticmethod
    def dividir(a, b):
        if b == 0:
            raise ZeroDivisionError("No se puede dividir por cero")
        return a / b

# Uso práctico
print(Calculadora.sumar(5, 3))
print(Calculadora.dividir(10, 2))
