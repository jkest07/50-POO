"""
Ejercicio 5: Estudiante y Calificaciones
Desarrolla una clase `Estudiante` que maneje nombre, edad y una lista de calificaciones con método para calcular promedio.
"""
class Estudiante:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.calificaciones = []

    def agregar_calificacion(self, nota):
        self.calificaciones.append(nota)

    def promedio(self):
        if not self.calificaciones:
            return 0
        return sum(self.calificaciones) / len(self.calificaciones)

# Uso práctico
e = Estudiante("Marta", 20)
e.agregar_calificacion(8.5)
e.agregar_calificacion(7.0)
print("Promedio:", e.promedio())
