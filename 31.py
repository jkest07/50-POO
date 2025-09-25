"""
Ejercicio 31: Sistema de Transporte
Crea `Vehiculo`, `Ruta`, `Pasajero` para simular sistema de transporte público con horarios.
"""
class Vehiculo:
    def __init__(self, tipo, capacidad):
        self.tipo = tipo
        self.capacidad = capacidad
        self.pasajeros = []

    def abordar(self, pasajero):
        if len(self.pasajeros) < self.capacidad:
            self.pasajeros.append(pasajero)
            return f"{pasajero.nombre} abordó el {self.tipo}."
        return "No hay espacio disponible."

class Ruta:
    def __init__(self, origen, destino, horario):
        self.origen = origen
        self.destino = destino
        self.horario = horario

class Pasajero:
    def __init__(self, nombre):
        self.nombre = nombre

# Uso práctico
bus = Vehiculo("Bus", 2)
ruta = Ruta("Centro", "Universidad", "8:00")
p1, p2, p3 = Pasajero("Ana"), Pasajero("Luis"), Pasajero("Sofía")
print(bus.abordar(p1))
print(bus.abordar(p2))
print(bus.abordar(p3))
