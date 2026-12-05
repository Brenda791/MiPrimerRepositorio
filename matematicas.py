import math

def calcular_area_circulo(radio):
    """Calcular el area de un circulo dado su radio."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    area = math.pi * (radio ** 2)
    return area
def calcular_perimetro_circulo(radio):
    """Calcular el perimetro de un circulo dado su radio."""
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    perimetro = 2 * math.pi * radio
    return perimetro
def es_primo(numero):
    """Determinar si el numero es primo."""
    if numero < 2:
        return False
    for i in range(2, int(math.sqrt(numero)) + 1):
        if numero % i == 0:
            return False
    return True
def factorial(numero):
    """Calcular el factorial de un numero."""
    if numero < 0:
        raise ValueError("El numero no puede ser negativo.")
    if numero == 0 or numero == 1:
        return 1
    resultado = 1
    for i in range(2, numero + 1):
        resultado *= i
        return resultado
