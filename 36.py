"""
Ejercicio 36: E-commerce Completo
Sistema integral con `Usuario`, `Producto`, `Carrito`, `Orden`, `Pago` con múltiples métodos de pago.
"""
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

class Carrito:
    def __init__(self):
        self.items = []

    def agregar(self, producto, cantidad):
        self.items.append((producto, cantidad))

class Orden:
    def __init__(self, usuario, carrito):
        self.usuario = usuario
        self.carrito = carrito
        self.pagado = False

    def total(self):
        return sum(p.precio * c for p, c in self.carrito.items)

class Pago:
    def procesar(self, metodo, orden):
        if metodo in ["tarjeta", "paypal", "efectivo"]:
            orden.pagado = True
            return f"Pago con {metodo} realizado."
        return "Método no válido."

# Uso práctico
u = Usuario("Ana")
p = Producto("Celular", 500)
c = Carrito()
c.agregar(p, 2)
o = Orden(u, c)
print("Total orden:", o.total())
print(Pago().procesar("tarjeta", o))
