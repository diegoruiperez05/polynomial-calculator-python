"""Registro de las operaciones realizadas en un único archivo de texto."""

from pathlib import Path

ARCHIVO_HISTORIAL = Path(__file__).resolve().parent.parent / "historial.txt"


def escribir_historial(
    operacion: str, resultado: str, archivo: Path = ARCHIVO_HISTORIAL
) -> None:
    """Añade una operación y su resultado al final del historial.

    Args:
        operacion: Descripción de la operación realizada.
        resultado: Resultado de la operación.
        archivo: Ruta al archivo de historial.
    """
    with open(archivo, "a", encoding="utf-8") as f:
        f.write(f"Operación: {operacion}\nResultado: {resultado}\n\n")
