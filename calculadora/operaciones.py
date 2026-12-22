"""Algoritmos de la calculadora de polinomios.

Un polinomio se representa como la lista de sus coeficientes, del término de
mayor grado al término independiente: ``2x^2 - 3`` es ``[2.0, 0.0, -3.0]``.
El polinomio nulo es ``[0.0]``.

Estas funciones no leen del teclado ni escriben en pantalla, de modo que las
comparten la aplicación de consola y la interfaz web.
"""

import math

Polinomio = list[float]


def normalizar(coeficientes: Polinomio) -> Polinomio:
    """Elimina los coeficientes iniciales iguales a cero."""
    for i, coef in enumerate(coeficientes):
        if coef != 0:
            return coeficientes[i:]
    return [0.0]


def es_nulo(coeficientes: Polinomio) -> bool:
    """Indica si todos los coeficientes son cero."""
    return all(coef == 0 for coef in coeficientes)


def sumar_polinomios(p1: Polinomio, p2: Polinomio) -> Polinomio:
    """Suma dos polinomios coeficiente a coeficiente."""
    p1, p2 = _igualar_longitud(p1, p2)
    return _resultado([p1[i] + p2[i] for i in range(len(p1))])


def restar_polinomios(p1: Polinomio, p2: Polinomio) -> Polinomio:
    """Resta ``p2`` a ``p1`` coeficiente a coeficiente."""
    p1, p2 = _igualar_longitud(p1, p2)
    return _resultado([p1[i] - p2[i] for i in range(len(p1))])


def multiplicar_polinomios(p1: Polinomio, p2: Polinomio) -> Polinomio:
    """Multiplica cada término de ``p1`` por cada término de ``p2``."""
    resultado = [0.0] * (len(p1) + len(p2) - 1)

    for i in range(len(p1)):
        for j in range(len(p2)):
            resultado[i + j] += p1[i] * p2[j]

    return _resultado(resultado)


def dividir_polinomios(
    dividendo: Polinomio, divisor: Polinomio
) -> tuple[Polinomio, Polinomio]:
    """Aplica la división larga y devuelve el cociente y el residuo.

    Raises:
        ZeroDivisionError: Si el divisor es el polinomio nulo.
    """
    if es_nulo(divisor):
        raise ZeroDivisionError("No se puede dividir entre el polinomio nulo.")

    # El algoritmo divide entre el coeficiente principal, que no puede ser cero.
    divisor = normalizar(divisor)
    residuo = normalizar(dividendo)[:]
    cociente = []

    while len(residuo) >= len(divisor):
        coef = residuo[0] / divisor[0]
        cociente.append(coef)

        for i in range(len(divisor)):
            residuo[i] = _restar_sin_ruido(residuo[i], coef * divisor[i])

        residuo.pop(0)

    return _resultado(cociente), _resultado(residuo)


def evaluar_polinomio(coeficientes: Polinomio, x: float) -> float:
    """Calcula el valor del polinomio en ``x`` sumando sus términos."""
    grado = len(coeficientes) - 1
    try:
        valor = sum(coef * (x ** (grado - i)) for i, coef in enumerate(coeficientes))
    except OverflowError:
        valor = math.inf
    return _resultado([valor])[0]


def _igualar_longitud(p1: Polinomio, p2: Polinomio) -> tuple[Polinomio, Polinomio]:
    """Rellena con ceros a la izquierda el polinomio de menor grado."""
    longitud = max(len(p1), len(p2))
    return (
        [0.0] * (longitud - len(p1)) + p1,
        [0.0] * (longitud - len(p2)) + p2,
    )


def _restar_sin_ruido(a: float, b: float) -> float:
    """Resta dos números; si solo difieren por el redondeo, devuelve cero.

    Sin este ajuste, una división exacta con decimales puede dejar un residuo
    del orden de 1e-17 en lugar de cero.
    """
    return 0.0 if math.isclose(a, b, rel_tol=1e-12) else a - b


def _resultado(coeficientes: Polinomio) -> Polinomio:
    """Normaliza un resultado y comprueba que no haya desbordamiento."""
    if not all(math.isfinite(coef) for coef in coeficientes):
        raise OverflowError("El resultado es demasiado grande para calcularlo.")
    return normalizar(coeficientes)
