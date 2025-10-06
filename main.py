from clases.areas import area_triangulo, area_rectangulo
import numpy as np

def area_circulo(radio):
    """Calcula el área de un círculo dado su radio."""
    return np.pi * np.power(radio, 2)

def main():
    print("Cálculo de áreas con NumPy")
    print("-----------------------------\n")

    base_t = float(input("Ingresa la base del triángulo: "))
    altura_t = float(input("Ingresa la altura del triángulo: "))
    area_t = area_triangulo(base_t, altura_t)
    print(f"Área del triángulo: {area_t:.2f}\n")

    base_r = float(input("Ingresa la base del rectángulo: "))
    altura_r = float(input("Ingresa la altura del rectángulo: "))
    area_r = area_rectangulo(base_r, altura_r)
    print(f"Área del rectángulo: {area_r:.2f}\n")


    radio_c = float(input("Ingresa el radio del círculo: "))
    area_c = area_circulo(radio_c)
    print(f"Área del círculo: {area_c:.2f}")

if __name__ == "__main__":
    main()
