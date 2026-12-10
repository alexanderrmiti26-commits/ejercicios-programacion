# Problema 11: Tabla de conversion Celsius -> Fahrenheit
print("Celsius | Fahrenheit")
for c in range(0, 101, 20):
    f = c * 9 / 5 + 32
    print(f"{c:7} | {f:.1f}")
