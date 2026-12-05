import matematicas
import validaciones

def menu():
    print("Calcular el área del círculo")
    print("Calcular el perimetro del circulo")
    print("Determinar si un numero es primo")
    print("Verificar si un email es valido")
    print("Verificar si una cadena es palindromo")
    print("Verificar si una persona puede votar")
    print("0. Salir")

    while True:
        opcion = input("Seleccione una opcion: ")
        if opcion == "0":
            print("Saliendo del programa:")
            break
        elif opcion == "1":
            print("Area:", matematicas.calcular_area_circulo(float(input("Ingresar el radio: "))))
        elif opcion == "2":
            print("Perimetro:", matematicas.calcular_perimetro_circulo(float(input("Ingresar el radio: "))))
        elif opcion == "3":
            print("Primo:", validaciones.es_primo(int(input("Ingresar el numero: "))))
        elif opcion == "4":
            print("factorial:", validaciones.calcular_factorial(int(input("Ingresar el numero: "))))
        elif opcion == "5":
            print("Email valido:", validaciones.es_email_valido(input("Ingresar el email: ")))
        elif opcion =="6":
            print("palindromo:", validaciones.es_palindromo(input("Ingresar la cadena: ")))
        elif opcion =="7":
            print("Puede votar:", validaciones.puede_votar(int(input("Ingresar la edad: "))))
        else:
            print("Opcion invalida. Intente de nuevo.")
    if __name__ == "__main__":
        menu()
        
