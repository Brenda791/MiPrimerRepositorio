import re

patron_email = re.compile(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$')

def puede_votar(edad):
    return edad >= 18

def es_palindromo(cadena):
    limpio = " ".join(cadena.lower().split())
    return limpio== cadena[::-1]

def es_email_valido(email):
    return bool(patron_email.match(email))
