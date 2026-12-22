"""Punto de entrada de la aplicación de consola."""

from calculadora.menu import menu

if __name__ == "__main__":
    try:
        menu()
    except (KeyboardInterrupt, EOFError):
        print("\nSaliendo de la calculadora...")
