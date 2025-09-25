"""
Ejercicio 13: Temperatura Convertidor
Implementa una clase `Temperatura` que convierta entre Celsius, Fahrenheit y Kelvin.
"""
class Temperatura:
    def __init__(self, celsius):
        self.celsius = celsius

    def a_fahrenheit(self):
        return (self.celsius * 9/5) + 32

    def a_kelvin(self):
        return self.celsius + 273.15

    @staticmethod
    def desde_fahrenheit(f):
        return Temperatura((f - 32) * 5/9)

    @staticmethod
    def desde_kelvin(k):
        return Temperatura(k - 273.15)

# Uso práctico
t = Temperatura(25)
print("Fahrenheit:", t.a_fahrenheit(), "Kelvin:", t.a_kelvin())
