"""
Ejercicio 43: Sistema de Inventario Inteligente
Implementa con `Producto`, `Proveedor`, `Orden`, `Almacen` con predicción de stock.
"""
class Producto:
    def __init__(self, nombre, stock):
        self.nombre = nombre
        self.stock = stock

class Proveedor:
    def __init__(self, nombre):
        self.nombre = nombre

class Orden:
    def __init__(self, producto, cantidad):
        self.producto = producto
        self.cantidad = cantidad

class Almacen:
    def __init__(self):
        self.productos = {}

    def agregar_producto(self, producto):
        self.productos[producto.nombre] = producto

    def predecir_stock(self, nombre):
        if nombre in self.productos and self.productos[nombre].stock < 10:
            return f"Reponer pronto {nombre}"
        return f"Stock suficiente de {nombre}"

# Uso práctico
a = Almacen()
a.agregar_producto(Producto("Manzanas", 5))
print(a.predecir_stock("Manzanas"))
