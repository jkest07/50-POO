"""
Ejercicio 33: Sistema de Pedidos
Implementa `Cliente`, `Pedido`, `DetallePedido` con estados y seguimiento de órdenes.
"""
class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre

class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self.detalles = []
        self.estado = "Pendiente"

    def agregar_detalle(self, detalle):
        self.detalles.append(detalle)

    def cambiar_estado(self, nuevo_estado):
        self.estado = nuevo_estado

class DetallePedido:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

# Uso práctico
c = Cliente("Carlos")
p = Pedido(c)
p.agregar_detalle(DetallePedido("Laptop", 1))
p.cambiar_estado("Enviado")
print(f"Pedido de {c.nombre}: {p.estado}")
