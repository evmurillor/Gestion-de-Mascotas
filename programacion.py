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


class Mascota:
    """Representa los datos y comportamientos básicos de una mascota."""

    def __init__(self, nombre, especie, edad):
        # Cada instancia conserva sus propios datos.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad en años: {self.edad}")

    def hacer_sonido(self):
        # El programa principal no necesita conocer el sonido de cada especie.
        especie = self.especie.lower()
        if especie in ("perro", "perra"):
            print("Sonido: ¡Guau!")
        elif especie in ("gato", "gata"):
            print("Sonido: ¡Miau!")
        else:
            print("Sonido: sin registrar")
            