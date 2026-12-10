# Problema 8: Maximo, minimo y promedio de una lista
def estadisticas(numeros):
    if not numeros:
        raise ValueError("La lista esta vacia")
    return {
        "maximo": max(numeros),
        "minimo": min(numeros),
        "promedio": sum(numeros) / len(numeros),
    }


print(estadisticas([4, 8, 15, 16, 23, 42]))
