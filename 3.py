"""
Ejercicio 3: Cuenta de Banco Básica
Implementa una clase `CuentaBanco` con saldo privado, métodos `depositar()`, `retirar()` y `consultar_saldo()`.
"""
class CuentaBanco:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.__saldo = saldo

    def depositar(self, cantidad):
        if cantidad > 0:
            self.__saldo += cantidad

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
        else:
            print("Fondos insuficientes")

    def consultar_saldo(self):
        return self.__saldo

# Uso práctico
c = CuentaBanco("Ana", 100)
c.depositar(50)
print(c.consultar_saldo())  # 150
c.retirar(200)              # Fondos insuficientes
