"""Pruebas unitarias con pytest para los módulos matematicas y validaciones."""

import math
import pytest
import matematicas as mat
import validaciones as val


# === PRUEBAS PARA matematicas.py ===

def test_area_circulo():
    assert math.isclose(mat.area_circulo(5), 78.539816, rel_tol=1e-5)
    assert mat.area_circulo(0) == 0
    with pytest.raises(ValueError):
        mat.area_circulo(-3)


def test_perimetro_circulo():
    assert math.isclose(mat.perimetro_circulo(5), 31.415926, rel_tol=1e-5)
    assert mat.perimetro_circulo(0) == 0
    with pytest.raises(ValueError):
        mat.perimetro_circulo(-1)


def test_es_primo():
    assert mat.es_primo(2) is True
    assert mat.es_primo(17) is True
    assert mat.es_primo(1) is False
    assert mat.es_primo(0) is False
    assert mat.es_primo(-5) is False
    assert mat.es_primo(15) is False


def test_factorial():
    assert mat.factorial(0) == 1
    assert mat.factorial(1) == 1
    assert mat.factorial(5) == 120
    with pytest.raises(ValueError):
        mat.factorial(-4)


# === PRUEBAS PARA validaciones.py ===

def test_puede_votar():
    assert val.puede_votar(18) is True
    assert val.puede_votar(25) is True
    assert val.puede_votar(17) is False
    assert val.puede_votar(-2) is False


def test_es_palindromo():
    assert val.es_palindromo("Anita lava la tina") is True
    assert val.es_palindromo("Reconocer") is True
    assert val.es_palindromo("Python") is False


def test_es_email_valido():
    assert val.es_email_valido("alumno@tecnm.mx") is True
    assert val.es_email_valido("correo_invalido.com") is False
    assert val.es_email_valido("sin@dominio") is False
    assert val.es_email_valido("con espacios@gmail.com") is False