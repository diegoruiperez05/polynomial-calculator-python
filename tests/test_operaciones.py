"""Pruebas de los algoritmos.

Los casos "historial" son operaciones que quedaron guardadas en el archivo de
historial del proyecto universitario, con el resultado que dio entonces.
"""

import random

import pytest

from calculadora.operaciones import (
    dividir_polinomios,
    evaluar_polinomio,
    multiplicar_polinomios,
    normalizar,
    restar_polinomios,
    sumar_polinomios,
)


def test_suma_historial():
    p1 = [6, 0, -4, 3, -1, 2, -1, 7]
    p2 = [-6, 4, 0, -3, 1, -2, 1, -8]
    assert sumar_polinomios(p1, p2) == [4, -4, 0, 0, 0, 0, -1]


def test_resta_historial():
    p1 = [1, 0, -2, 0, 1, 0, -1, 1, -1]
    p2 = [-1, 1, 0, -1, 0, 2, 0, -3, 1]
    assert restar_polinomios(p1, p2) == [2, -1, -2, 1, 1, -2, -1, 4, -2]


def test_multiplicacion_historial():
    producto = multiplicar_polinomios([2, -1, 0, 3, -5], [1, -1, 4, -1])
    assert producto == [2, -3, 9, -3, -7, 17, -23, 5]


@pytest.mark.parametrize(
    ("dividendo", "divisor", "cociente", "residuo"),
    [
        ([1, -2, 3, -4, 5, -6], [1, 0, -1], [1, -2, 4, -6], [9, -12]),
        ([3, 0, -2, 0, 1, -1, 1], [1, 0, 0, -1], [3, 0, -2, 3], [1, -3, 4]),
        ([2, -3, 4], [1, -1, 0, 0], [0], [2, -3, 4]),
        ([2, 2, 2], [4, 4, 4], [0.5], [0]),
    ],
)
def test_division_historial(dividendo, divisor, cociente, residuo):
    assert dividir_polinomios(dividendo, divisor) == (cociente, residuo)


@pytest.mark.parametrize(
    ("coeficientes", "x", "valor"),
    [
        ([5, 0, -3, 2, -1, 0, -4], -1, -5),
        ([2, -1, 4, 0, -2, 0, 3, -5], 2, 305),
        ([3, -2.5, 1.75, -0.5, 2, -1], 1.5, 16.90625),
    ],
)
def test_evaluacion_historial(coeficientes, x, valor):
    assert evaluar_polinomio(coeficientes, x) == valor


def test_suma_y_resta_de_distinto_grado():
    assert sumar_polinomios([1, 2], [1, 0, 0]) == [1, 1, 2]
    assert restar_polinomios([1, 2], [1, 0, 0]) == [-1, 1, 2]


def test_resta_de_iguales_es_el_polinomio_nulo():
    assert restar_polinomios([1, 2, 3], [1, 2, 3]) == [0]


def test_multiplicar_por_el_polinomio_nulo():
    assert multiplicar_polinomios([1, 2, 3], [0, 0]) == [0]


def test_division_con_ceros_iniciales():
    """El programa original fallaba con un divisor como 0x^2 + x + 1."""
    assert dividir_polinomios([1, 2, 1], [0, 1, 1]) == ([1, 1], [0])
    assert dividir_polinomios([0, 0, 1, 2, 1], [1, 1]) == ([1, 1], [0])


@pytest.mark.parametrize("divisor", [[0], [0, 0, 0]])
def test_division_entre_el_polinomio_nulo(divisor):
    with pytest.raises(ZeroDivisionError, match="polinomio nulo"):
        dividir_polinomios([1, 2], divisor)


def test_division_del_polinomio_nulo():
    assert dividir_polinomios([0, 0], [1, 1]) == ([0], [0])


def test_division_entre_constante():
    assert dividir_polinomios([2, 4], [2]) == ([1, 2], [0])


def test_division_exacta_con_decimales_no_deja_residuo():
    producto = multiplicar_polinomios([0.1, 0.7], [0.3, 0.9])
    cociente, residuo = dividir_polinomios(producto, [0.3, 0.9])
    assert cociente == pytest.approx([0.1, 0.7])
    assert residuo == [0]


def test_division_conserva_coeficientes_muy_pequenos():
    assert dividir_polinomios([1, 0, 1e-13], [1, 0]) == ([1, 0], [1e-13])


def test_las_operaciones_no_modifican_los_operandos():
    p1, p2 = [1.0, 2.0, 1.0], [1.0, 1.0]
    dividir_polinomios(p1, p2)
    multiplicar_polinomios(p1, p2)
    sumar_polinomios(p1, p2)
    assert (p1, p2) == ([1.0, 2.0, 1.0], [1.0, 1.0])


def test_division_recupera_cociente_y_residuo():
    """Construye D = d·q + r con enteros y comprueba que se recuperan q y r."""
    aleatorio = random.Random(0)
    for _ in range(200):
        divisor = [1] + [aleatorio.randint(-9, 9) for _ in range(2)]
        cociente = [aleatorio.randint(1, 9)] + [
            aleatorio.randint(-9, 9) for _ in range(3)
        ]
        residuo = normalizar([aleatorio.randint(-9, 9) for _ in range(2)])
        dividendo = sumar_polinomios(multiplicar_polinomios(divisor, cociente), residuo)
        assert dividir_polinomios(dividendo, divisor) == (cociente, residuo)


def test_evaluar_polinomio_nulo_y_constante():
    assert evaluar_polinomio([0], 3) == 0
    assert evaluar_polinomio([7], 0) == 7


def test_resultados_desbordados():
    with pytest.raises(OverflowError):
        evaluar_polinomio([1.0, 0, 0], 1e200)
    with pytest.raises(OverflowError):
        multiplicar_polinomios([1e200], [1e200])


@pytest.mark.parametrize(
    ("original", "esperado"),
    [([0, 0, 1, 0], [1, 0]), ([0, 0], [0]), ([], [0]), ([3], [3])],
)
def test_normalizar(original, esperado):
    assert normalizar(original) == esperado
