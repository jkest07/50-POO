"""
Ejercicio 45: Sistema de Gestión Hospitalaria
Crea `Paciente`, `Doctor`, `Departamento`, `Tratamiento` con historial completo.
"""
class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.historial = []

class Doctor:
    def __init__(self, nombre, depto):
        self.nombre = nombre
        self.depto = depto

class Tratamiento:
    def __init__(self, descripcion, doctor):
        self.descripcion = descripcion
        self.doctor = doctor

# Uso práctico
p = Paciente("Laura")
d = Doctor("Dr. Pérez", "Cardiología")
t = Tratamiento("Chequeo general", d)
p.historial.append(t)
print(f"{p.nombre} recibió: {t.descripcion} por {d.nombre}")
