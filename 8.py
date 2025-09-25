"""
Ejercicio 8: Producto de Tienda
Diseña una clase `Producto` con código, nombre, precio y stock. Incluye métodos para aplicar descuentos.
"""
class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def aplicar_descuento(self, porcentaje):
        if 0 <= porcentaje <= 100:
            self.precio *= (1 - porcentaje/100)

# Uso práctico
p = Producto("A1", "Camisa", 50, 10)
p.aplicar_descuento(20)
print(p.nombre, "precio final:", p.precio)
