import pytest

from calculadora.formato import (
    formatear_numero,
    mostrar_polinomio,
    mostrar_polinomio_latex,
)


@pytest.mark.parametrize(
    ("coeficientes", "texto"),
    [
        ([2.0, -1.0, 5.0], "2x^2 - x + 5"),
        ([-1.0, 0.0, 0.0], "-x^2"),
        ([0.0, 0.0, 3.5], "3.5"),
        ([1.0, 0.0], "x"),
        ([-1.0], "-1"),
        ([0.0, 0.0], "0"),
    ],
)
def test_mostrar_polinomio(coeficientes, texto):
    assert mostrar_polinomio(coeficientes) == texto


def test_mostrar_polinomio_latex():
    coeficientes = [2.0] + [0.0] * 9 + [-1.0, 1.0]
    assert mostrar_polinomio_latex(coeficientes) == "2x^{11} - x + 1"
    assert mostrar_polinomio_latex([1e20, 0.0]) == r"1 \cdot 10^{20}x"


@pytest.mark.parametrize(
    ("numero", "texto"),
    [(4.0, "4"), (-0.0, "0"), (0.1 + 0.2, "0.3"), (4 / 7, "0.5714285714")],
)
def test_formatear_numero(numero, texto):
    assert formatear_numero(numero) == texto
