"""
Ejercicio 40: Red Social Avanzada
Extiende red social con `Grupo`, `Evento`, `Mensaje`, `Notificación` y sistema de privacidad.
"""
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

class Grupo:
    def __init__(self, nombre):
        self.nombre = nombre
        self.miembros = []

class Evento:
    def __init__(self, titulo, fecha):
        self.titulo = titulo
        self.fecha = fecha

class Mensaje:
    def __init__(self, remitente, texto):
        self.remitente = remitente
        self.texto = texto

class Notificacion:
    def __init__(self, contenido):
        self.contenido = contenido

# Uso práctico
u = Usuario("Laura")
g = Grupo("Python Devs")
g.miembros.append(u)
print(f"Grupo {g.nombre} con miembros:", [m.nombre for m in g.miembros])
