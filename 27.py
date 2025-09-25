"""
Ejercicio 27: Red Social Básica
Implementa `Usuario`, `Publicacion`, `Comentario` con sistema de likes y seguimiento.
"""
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre
        self.seguidos = []
        self.publicaciones = []

    def seguir(self, otro):
        self.seguidos.append(otro)

    def publicar(self, texto):
        pub = Publicacion(self, texto)
        self.publicaciones.append(pub)
        return pub

class Publicacion:
    def __init__(self, autor, texto):
        self.autor = autor
        self.texto = texto
        self.likes = 0
        self.comentarios = []

    def dar_like(self):
        self.likes += 1

    def comentar(self, comentario):
        self.comentarios.append(comentario)

class Comentario:
    def __init__(self, autor, texto):
        self.autor = autor
        self.texto = texto

# Uso práctico
u1 = Usuario("Ana")
u2 = Usuario("Luis")
p = u1.publicar("Hola mundo!")
p.dar_like()
p.comentar(Comentario(u2, "Bien dicho"))
print("Likes:", p.likes, "Comentarios:", [c.texto for c in p.comentarios])
