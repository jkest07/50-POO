"""
Ejercicio 11: Reloj Digital
Desarrolla una clase `Reloj` que maneje horas, minutos y segundos
con métodos para avanzar el tiempo y mostrar en formato 24h.
"""
class Reloj:
    def __init__(self, horas=0, minutos=0, segundos=0):
        self.horas = horas % 24
        self.minutos = minutos % 60
        self.segundos = segundos % 60

    def avanzar(self):
        self.segundos += 1
        if self.segundos == 60:
            self.segundos = 0
            self.minutos += 1
        if self.minutos == 60:
            self.minutos = 0
            self.horas = (self.horas + 1) % 24

    def mostrar(self):
        return f"{self.horas:02}:{self.minutos:02}:{self.segundos:02}"

# Uso práctico
r = Reloj(23, 59, 58)
print(r.mostrar())
r.avanzar()
r.avanzar()
print(r.mostrar())
