# Problema 12: Maximo comun divisor y minimo comun multiplo
def mcd_mcm(a, b):
    x, y = a, b
    while y:
        x, y = y, x % y
    mcd = x
    mcm = abs(a * b) // mcd if mcd else 0
    return mcd, mcm


mcd, mcm = mcd_mcm(12, 18)
print(f"MCD = {mcd}, MCM = {mcm}")
