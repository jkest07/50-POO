"""
Ejercicio 4: Lista de Tareas
Crea una clase `ListaTareas` que permita agregar, eliminar, marcar como completada y mostrar todas las tareas.
"""
class ListaTareas:
    def __init__(self):
        self.tareas = {}

    def agregar(self, id_tarea, descripcion):
        self.tareas[id_tarea] = {"descripcion": descripcion, "completada": False}

    def eliminar(self, id_tarea):
        if id_tarea in self.tareas:
            del self.tareas[id_tarea]

    def completar(self, id_tarea):
        if id_tarea in self.tareas:
            self.tareas[id_tarea]["completada"] = True

    def mostrar(self):
        for id_t, datos in self.tareas.items():
            estado = "✔️" if datos["completada"] else "❌"
            print(f"{id_t}: {datos['descripcion']} - {estado}")

# Uso práctico
lt = ListaTareas()
lt.agregar(1, "Comprar leche")
lt.agregar(2, "Hacer tarea")
lt.completar(1)
lt.mostrar()
