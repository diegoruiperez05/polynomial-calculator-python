"""Menú de consola de la calculadora de polinomios."""

from calculadora.entrada import convertir_numero, ingresar_polinomio, pedir
from calculadora.formato import formatear_numero, mostrar_division, mostrar_polinomio
from calculadora.historial import escribir_historial
from calculadora.operaciones import (
    Polinomio,
    dividir_polinomios,
    evaluar_polinomio,
    multiplicar_polinomios,
    restar_polinomios,
    sumar_polinomios,
)


def menu() -> None:
    """Menú de opciones de la calculadora de polinomios."""
    opciones = {
        "1": opcion_sumar_restar,
        "2": opcion_multiplicar,
        "3": opcion_dividir,
        "4": opcion_evaluar,
    }

    while True:
        print("\n--- Calculadora de Polinomios ---")
        print("1. Suma o resta")
        print("2. Multiplicación")
        print("3. División")
        print("4. Evaluación")
        print("5. Salir")
        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "5":
            print("Saliendo de la calculadora...")
            break
        if opcion not in opciones:
            print("Opción no válida, intenta de nuevo.")
            continue

        try:
            opciones[opcion]()
        except (ZeroDivisionError, OverflowError) as error:
            print(f"\nError: {error}")


def opcion_sumar_restar() -> None:
    """Suma o resta dos polinomios."""
    p1, p2 = _pedir_dos("Primer polinomio", "Segundo polinomio")
    operacion = pedir(
        "\n¿Quieres sumar (+) o restar (-) los polinomios? ", _convertir_signo
    )

    if operacion == "+":
        nombre, resultado = "suma", sumar_polinomios(p1, p2)
    else:
        nombre, resultado = "resta", restar_polinomios(p1, p2)

    resultado_str = mostrar_polinomio(resultado)
    print(f"\nResultado:\n{resultado_str}")
    _guardar(
        f"{nombre} de {mostrar_polinomio(p1)} y {mostrar_polinomio(p2)}", resultado_str
    )


def opcion_multiplicar() -> None:
    """Multiplica dos polinomios."""
    p1, p2 = _pedir_dos("Primer polinomio", "Segundo polinomio")
    resultado_str = mostrar_polinomio(multiplicar_polinomios(p1, p2))
    print(f"\nResultado:\n{resultado_str}")
    _guardar(
        f"multiplicación de {mostrar_polinomio(p1)} y {mostrar_polinomio(p2)}",
        resultado_str,
    )


def opcion_dividir() -> None:
    """Divide dos polinomios y muestra el cociente y el residuo."""
    dividendo, divisor = _pedir_dos("Dividendo", "Divisor")
    cociente, residuo = dividir_polinomios(dividendo, divisor)
    print(f"\nCociente:\n{mostrar_polinomio(cociente)}")
    print(f"\nResiduo:\n{mostrar_polinomio(residuo)}")
    _guardar(
        f"división de {mostrar_polinomio(dividendo)} por {mostrar_polinomio(divisor)}",
        mostrar_division(cociente, residuo),
    )


def opcion_evaluar() -> None:
    """Evalúa un polinomio en un valor dado."""
    print("\nPolinomio a evaluar:")
    p = ingresar_polinomio()
    x = pedir("Introduce el valor de x: ", convertir_numero)

    resultado_str = formatear_numero(evaluar_polinomio(p, x))
    x_str = formatear_numero(x)
    print(f"\nEl resultado de evaluar el polinomio en x = {x_str} es: {resultado_str}")
    _guardar(f"evaluación de {mostrar_polinomio(p)} en x = {x_str}", resultado_str)


def _pedir_dos(titulo1: str, titulo2: str) -> tuple[Polinomio, Polinomio]:
    print(f"\n{titulo1}:")
    p1 = ingresar_polinomio()
    print(f"\n{titulo2}:")
    p2 = ingresar_polinomio()
    return p1, p2


def _convertir_signo(texto: str) -> str:
    if texto not in ("+", "-"):
        raise ValueError("Operación no válida, escribe + o -.")
    return texto


def _guardar(operacion: str, resultado: str) -> None:
    """Guarda la operación sin interrumpir el programa si falla el archivo."""
    try:
        escribir_historial(operacion, resultado)
    except OSError as error:
        print(f"Aviso: No se ha podido guardar el historial ({error}).")
