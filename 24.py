"""
Ejercicio 24: Cuenta Bancaria Avanzada
Extiende cuenta básica con `CuentaAhorros`, `CuentaCorriente` con intereses y sobregiros.
"""
class CuentaBanco:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

class CuentaAhorros(CuentaBanco):
    def aplicar_interes(self, tasa):
        self.saldo *= (1 + tasa)

class CuentaCorriente(CuentaBanco):
    def __init__(self, saldo=0, limite_sobregiro=100):
        super().__init__(saldo)
        self.limite = limite_sobregiro

    def retirar(self, monto):
        if monto <= self.saldo + self.limite:
            self.saldo -= monto
            return True
        return False

# Uso práctico
c = CuentaAhorros(1000)
c.aplicar_interes(0.05)
print("Saldo con interés:", c.saldo)
