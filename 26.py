"""
Ejercicio 26: Sistema de Calificaciones
Desarrolla `Materia`, `Estudiante`, `Calificacion` con cálculo de promedios ponderados.
"""
class Calificacion:
    def __init__(self, materia, nota, peso):
        self.materia = materia
        self.nota = nota
        self.peso = peso

class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.calificaciones = []

    def agregar_calificacion(self, calificacion):
        self.calificaciones.append(calificacion)

    def promedio(self):
        total = sum(c.nota * c.peso for c in self.calificaciones)
        pesos = sum(c.peso for c in self.calificaciones)
        return total / pesos if pesos else 0

# Uso práctico
e = Estudiante("Ana")
e.agregar_calificacion(Calificacion("Matemáticas", 4.5, 0.4))
e.agregar_calificacion(Calificacion("Historia", 3.8, 0.6))
print("Promedio ponderado:", e.promedio())
