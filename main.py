from clases.areas import area_triangulo, area_rectangulo

def main():
    print("Cálculo de áreas con NumPy ")
    print("-----------------------------")

    base_t = float(input("Ingresa la base del triángulo: "))
    altura_t = float(input("Ingresa la altura del triángulo: "))
    area_t = area_triangulo(base_t, altura_t)
    print(f"Área del triángulo: {area_t:.2f}")

    print()

    base_r = float(input("Ingresa la base del rectángulo: "))
    altura_r = float(input("Ingresa la altura del rectángulo: "))
    area_r = area_rectangulo(base_r, altura_r)
    print(f"Área del rectángulo: {area_r:.2f}")


if __name__ == "__main__":
    main()
