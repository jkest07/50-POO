"""
Ejercicio 34: Escuela de Música
Crea `Estudiante`, `Profesor`, `Clase` con horarios, instrumentos y progreso académico.
"""
class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.clases = []

class Profesor:
    def __init__(self, nombre, instrumento):
        self.nombre = nombre
        self.instrumento = instrumento

class Clase:
    def __init__(self, estudiante, profesor, horario):
        self.estudiante = estudiante
        self.profesor = profesor
        self.horario = horario
        estudiante.clases.append(self)

# Uso práctico
e = Estudiante("María")
p = Profesor("Juan", "Guitarra")
c = Clase(e, p, "Lunes 10am")
print(f"{e.nombre} tiene clase de {p.instrumento} con {p.nombre}")
