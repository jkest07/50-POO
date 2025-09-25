"""
Ejercicio 19: Sistema de Archivos
Crea `ElementoSistema` base con `Archivo` y `Carpeta` que contenga otros elementos.
"""
class ElementoSistema:
    def __init__(self, nombre):
        self.nombre = nombre

class Archivo(ElementoSistema):
    def __init__(self, nombre, tamaño):
        super().__init__(nombre)
        self.tamaño = tamaño

class Carpeta(ElementoSistema):
    def __init__(self, nombre):
        super().__init__(nombre)
        self.elementos = []

    def agregar(self, elemento):
        self.elementos.append(elemento)

# Uso práctico
c = Carpeta("Documentos")
c.agregar(Archivo("cv.pdf", 120))
print([e.nombre for e in c.elementos])
