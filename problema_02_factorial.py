# Problema 2: Factorial de un numero (recursivo)
def factorial(n):
    if n < 0:
        raise ValueError("El factorial no existe para negativos")
    if n in (0, 1):
        return 1
    return n * factorial(n - 1)


numero = 6
print(f"El factorial de {numero} es {factorial(numero)}")
