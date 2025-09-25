"""
Ejercicio 29: Sistema de Reservas
Desarrolla `Recurso`, `Reserva`, `Usuario` para reservar salas, equipos o servicios.
"""
import datetime

class Recurso:
    def __init__(self, nombre):
        self.nombre = nombre

class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Reserva:
    def __init__(self, recurso, usuario, fecha):
        self.recurso = recurso
        self.usuario = usuario
        self.fecha = fecha

# Uso práctico
r = Recurso("Sala de reuniones")
u = Usuario("Carlos")
reserva = Reserva(r, u, datetime.date.today())
print(f"{u.nombre} reservó {r.nombre} en {reserva.fecha}")
