import math
import os

class FiguraGeometrica:
    def descripcion(self):
        raise NotImplementedError

    def area(self):
        raise NotImplementedError


class Cuadrilatero(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Figura Geométrica: Cuadrilátero"

    def area(self):
        return self.base * self.altura


class Triangulo(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def descripcion(self):
        return "Figura Geométrica: Triángulo"

    def area(self):
        return (self.base * self.altura) / 2


class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio

    def descripcion(self):
        return "Figura Geométrica: Círculo"

    def area(self):
        return math.pi * self.radio**2


def leer_numero(mensaje, tipo=float):
    while True:
        try:
            return tipo(input(mensaje))
        except ValueError:
            print("❌ Error: Ingresa un número válido.")


def main():
    while True:
        os.system("cls" if os.name == "nt" else "clear")  # Limpia consola (Windows/Linux)
        print("=== CALCULADORA DE FIGURAS GEOMÉTRICAS ===")
        print("1. Cuadrilátero")
        print("2. Triángulo")
        print("3. Círculo")
        print("4. Salir")

        opcion = leer_numero("👉 Selecciona una opción (1-4): ", int)
        figura = None

        if opcion == 1:
            base = leer_numero("Ingresa la base del cuadrilátero: ")
            altura = leer_numero("Ingresa la altura del cuadrilátero: ")
            figura = Cuadrilatero(base, altura)
        elif opcion == 2:
            base = leer_numero("Ingresa la base del triángulo: ")
            altura = leer_numero("Ingresa la altura del triángulo: ")
            figura = Triangulo(base, altura)
        elif opcion == 3:
            radio = leer_numero("Ingresa el radio del círculo: ")
            figura = Circulo(radio)
        elif opcion == 4:
            print("👋 Saliendo de la aplicación...")
            break
        else:
            print("⚠️ Opción no válida.")
            input("Presiona ENTER para continuar...")
            continue

        # Mostrar resultado
        print(f"\n✅ {figura.descripcion()}")
        print(f"📐 Área: {figura.area():.2f}")
        input("\nPresiona ENTER para continuar...")


if __name__ == "__main__":
    main()

