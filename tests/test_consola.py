"""Pruebas de la aplicación de consola con entradas simuladas."""

import pytest

from calculadora import entrada, historial, menu


@pytest.fixture
def ejecutar(monkeypatch, capsys, tmp_path):
    """Ejecuta el menú con las respuestas dadas y devuelve salida e historial."""
    archivo = tmp_path / "historial.txt"
    monkeypatch.setattr(
        menu,
        "escribir_historial",
        lambda op, res: historial.escribir_historial(op, res, archivo),
    )

    def _ejecutar(*respuestas):
        pendientes = iter([*respuestas, "5"])
        monkeypatch.setattr("builtins.input", lambda _="": next(pendientes))
        menu.menu()
        assert next(pendientes, None) is None, "Quedaron respuestas sin usar"
        guardado = archivo.read_text(encoding="utf-8") if archivo.exists() else ""
        return capsys.readouterr().out, guardado

    return _ejecutar


def test_suma(ejecutar):
    salida, guardado = ejecutar("1", "1", "2", "2", "1", "2", "2", "+")
    assert "Resultado:\n4x + 4" in salida
    assert guardado == "Operación: suma de 2x + 2 y 2x + 2\nResultado: 4x + 4\n\n"


def test_resta(ejecutar):
    _, guardado = ejecutar("1", "1", "2", "2", "0", "5", "-")
    assert guardado == "Operación: resta de 2x + 2 y 5\nResultado: 2x - 3\n\n"


def test_multiplicacion(ejecutar):
    _, guardado = ejecutar("2", "1", "1", "1", "1", "1", "-1")
    assert "multiplicación de x + 1 y x - 1\nResultado: x^2 - 1" in guardado


def test_division(ejecutar):
    salida, guardado = ejecutar("3", "2", "1", "0", "1", "1", "1", "-1")
    assert "Cociente:\nx + 1" in salida
    assert "Residuo:\n2" in salida
    assert "división de x^2 + 1 por x - 1" in guardado
    assert "Resultado: Cociente: x + 1, Residuo: 2" in guardado


def test_evaluacion(ejecutar):
    _, guardado = ejecutar("4", "2", "1", "0", "1", "1,5")
    assert "evaluación de x^2 + 1 en x = 1.5\nResultado: 3.25" in guardado


def test_division_entre_cero_no_cierra_el_programa(ejecutar):
    salida, guardado = ejecutar("3", "0", "1", "1", "0", "0")
    assert "No se puede dividir entre el polinomio nulo" in salida
    assert "Saliendo" in salida
    assert guardado == ""


def test_entradas_incorrectas_se_vuelven_a_pedir(ejecutar):
    salida, _ = ejecutar(
        "9", "4", "", "-1", "1.5", "abc", "0", "nan", "x", "", "3", "inf", "2"
    )
    assert "Opción no válida" in salida
    assert "El grado no puede ser negativo" in salida
    assert "El grado debe ser un número entero" in salida
    assert "El número debe ser finito" in salida
    assert "No has introducido ningún valor" in salida
    assert "en x = 2 es: 3" in salida


def test_signo_no_valido(ejecutar):
    salida, _ = ejecutar("1", "0", "1", "0", "1", "*", "+")
    assert "Operación no válida" in salida
    assert "Resultado:\n2" in salida


def test_fallo_al_guardar_no_cierra_el_programa(ejecutar, monkeypatch):
    def fallar(*_):
        raise PermissionError("sin permiso")

    monkeypatch.setattr(menu, "escribir_historial", fallar)
    salida, _ = ejecutar("4", "0", "7", "1")
    assert "No se ha podido guardar el historial" in salida


def test_historial_acumula_operaciones(tmp_path):
    archivo = tmp_path / "historial.txt"
    historial.escribir_historial("suma", "1", archivo)
    historial.escribir_historial("resta", "2", archivo)
    assert archivo.read_text(encoding="utf-8").count("Operación:") == 2


@pytest.mark.parametrize("texto", ["2,5", "2.5", " 2.5 "])
def test_convertir_numero(texto):
    assert entrada.convertir_numero(texto) == 2.5
