# Programa 2: Archivo principal para instanciar objetos de la clase Mascota
from mascota import Mascota

if __name__ == "__main__":
    print("--- Gestión de Mascotas (Programación Orientada a Objetos) ---\n")

    # Creación de al menos dos objetos de la clase Mascota
    mascota1 = Mascota("Max", "Perro", 3)
    mascota2 = Mascota("Luna", "Gato", 2)

    # Ejecución de los métodos para cada objeto
    mascota1.mostrar_informacion()
    mascota1.hacer_sonido()

    print("-" * 45)

    mascota2.mostrar_informacion()
    mascota2.hacer_sonido()
