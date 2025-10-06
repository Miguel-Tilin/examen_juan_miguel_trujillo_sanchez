import numpy as np

def area_triangulo(base, altura):
    base = np.array(base, dtype=float)
    altura = np.array(altura, dtype=float)
    return (base * altura) / 2

def area_rectangulo(base, altura):
    base = np.array(base, dtype=float)
    altura = np.array(altura, dtype=float)
    return base * altura

