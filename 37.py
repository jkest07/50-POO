"""
Ejercicio 37: Sistema de Gestión Hotelera
Implementa `Hotel`, `Habitacion`, `Reserva`, `Huesped` con disponibilidad y facturación.
"""
class Huesped:
    def __init__(self, nombre):
        self.nombre = nombre

class Habitacion:
    def __init__(self, numero, precio):
        self.numero = numero
        self.precio = precio
        self.ocupada = False

class Reserva:
    def __init__(self, huesped, habitacion, noches):
        self.huesped = huesped
        self.habitacion = habitacion
        self.noches = noches
        habitacion.ocupada = True

    def total(self):
        return self.noches * self.habitacion.precio

# Uso práctico
h = Huesped("Carlos")
hab = Habitacion(101, 80)
res = Reserva(h, hab, 3)
print(f"Total reserva: ${res.total()}")
