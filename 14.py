"""
Ejercicio 14: Dado de Juego
Diseña una clase `Dado` con número de caras, método `lanzar()` y estadísticas de lanzamientos.
"""
import random

class Dado:
    def __init__(self, caras=6):
        self.caras = caras
        self.historial = []

    def lanzar(self):
        resultado = random.randint(1, self.caras)
        self.historial.append(resultado)
        return resultado

    def estadisticas(self):
        return {i: self.historial.count(i) for i in range(1, self.caras+1)}

# Uso práctico
d = Dado()
for _ in range(5):
    print("Lanzamiento:", d.lanzar())
print("Estadísticas:", d.estadisticas())
