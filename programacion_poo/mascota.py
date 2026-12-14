# Programa 2: Definición de la clase Mascota usando POO
# Aplica abstracción agrupando atributos y métodos en una sola entidad.

class Mascota:
    def __init__(self, nombre, especie, edad):
        """Constructor que inicializa los atributos de la mascota."""
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Método para imprimir los datos del objeto mascota."""
        print(f"Nombre: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años")

    def hacer_sonido(self):
        """Método que simula el sonido según la especie de la mascota."""
        especie_lower = self.especie.lower()
        if especie_lower == "perro":
            print(f"{self.nombre} dice: ¡Guau, guau!")
        elif especie_lower == "gato":
            print(f"{self.nombre} dice: ¡Miau!")
        else:
            print(f"{self.nombre} hace un sonido característico de su especie.")
