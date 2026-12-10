# Problema 4: Numeros primos hasta n (Criba de Eratostenes)
def primos_hasta(n):
    if n < 2:
        return []
    es_primo = [True] * (n + 1)
    es_primo[0] = es_primo[1] = False
    for i in range(2, int(n ** 0.5) + 1):
        if es_primo[i]:
            for j in range(i * i, n + 1, i):
                es_primo[j] = False
    return [i for i, p in enumerate(es_primo) if p]


print(primos_hasta(30))
