"""Interfaz web de demostración de la calculadora de polinomios.

Reutiliza los mismos algoritmos que la aplicación de consola. El historial se
guarda en la sesión de cada visitante y nunca se escribe en disco.
"""

import streamlit as st

from calculadora.formato import (
    formatear_numero_latex,
    mostrar_polinomio_latex,
)
from calculadora.operaciones import (
    Polinomio,
    dividir_polinomios,
    evaluar_polinomio,
    multiplicar_polinomios,
    restar_polinomios,
    sumar_polinomios,
)

OPERACIONES = ["Suma", "Resta", "Multiplicación", "División", "Evaluación"]
GRADO_MAXIMO = 8
COLUMNAS = 3


def pedir_polinomio(titulo: str, clave: str, inicial: Polinomio) -> Polinomio:
    """Muestra los campos de un polinomio y devuelve sus coeficientes."""
    with st.container(border=True):
        st.markdown(f"**{titulo}**")
        grado = st.number_input(
            "Grado",
            min_value=0,
            max_value=GRADO_MAXIMO,
            value=len(inicial) - 1,
            key=f"{clave}_grado",
        )
        coeficientes = []
        for posicion, exponente in enumerate(range(grado, -1, -1)):
            # Una fila nueva cada tres campos conserva el orden también en el móvil.
            if posicion % COLUMNAS == 0:
                columnas = st.columns(COLUMNAS)
            valor = inicial[-exponente - 1] if exponente < len(inicial) else 0.0
            coeficientes.append(
                columnas[posicion % COLUMNAS].number_input(
                    f"$x^{exponente}$" if exponente else "Término indep.",
                    value=valor,
                    step=1.0,
                    format="%g",
                    key=f"{clave}_{exponente}",
                )
            )
        st.latex(mostrar_polinomio_latex(coeficientes))
    return coeficientes


def calcular(operacion: str, p1: Polinomio, segundo: Polinomio | float) -> list[str]:
    """Realiza la operación y devuelve las líneas LaTeX del resultado."""
    a = mostrar_polinomio_latex(p1)

    if operacion == "Evaluación":
        x = formatear_numero_latex(segundo)
        valor = formatear_numero_latex(evaluar_polinomio(p1, segundo))
        return [f"P(x) = {a}", f"P({x}) = {valor}"]

    b = mostrar_polinomio_latex(segundo)
    if operacion == "División":
        cociente, residuo = dividir_polinomios(p1, segundo)
        return [
            rf"\left({a}\right) \div \left({b}\right)",
            rf"\text{{Cociente: }} {{{mostrar_polinomio_latex(cociente)}}}",
            rf"\text{{Residuo: }} {{{mostrar_polinomio_latex(residuo)}}}",
        ]

    simbolo, funcion = {
        "Suma": ("+", sumar_polinomios),
        "Resta": ("-", restar_polinomios),
        "Multiplicación": (r"\cdot", multiplicar_polinomios),
    }[operacion]
    return [
        rf"\left({a}\right) {simbolo} \left({b}\right)",
        f"= {mostrar_polinomio_latex(funcion(p1, segundo))}",
    ]


def mostrar_historial(historial: list[tuple[str, list[str]]]) -> None:
    """Lista las operaciones de la sesión, de la más reciente a la más antigua."""
    with st.expander(f"Historial de la sesión ({len(historial)})"):
        if not historial:
            st.caption("Todavía no has realizado ninguna operación.")
        for operacion, lineas in reversed(historial):
            with st.container(border=True):
                st.caption(operacion)
                for linea in lineas:
                    st.latex(linea)


def main() -> None:
    st.set_page_config(page_title="Calculadora de polinomios", page_icon="📐")
    historial = st.session_state.setdefault("historial", [])

    st.title("Calculadora de polinomios")
    st.markdown(
        "Proyecto universitario en Python con los algoritmos implementados a mano, "
        "sin NumPy ni SymPy. Esta interfaz web se añadió después para poder probarlo "
        "desde el navegador; el programa original funciona por consola."
    )

    operacion = st.radio("Operación", OPERACIONES, horizontal=True)
    es_division = operacion == "División"

    izquierda, derecha = st.columns(2)
    with izquierda:
        titulo = {"División": "Dividendo", "Evaluación": "Polinomio"}.get(
            operacion, "Primer polinomio"
        )
        p1 = pedir_polinomio(titulo, "p1", [1.0, -2.0, 3.0, -4.0])
    with derecha:
        if operacion == "Evaluación":
            with st.container(border=True):
                segundo = st.number_input(
                    "Valor de $x$", value=2.0, step=1.0, format="%g", key="x"
                )
        else:
            titulo = "Divisor" if es_division else "Segundo polinomio"
            segundo = pedir_polinomio(titulo, "p2", [1.0, -1.0])

    if st.button("Calcular", type="primary", width="stretch"):
        try:
            historial.append((operacion, calcular(operacion, p1, segundo)))
        except (ZeroDivisionError, OverflowError) as error:
            st.error(str(error))
        else:
            with st.container(border=True):
                st.markdown("**Resultado**")
                for linea in historial[-1][1]:
                    st.latex(linea)

    mostrar_historial(historial)


if __name__ == "__main__":
    main()
