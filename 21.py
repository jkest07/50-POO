"""
Ejercicio 21: Carrito de Compras
Desarrolla `CarritoCompras` que maneje `ProductoCarrito` con cantidad, descuentos y cálculo total.
"""
class ProductoCarrito:
    def __init__(self, nombre, precio, cantidad=1):
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def subtotal(self):
        return self.precio * self.cantidad

class CarritoCompras:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def calcular_total(self, descuento=0):
        total = sum(p.subtotal() for p in self.productos)
        return total * (1 - descuento)

# Uso práctico
c = CarritoCompras()
c.agregar_producto(ProductoCarrito("Pan", 2, 3))
c.agregar_producto(ProductoCarrito("Leche", 1.5, 2))
print("Total con 10% descuento:", c.calcular_total(0.1))
