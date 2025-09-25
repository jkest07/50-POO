"""
Ejercicio 10: Agenda de Contactos
Crea una clase `Contacto` y `Agenda` para gestionar una lista de contactos con búsqueda por nombre.
"""
class Contacto:
    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

class Agenda:
    def __init__(self):
        self.contactos = []

    def agregar(self, contacto):
        self.contactos.append(contacto)

    def buscar(self, nombre):
        for c in self.contactos:
            if c.nombre == nombre:
                return c
        return None

# Uso práctico
a = Agenda()
a.agregar(Contacto("Juan", "12345"))
a.agregar(Contacto("Ana", "67890"))
resultado = a.buscar("Ana")
print("Encontrado:", resultado.nombre, resultado.telefono if resultado else "No existe")
