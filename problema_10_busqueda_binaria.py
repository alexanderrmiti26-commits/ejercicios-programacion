# Problema 10: Busqueda binaria (lista ordenada)
# Devuelve el indice o -1 si no se encuentra.
def busqueda_binaria(lista, objetivo):
    izq, der = 0, len(lista) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if lista[medio] == objetivo:
            return medio
        if lista[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1


datos = [4, 8, 15, 16, 23, 42]
print("Indice de 23:", busqueda_binaria(datos, 23))
print("Indice de 99:", busqueda_binaria(datos, 99))
