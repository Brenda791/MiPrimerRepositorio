from datetime import datetime
import utilidades

def main():
    print("Escribe 'salir' para terminar el programa:")
    while True:
        fecha = input("Introduce una fechas en formato 'YYYY-MM-DD': ")
        if fecha.lower() == "salir":
            break

        cadena1 = input("Introduce la primera cadena: ")
        cadena2 = input("Introduce la segunda cadena: ")
        texto = input("Introduce un texto:")
        nombre =("Introduce un nombre:")

        print("Resultados:")
        print(f"Fecha de la semana siguiente: {utilidades.fecha_semana_siguiente(fecha)}")
        print(f"Fecha del mes anterior: {utilidades.fecha_mes_anterior(fecha)}")
        print(f"Comparación de cadenas: {utilidades.comparar_cadenas(cadena1, cadena2)}")
        print(f"Nombre en mayúsculas: {utilidades.mayusculas(nombre)}")
        print(f"Número de palabras en el texto: {utilidades.contar_palabras(texto)}")

if __name__ == "__main__":
    main()