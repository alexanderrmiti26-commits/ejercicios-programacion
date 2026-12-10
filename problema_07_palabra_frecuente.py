# Problema 7: Palabra mas frecuente en un texto
import string
from collections import Counter


def palabra_mas_frecuente(texto):
    limpio = texto.lower().translate(str.maketrans("", "", string.punctuation))
    palabras = limpio.split()
    if not palabras:
        return None
    return Counter(palabras).most_common(1)[0]


texto = "el sol brilla y el mar canta, el viento sopla"
palabra, veces = palabra_mas_frecuente(texto)
print(f"La palabra mas frecuente es '{palabra}' ({veces} veces)")
