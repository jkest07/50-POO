"""
Ejercicio 28: Biblioteca Digital
Crea `Libro`, `Usuario`, `Prestamo` con fechas de vencimiento y multas.
"""
import datetime

class Libro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.disponible = True

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Prestamo:
    def __init__(self, libro, usuario, dias=7):
        self.libro = libro
        self.usuario = usuario
        self.fecha_vencimiento = datetime.date.today() + datetime.timedelta(days=dias)
        libro.disponible = False

    def calcular_multa(self):
        hoy = datetime.date.today()
        if hoy > self.fecha_vencimiento:
            return (hoy - self.fecha_vencimiento).days * 2  # $2 por día
        return 0

# Uso práctico
l = Libro("Cien años de soledad")
u = Usuario("Marta")
p = Prestamo(l, u, 3)
print("Multa:", p.calcular_multa())
