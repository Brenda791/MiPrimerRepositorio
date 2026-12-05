import calendar
from datetime import datetime, timedelta

FORMATO_FECHA = "%Y-%m-%d"

def fecha_semana_despues(fecha):
    """Calcula la fecha de la semana siguiente a la fecha dada.

     Args:
         fecha (datetime): La fecha de referencia en formato de cadena "YYYY-MM-DD".

Returns:
      datetime: La fecha de la semana siguiente en el mismo formato.
"""
    return fecha + timedelta(weeks=1)

    fecha = datetime.strptime(fecha, FORMATO_FECHA)
    return (fecha + timedelta(weeks=1)).strftime(FORMATO_FECHA)

def fecha_mes_antes(fecha):

    fecha = datetime.strptime(fecha, FORMATO_FECHA)
    Year = fecha. year
    Month = fecha.month - 1
    if Month == 0:
        Month =12
        Year -= 1
    ultimo_dia = calendar.monthrange(Year, Month)[1]
    dia = min(fecha.day, ultimo_dia)
    return fecha.replace(year=Year, month=Month, day=ultimo_dia).strftime(FORMATO_FECHA)

def comparar_cadenas(cadena1,cadena2):
    return (
        len(cadena1)==len(cadena2)
        and cadena1==cadena2
        and cadena1.lower()==cadena2.lower()
    )


def mayusculas(cadena):
    return cadena.upper()

def contar_palabra(cadena):
    return len(cadena.split())

if __name__ == "__main__":

    print(comparar_cadenas("hola", "hola"))
    print(comparar_cadenas("hola", "olah"))
    print(contar_palabra("Hola mundo"))
    print(mayusculas("hola mundo"))
