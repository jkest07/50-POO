"""
Ejercicio 42: Plataforma de Streaming
Crea `Usuario`, `Contenido`, `Playlist`, `Suscripcion` con estadísticas.
"""
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.playlists = []

class Contenido:
    def __init__(self, titulo, categoria):
        self.titulo = titulo
        self.categoria = categoria

class Playlist:
    def __init__(self, nombre):
        self.nombre = nombre
        self.contenidos = []

    def agregar(self, contenido):
        self.contenidos.append(contenido)

class Suscripcion:
    def __init__(self, usuario, tipo="Básica"):
        self.usuario = usuario
        self.tipo = tipo

# Uso práctico
u = Usuario("Ana")
p = Playlist("Favoritos")
p.agregar(Contenido("Película A", "Acción"))
u.playlists.append(p)
print(f"Usuario {u.nombre} tiene playlist {p.nombre} con:", [c.titulo for c in p.contenidos])
