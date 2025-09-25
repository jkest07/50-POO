"""
Ejercicio 39: Sistema de Gestión de Proyectos
Desarrolla `Proyecto`, `Tarea`, `Empleado`, `Equipo` con dependencias y cronogramas.
"""
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

class Tarea:
    def __init__(self, descripcion, responsable):
        self.descripcion = descripcion
        self.responsable = responsable
        self.completada = False

    def marcar_completada(self):
        self.completada = True

class Proyecto:
    def __init__(self, nombre):
        self.nombre = nombre
        self.tareas = []

    def agregar_tarea(self, tarea):
        self.tareas.append(tarea)

# Uso práctico
e = Empleado("Ana")
t = Tarea("Diseñar BD", e)
p = Proyecto("Sistema Ventas")
p.agregar_tarea(t)
print(f"Tareas del proyecto {p.nombre}: {[t.descripcion for t in p.tareas]}")
