"""
Ejercicio 46: Plataforma de Freelancing
Implementa `Freelancer`, `Cliente`, `Proyecto`, `Propuesta` con sistema de calificaciones.
"""
class Freelancer:
    def __init__(self, nombre):
        self.nombre = nombre
        self.calificaciones = []

    def calificar(self, puntaje):
        self.calificaciones.append(puntaje)

    def promedio(self):
        return sum(self.calificaciones) / len(self.calificaciones) if self.calificaciones else 0

class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre

class Proyecto:
    def __init__(self, titulo, cliente):
        self.titulo = titulo
        self.cliente = cliente

class Propuesta:
    def __init__(self, freelancer, proyecto, precio):
        self.freelancer = freelancer
        self.proyecto = proyecto
        self.precio = precio

# Uso práctico
f = Freelancer("Ana")
f.calificar(5)
f.calificar(4)
print("Promedio de calificaciones:", f.promedio())
