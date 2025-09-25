"""
Ejercicio 22: Sistema de Usuarios
Crea `Usuario` base con `Administrador`, `Cliente`, `Moderador` cada uno con permisos diferentes.
"""
class Usuario:
    def __init__(self, nombre):
        self.nombre = nombre

    def permisos(self):
        return []

class Administrador(Usuario):
    def permisos(self):
        return ["crear", "eliminar", "modificar"]

class Cliente(Usuario):
    def permisos(self):
        return ["comprar", "comentar"]

class Moderador(Usuario):
    def permisos(self):
        return ["moderar", "bloquear"]

# Uso práctico
for u in (Administrador("Ana"), Cliente("Luis"), Moderador("Marta")):
    print(u.nombre, "→", u.permisos())
