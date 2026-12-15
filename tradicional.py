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
    return nombre, especie, edad


def mostrar_informacion(nombre, especie, edad):
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad en años: {edad}")


def hacer_sonido(especie):
    if especie.lower() in ("perro", "perra"):
        print("Sonido: ¡Guau!")
    elif especie.lower() in ("gato", "gata"):
        print("Sonido: ¡Miau!")
    else:
        print("Sonido: sin registrar")


def main():
    # Las funciones reciben los datos de cada mascota como argumentos.
    for numero in range(1, 3):
        print(f"Registro {numero}")
        nombre, especie, edad = registrar_mascota()
        print(f"\nFicha {numero}")
        mostrar_informacion(nombre, especie, edad)
        hacer_sonido(especie)
        print()


if __name__ == "__main__":
    main()
