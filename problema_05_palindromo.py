# Problema 5: Es palindromo? (ignora espacios, mayusculas y acentos)
import unicodedata


def es_palindromo(texto):
    normal = unicodedata.normalize("NFD", texto.lower())
    limpio = "".join(c for c in normal if c.isalnum())
    return limpio == limpio[::-1]


frase = "Anita lava la tina"
print(f"'{frase}' es palindromo: {es_palindromo(frase)}")
