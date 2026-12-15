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
