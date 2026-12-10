# Problema 14: Clase CuentaBancaria (POO)
# Permite depositar, retirar y consultar saldo con validaciones.
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        self.movimientos = []

    def depositar(self, monto):
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        self.saldo += monto
        self.movimientos.append(("deposito", monto))

    def retirar(self, monto):
        if monto <= 0:
            raise ValueError("El monto debe ser positivo")
        if monto > self.saldo:
            raise ValueError("Fondos insuficientes")
        self.saldo -= monto
        self.movimientos.append(("retiro", monto))

    def __str__(self):
        return f"Cuenta de {self.titular}: ${self.saldo:,.2f}"


cuenta = CuentaBancaria("Ana", 1000)
cuenta.depositar(500)
cuenta.retirar(200)
print(cuenta)
print(cuenta.movimientos)
