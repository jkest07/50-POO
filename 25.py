"""
Ejercicio 25: Inventario de Tienda
Crea sistema con `Categoria`, `Producto`, `Inventario` con búsquedas y reportes de stock.
"""
class Categoria:
    def __init__(self, nombre):
        self.nombre = nombre

class Producto:
    def __init__(self, nombre, categoria, stock):
        self.nombre = nombre
        self.categoria = categoria
        self.stock = stock

class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def buscar(self, nombre):
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def reporte_stock(self):
        return [(p.nombre, p.stock) for p in self.productos]

# Uso práctico
inv = Inventario()
inv.agregar_producto(Producto("Manzana", Categoria("Frutas"), 50))
inv.agregar_producto(Producto("Pan", Categoria("Panadería"), 30))
print(inv.reporte_stock())
