"""Representación de los polinomios como texto y como LaTeX."""

from calculadora.operaciones import Polinomio


def formatear_numero(numero: float) -> str:
    """Muestra los enteros sin decimales y el resto con 10 cifras significativas."""
    if float(numero).is_integer() and abs(numero) < 1e15:
        return str(int(numero))
    return f"{numero:.10g}"


def mostrar_polinomio(coeficientes: Polinomio) -> str:
    """Convierte los coeficientes en texto, por ejemplo ``2x^2 - x + 5``."""
    return _unir_terminos(coeficientes, formatear_numero, "x^{}")


def mostrar_polinomio_latex(coeficientes: Polinomio) -> str:
    """Convierte los coeficientes en una expresión LaTeX."""
    return _unir_terminos(coeficientes, formatear_numero_latex, "x^{{{}}}")


def formatear_numero_latex(numero: float) -> str:
    """Escribe la notación científica como potencia de diez."""
    mantisa, separador, exponente = formatear_numero(numero).partition("e")
    if not separador:
        return mantisa
    return rf"{mantisa} \cdot 10^{{{int(exponente)}}}"


def mostrar_division(cociente: Polinomio, residuo: Polinomio) -> str:
    """Resume en una línea el resultado de una división."""
    return (
        f"Cociente: {mostrar_polinomio(cociente)}, "
        f"Residuo: {mostrar_polinomio(residuo)}"
    )


def _unir_terminos(coeficientes, formatear, potencia: str) -> str:
    polinomio_str = ""
    for i, coef in enumerate(coeficientes):
        exponente = len(coeficientes) - i - 1
        if coef == 0:
            continue

        if polinomio_str:
            polinomio_str += " + " if coef > 0 else " - "
        elif coef < 0:
            polinomio_str += "-"

        numero = formatear(abs(coef))
        if exponente == 0:
            polinomio_str += numero
        else:
            variable = "x" if exponente == 1 else potencia.format(exponente)
            polinomio_str += variable if numero == "1" else f"{numero}{variable}"
    return polinomio_str or "0"
