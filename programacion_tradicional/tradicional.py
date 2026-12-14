# Programa 1: Gestión de mascotas usando Programación Tradicional
# Se utilizan únicamente variables y funciones (sin clases ni objetos).

def registrar_mascota():
    """Solicita los datos de la mascota por teclado y los retorna."""
    print("--- Registro de Mascota (Tradicional) ---")
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie (ej. Perro, Gato): ")
    edad = int(input("Ingrese la edad de la mascota (en años): "))
    return nombre, especie, edad

def mostrar_informacion(nombre, especie, edad):
    """Muestra en pantalla la información registrada de la mascota."""
    print("\n--- Información de la Mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")

# Flujo principal del programa
if __name__ == "__main__":
    # Llamada a las funciones pasando datos mediante variables
    nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
    mostrar_informacion(nombre_mascota, especie_mascota, edad_mascota)
