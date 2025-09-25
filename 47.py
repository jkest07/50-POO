"""
Ejercicio 47: Sistema de Logística
Desarrolla `Paquete`, `Vehiculo`, `Ruta`, `Almacen` con optimización de entregas.
"""
class Paquete:
    def __init__(self, id, destino):
        self.id = id
        self.destino = destino

class Vehiculo:
    def __init__(self, placa):
        self.placa = placa
        self.paquetes = []

    def cargar(self, paquete):
        self.paquetes.append(paquete)

class Ruta:
    def __init__(self, origen, destino):
        self.origen = origen
        self.destino = destino

class Almacen:
    def __init__(self):
        self.paquetes = []

# Uso práctico
p = Paquete(1, "Bogotá")
v = Vehiculo("ABC123")
v.cargar(p)
print(f"Vehículo {v.placa} lleva {len(v.paquetes)} paquetes")
