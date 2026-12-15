
from mascota import Mascota


def leer_texto(campo):
    valor = input(campo).strip()
    while not valor:
        print("Completa este campo.")
        valor = input(campo).strip()
    return valor


def leer_edad():
    # Se acepta cero para mascotas menores de un año.
    while True:
        try:
            edad = int(input("Edad en años cumplidos: "))
            if edad >= 0:
                return edad
        except ValueError:
            pass
        print("Ingresa un número entero mayor o igual a cero.")


def registrar_mascota():
    nombre = leer_texto("Nombre: ")
    especie = leer_texto("Especie: ")
    edad = leer_edad()
    return Mascota(nombre, especie, edad)


def main():
    # Cada llamada a registrar_mascota crea un objeto independiente.
    for numero in range(1, 3):
        print(f"Registro {numero}")
        mascota = registrar_mascota()
        print(f"\nFicha {numero}")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
        print()


if __name__ == "__main__":
    main()

