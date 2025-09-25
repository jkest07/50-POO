"""
Ejercicio 12: Libro de Biblioteca
Crea una clase `Libro` con título, autor, ISBN y estado (disponible/prestado).
Incluye métodos para prestar y devolver.
"""
class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            return f"El libro '{self.titulo}' ha sido prestado."
        return f"El libro '{self.titulo}' no está disponible."

    def devolver(self):
        self.disponible = True
        return f"El libro '{self.titulo}' ha sido devuelto."

# Uso práctico
libro = Libro("1984", "George Orwell", "12345")
print(libro.prestar())
print(libro.devolver())
