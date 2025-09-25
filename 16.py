"""
Ejercicio 16: Vehículo con Herencia
Crea clase base `Vehiculo` y clases hijas `Carro`, `Motocicleta`, `Bicicleta` con características específicas.
"""
class Vehiculo:
    def __init__(self, marca):
        self.marca = marca

    def mover(self):
        return "El vehículo se mueve"

class Carro(Vehiculo):
    def mover(self):
        return f"El carro {self.marca} está conduciendo"

class Motocicleta(Vehiculo):
    def mover(self):
        return f"La moto {self.marca} está rodando"

class Bicicleta(Vehiculo):
    def mover(self):
        return f"La bicicleta {self.marca} está pedaleando"

# Uso práctico
for v in (Carro("Toyota"), Motocicleta("Yamaha"), Bicicleta("Trek")):
    print(v.mover())
