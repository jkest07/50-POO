"""
Ejercicio 20: Instrumentos Musicales
Implementa `Instrumento` base con `Guitarra`, `Piano`, `Batería` cada uno con método `tocar()`.
"""
class Instrumento:
    def tocar(self): pass

class Guitarra(Instrumento):
    def tocar(self): return "Sonando guitarra 🎸"

class Piano(Instrumento):
    def tocar(self): return "Sonando piano 🎹"

class Bateria(Instrumento):
    def tocar(self): return "Sonando batería 🥁"

# Uso práctico
for inst in (Guitarra(), Piano(), Bateria()):
    print(inst.tocar())
