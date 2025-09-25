"""
Ejercicio 32: Clínica Médica
Desarrolla `Paciente`, `Doctor`, `Cita` con historial médico y programación de citas.
"""
class Paciente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.historial = []

class Doctor:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

class Cita:
    def __init__(self, paciente, doctor, fecha):
        self.paciente = paciente
        self.doctor = doctor
        self.fecha = fecha
        paciente.historial.append(self)

# Uso práctico
p = Paciente("Laura")
d = Doctor("Dr. Gómez", "Pediatría")
c = Cita(p, d, "2025-09-24")
print(f"Cita: {p.nombre} con {d.nombre} en {c.fecha}")
