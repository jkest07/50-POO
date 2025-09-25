"""
Ejercicio 15: Semáforo de Tráfico
Crea una clase `Semaforo` que cambie entre estados (rojo, amarillo, verde) con tiempos específicos.
"""
class Semaforo:
    estados = ["Rojo", "Verde", "Amarillo"]

    def __init__(self):
        self.estado_actual = 0  # empieza en Rojo

    def cambiar(self):
        self.estado_actual = (self.estado_actual + 1) % len(Semaforo.estados)

    def mostrar(self):
        return Semaforo.estados[self.estado_actual]

# Uso práctico
s = Semaforo()
print(s.mostrar())
s.cambiar()
print(s.mostrar())
