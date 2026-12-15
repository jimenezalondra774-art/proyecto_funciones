"""Módulo de funciones matemáticas básicas y de teoría de números."""

import math


def area_circulo(radio: float) -> float:
    """Calcula el área de un círculo dado su radio.

    Args:
        radio (float): El radio del círculo. Debe ser un valor no negativo.

    Returns:
        float: El área del círculo.

    Raises:
        ValueError: Si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return math.pi * (radio ** 2)


def perimetro_circulo(radio: float) -> float:
    """Calcula el perímetro (circunferencia) de un círculo dado su radio.

    Args:
        radio (float): El radio del círculo. Debe ser un valor no negativo.

    Returns:
        float: El perímetro del círculo.

    Raises:
        ValueError: Si el radio es negativo.
    """
    if radio < 0:
        raise ValueError("El radio no puede ser negativo.")
    return 2 * math.pi * radio


def es_primo(n: int) -> bool:
    """Determina si un número entero es primo.

    Args:
        n (int): El número entero a evaluar.

    Returns:
        bool: True si n es primo, False en caso contrario.
    """
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    # Solo es necesario verificar divisores hasta la raíz cuadrada de n
    limite = int(math.isqrt(n))
    for i in range(5, limite + 1, 6):
        if n % i == 0 or n % (i + 2) == 0:
            return False
    return True


def factorial(n: int) -> int:
    """Calcula el factorial de un número entero no negativo (n!).

    Args:
        n (int): Número entero mayor o igual a 0.

    Returns:
        int: El factorial de n.

    Raises:
        ValueError: Si n es un número negativo.
        TypeError: Si n no es un entero.
    """
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("El número debe ser un entero.")
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")

    resultado = 1
    for i in range(2, n + 1):
        resultado *= i
    return resultado