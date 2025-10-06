import numpy as np

def area_triangulo(base, altura):
    base = np.array(base, dtype=float)
    altura = np.array(altura, dtype=float)
    return (base * altura) / 2

def area_rectangulo(base, altura):
    base = np.array(base, dtype=float)
    altura = np.array(altura, dtype=float)
    return base * altura


radio = float(input("Ingresa el radio del círculo: "))

area = np.pi * np.power(radio, 2)

print(f"El área del círculo es: {area}")
