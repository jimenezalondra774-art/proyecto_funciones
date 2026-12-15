"""Programa principal para probar los módulos matematicas y validaciones."""

import matematicas as mat
import validaciones as val


def main() -> None:
    print("=== PRUEBAS MÓDULO MATEMÁTICAS ===")
    radio = 5
    print(f"Área de círculo (r={radio}): {mat.area_circulo(radio):.2f}")
    print(f"Perímetro de círculo (r={radio}): {mat.perimetro_circulo(radio):.2f}")

    numero_primo = 17
    print(f"¿El {numero_primo} es primo?: {mat.es_primo(numero_primo)}")

    numero_fact = 5
    print(f"Factorial de {numero_fact}: {mat.factorial(numero_fact)}")

    print("\n=== PRUEBAS MÓDULO VALIDACIONES ===")
    edad = 20
    print(f"¿Edad {edad} puede votar?: {val.puede_votar(edad)}")

    frase = "Anita lava la tina"
    print(f"¿'{frase}' es palíndromo?: {val.es_palindromo(frase)}")

    correo = "estudiante@tecnm.mx"
    print(f"¿'{correo}' es email válido?: {val.es_email_valido(correo)}")


if __name__ == "__main__":
    main()