# Problema 13: Son anagramas dos palabras?
def son_anagramas(p1, p2):
    def limpiar(p):
        return sorted(c for c in p.lower() if c.isalnum())
    return limpiar(p1) == limpiar(p2)


print("roma / amor:", son_anagramas("roma", "amor"))
print("casa / cosa:", son_anagramas("casa", "cosa"))
