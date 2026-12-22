"""Lectura y validación de los datos que introduce el usuario por consola."""

import math
from collections.abc import Callable
from typing import TypeVar

from calculadora.operaciones import Polinomio

T = TypeVar("T")


def convertir_grado(texto: str) -> int:
    """Convierte el texto en un grado válido o lanza ``ValueError``."""
    try:
        grado = int(texto)
    except ValueError:
        raise ValueError("El grado debe ser un número entero.") from None
    if grado < 0:
        raise ValueError("El grado no puede ser negativo.")
    return grado


def convertir_numero(texto: str) -> float:
    """Convierte el texto en un número real; admite la coma decimal."""
    try:
        numero = float(texto.replace(",", "."))
    except ValueError:
        raise ValueError("Introduce un número válido, por ejemplo 2 o -1.5.") from None
    if not math.isfinite(numero):
        raise ValueError("El número debe ser finito.")
    return numero


def pedir(mensaje: str, convertir: Callable[[str], T]) -> T:
    """Repite la pregunta hasta que ``convertir`` acepte la respuesta."""
    while True:
        texto = input(mensaje).strip()
        if not texto:
            print("Error: No has introducido ningún valor.")
            continue
        try:
            return convertir(texto)
        except ValueError as error:
            print(f"Error: {error}")


def ingresar_polinomio() -> Polinomio:
    """Solicita al usuario el grado del polinomio y sus coeficientes."""
    grado = pedir("Introduce el grado del polinomio: ", convertir_grado)
    coeficientes = []
    for i in range(grado, -1, -1):
        coeficientes.append(pedir(f"Coeficiente para x^{i}: ", convertir_numero))
    return coeficientes
