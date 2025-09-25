"""
Ejercicio 17: Empleado con Polimorfismo
Implementa `Empleado` base y clases `EmpleadoTiempoCompleto`, `EmpleadoMedioTiempo` con cálculo de salario diferente.
"""
class Empleado:
    def __init__(self, nombre):
        self.nombre = nombre

    def calcular_salario(self):
        pass

class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario_mensual):
        super().__init__(nombre)
        self.salario_mensual = salario_mensual

    def calcular_salario(self):
        return self.salario_mensual

class EmpleadoMedioTiempo(Empleado):
    def __init__(self, nombre, horas, tarifa):
        super().__init__(nombre)
        self.horas = horas
        self.tarifa = tarifa

    def calcular_salario(self):
        return self.horas * self.tarifa

# Uso práctico
e1 = EmpleadoTiempoCompleto("Ana", 2000)
e2 = EmpleadoMedioTiempo("Luis", 80, 15)
print(e1.nombre, "salario:", e1.calcular_salario())
print(e2.nombre, "salario:", e2.calcular_salario())
