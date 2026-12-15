"""Módulo de funciones de validación de datos."""

import re


def puede_votar(edad: int) -> bool:
    """Verifica si una persona tiene edad suficiente para votar (18 años o más).

    Args:
        edad (int): Edad de la persona.

    Returns:
        bool: True si edad >= 18, False en caso contrario.
    """
    if edad < 0:
        return False
    return edad >= 18


def es_palindromo(texto: str) -> bool:
    """Determina si una cadena de texto es un palíndromo.

    Ignora espacios en blanco y diferencias entre mayúsculas y minúsculas.

    Args:
        texto (str): La palabra o frase a verificar.

    Returns:
        bool: True si el texto se lee igual al derecho y al revés, False si no.
    """
    texto_limpio = "".join(texto.split()).lower()
    return texto_limpio == texto_limpio[::-1]


def es_email_valido(email: str) -> bool:
    """Valida si una cadena tiene un formato básico de correo electrónico.

    Verifica la estructura usuario@dominio.extension sin espacios.

    Args:
        email (str): La dirección de correo electrónico a validar.

    Returns:
        bool: True si cumple con el formato básico, False en caso contrario.
    """
    if not isinstance(email, str):
        return False
    patron = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
    return bool(re.match(patron, email.strip()))