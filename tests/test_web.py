"""Pruebas de la interfaz web con el simulador oficial de Streamlit."""

from pathlib import Path

import pytest

pytest.importorskip("streamlit")
from streamlit.testing.v1 import AppTest  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent


@pytest.fixture
def app():
    return AppTest.from_file(str(RAIZ / "streamlit_app.py"), default_timeout=30).run()


def calcular(app, operacion):
    app.radio[0].set_value(operacion).run()
    app.button[0].click().run()
    assert not app.exception
    return [bloque.value.strip("$\n ") for bloque in app.latex]


@pytest.mark.parametrize(
    ("operacion", "esperado"),
    [
        ("Suma", "= x^{3} - 2x^{2} + 4x - 5"),
        ("Resta", "= x^{3} - 2x^{2} + 2x - 3"),
        ("Multiplicación", "= x^{4} - 3x^{3} + 5x^{2} - 7x + 4"),
        ("División", r"\text{Residuo: } {-2}"),
        ("Evaluación", "P(2) = 2"),
    ],
)
def test_operaciones(app, operacion, esperado):
    assert esperado in calcular(app, operacion)


def test_division_entre_cero_muestra_un_error(app):
    app.number_input(key="p2_1").set_value(0.0)
    app.number_input(key="p2_0").set_value(0.0)
    calcular(app, "División")
    assert "polinomio nulo" in app.error[0].value
    assert app.session_state["historial"] == []


def test_cambiar_el_grado(app):
    app.number_input(key="p1_grado").set_value(8).run()
    assert not app.exception
    assert app.number_input(key="p1_8").value == 0


def test_el_historial_es_de_cada_sesion_y_no_se_guarda_en_disco(app):
    calcular(app, "Suma")
    otra = AppTest.from_file(str(RAIZ / "streamlit_app.py"), default_timeout=30).run()
    assert len(app.session_state["historial"]) == 1
    assert otra.session_state["historial"] == []
