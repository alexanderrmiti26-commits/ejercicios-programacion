# Problema 6: Contar vocales de una cadena
import unicodedata


def contar_vocales(texto):
    normal = unicodedata.normalize("NFD", texto.lower())
    base = "".join(c for c in normal if not unicodedata.combining(c))
    conteo = {v: base.count(v) for v in "aeiou"}
    conteo["total"] = sum(conteo.values())
    return conteo


print(contar_vocales("Murcielago"))
