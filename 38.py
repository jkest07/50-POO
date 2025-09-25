"""
Ejercicio 38: Plataforma de Cursos Online
Crea `Curso`, `Modulo`, `Leccion`, `Estudiante` con progreso y certificaciones.
"""
class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cursos = []

class Curso:
    def __init__(self, titulo):
        self.titulo = titulo
        self.modulos = []

class Modulo:
    def __init__(self, titulo):
        self.titulo = titulo
        self.lecciones = []

class Leccion:
    def __init__(self, titulo, contenido):
        self.titulo = titulo
        self.contenido = contenido

# Uso práctico
curso = Curso("Python Básico")
m = Modulo("Introducción")
curso.modulos.append(m)
m.lecciones.append(Leccion("Hola Mundo", "print('Hola Mundo')"))
print(f"Curso {curso.titulo}, Módulos:", [mod.titulo for mod in curso.modulos])
