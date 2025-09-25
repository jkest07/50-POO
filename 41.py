"""
Ejercicio 41: Sistema Bancario Completo
Diseña un sistema con `Banco`, `Cliente`, `Cuenta` (Ahorros, Corriente),
transacciones, transferencias y reportes.
"""
class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre
        self.cuentas = []

    def agregar_cuenta(self, cuenta):
        self.cuentas.append(cuenta)

class Cuenta:
    def __init__(self, numero, saldo=0):
        self.numero = numero
        self.saldo = saldo

    def depositar(self, monto):
        self.saldo += monto

    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            return True
        return False

class CuentaAhorros(Cuenta):
    def aplicar_interes(self, tasa):
        self.saldo *= (1 + tasa)

class CuentaCorriente(Cuenta):
    def __init__(self, numero, saldo=0, limite_sobregiro=100):
        super().__init__(numero, saldo)
        self.limite = limite_sobregiro

    def retirar(self, monto):
        if monto <= self.saldo + self.limite:
            self.saldo -= monto
            return True
        return False

class Banco:
    def __init__(self, nombre):
        self.nombre = nombre
        self.clientes = []

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def transferir(self, origen, destino, monto):
        if origen.retirar(monto):
            destino.depositar(monto)
            return True
        return False

# Uso práctico
banco = Banco("Banco Central")
c1 = Cliente("Ana")
c2 = Cliente("Luis")

cta1 = CuentaAhorros("001", 1000)
cta2 = CuentaCorriente("002", 500)

c1.agregar_cuenta(cta1)
c2.agregar_cuenta(cta2)

banco.agregar_cliente(c1)
banco.agregar_cliente(c2)

print("Saldo inicial Ana:", cta1.saldo, "| Luis:", cta2.saldo)
banco.transferir(cta1, cta2, 200)
print("Saldo final Ana:", cta1.saldo, "| Luis:", cta2.saldo)
