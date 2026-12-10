# Problema 9: Ordenamiento burbuja
def burbuja(lista):
    datos = lista[:]  # copia para no modificar la original
    n = len(datos)
    for i in range(n - 1):
        hubo_cambio = False
        for j in range(n - 1 - i):
            if datos[j] > datos[j + 1]:
                datos[j], datos[j + 1] = datos[j + 1], datos[j]
                hubo_cambio = True
        if not hubo_cambio:
            break
    return datos


print(burbuja([64, 34, 25, 12, 22, 11, 90]))
