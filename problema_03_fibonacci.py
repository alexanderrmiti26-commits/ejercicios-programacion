# Problema 3: Serie de Fibonacci con los primeros n terminos
def fibonacci(n):
    serie = []
    a, b = 0, 1
    for _ in range(n):
        serie.append(a)
        a, b = b, a + b
    return serie


print(fibonacci(10))
