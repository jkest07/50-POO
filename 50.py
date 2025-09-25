"""
Ejercicio 50: Metaverso Virtual
Desarrolla `Avatar`, `Mundo`, `Objeto`, `Interaccion` con física y economía virtual.
"""
class Avatar:
    def __init__(self, nombre, dinero=100):
        self.nombre = nombre
        self.dinero = dinero
        self.inventario = []

class Mundo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.objetos = []

class Objeto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Interaccion:
    def comprar(self, avatar, objeto):
        if avatar.dinero >= objeto.precio:
            avatar.dinero -= objeto.precio
            avatar.inventario.append(objeto)
            return f"{avatar.nombre} compró {objeto.nombre}"
        return "Fondos insuficientes."

# Uso práctico
a = Avatar("Player1")
o = Objeto("Espada", 50)
print(Interaccion().comprar(a, o))
print("Dinero restante:", a.dinero)
