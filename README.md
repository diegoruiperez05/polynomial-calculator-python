# Polynomial Calculator in Python

A console calculator that adds, subtracts, multiplies, divides and evaluates polynomials. Every algorithm is written by hand in plain Python, without NumPy, SymPy or any other mathematics library.

**Live demo:** not deployed yet.

![Web interface showing a polynomial division](docs/web-division.png)

## Academic context

Diego González and I wrote this program in February and March 2025 as a programming assignment at Universidad Francisco de Vitoria (UFV). The original was a console application in Spanish, and the interface and code still use Spanish names.

This repository keeps the original commit history, dates and messages. Only the university email address in those commits was replaced. The later work is listed under [Improvements made for this portfolio](#improvements-made-for-this-portfolio).

## Learning objectives

- Represent a mathematical object with a basic data structure (a list of coefficients).
- Turn pen-and-paper methods, such as long division, into working algorithms.
- Split a program into functions and modules.
- Read user input from the console and save results to a text file.

## Features

- Addition and subtraction of polynomials of any degree
- Multiplication
- Division with quotient and remainder
- Evaluation at a given value of *x*
- A history of operations saved to `historial.txt` (console)
- Input validation: negative degrees, text, empty input, infinite values and division by the zero polynomial are rejected with a message

## How the algorithms work

A polynomial is a list of coefficients from the highest degree to the constant term, so $2x^2 - 3$ is `[2.0, 0.0, -3.0]`.

| Operation | Method |
|---|---|
| Addition, subtraction | The shorter list is padded with zeros on the left, then coefficients are combined position by position. |
| Multiplication | Two nested loops multiply every pair of terms. The product of positions `i` and `j` is added to position `i + j`. |
| Division | Long division. Each step divides the leading coefficients to get the next quotient term, subtracts that multiple of the divisor and drops the leading term. It stops when the remainder has a lower degree than the divisor. |
| Evaluation | Each coefficient is multiplied by its power of *x* and the terms are added. |

Division satisfies $D(x) = d(x) \cdot q(x) + r(x)$, and the tests use this identity to check it.

## Technologies

- Python 3.11 or later (the console application only uses the standard library)
- pytest and GitHub Actions for automated tests
- Streamlit for the web demo

## Installation

```bash
git clone https://github.com/diegoruiperez05/polynomial-calculator-python.git
cd polynomial-calculator-python
```

The console application needs nothing else:

```bash
python main.py
```

For the web interface, create a virtual environment and install Streamlit:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Usage example

Dividing $x^2 - 1$ by $x + 1$ in the console:

```text
Selecciona una opción: 3

Dividendo:
Introduce el grado del polinomio: 2
Coeficiente para x^2: 1
Coeficiente para x^1: 0
Coeficiente para x^0: -1

Divisor:
Introduce el grado del polinomio: 1
Coeficiente para x^1: 1
Coeficiente para x^0: 1

Cociente:
x - 1

Residuo:
0
```

The operation is then added to `historial.txt`:

```text
Operación: división de x^2 - 1 por x + 1
Resultado: Cociente: x - 1, Residuo: 0
```

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

The tests cover the algorithms, the text and LaTeX output, the console menu and the web interface. Several expected values come from the history file saved by the original university version.

## Project structure

```text
├── main.py                  Console entry point
├── streamlit_app.py         Web interface
├── calculadora/
│   ├── operaciones.py       Polynomial algorithms
│   ├── formato.py           Text and LaTeX output
│   ├── entrada.py           Console input and validation
│   ├── historial.py         Operation history
│   └── menu.py              Console menu
├── tests/
├── docs/                    Screenshots
└── .github/workflows/       Test automation
```

## Technical decisions

- **Algorithms separate from input and output.** The functions in `operaciones.py` receive and return lists, so the console, the web interface and the tests all run the same code.
- **Leading zeros are removed before dividing.** Long division divides by the leading coefficient. The original program crashed when that coefficient was zero, for example with `0x^2 + x + 1`.
- **Rounding residue is treated as zero.** With decimal coefficients, a subtraction that should give zero can leave something like `1e-17`. During division, two values that differ only at that level are considered equal.
- **Web history stays in the visitor's session.** The demo never writes it to disk, so visitors cannot see each other's operations.

## Improvements made for this portfolio

Added in December 2026, after the university project was finished:

- Moved the code into modules and gave the empty `main.py` its role as entry point
- Fixed division when the divisor has leading zero coefficients or is the zero polynomial
- Added input validation; the program asks again instead of closing with an error
- Cleaner output (`2x + 2` instead of `2.0x^1 + 2.0`)
- Merged two history files into one that is no longer committed
- Added automated tests, GitHub Actions, the Streamlit interface and this documentation

The algorithms are the ones from the original project.

## Authors

- Diego Ruipérez ([@diegoruiperez05](https://github.com/diegoruiperez05))
- Diego González

We developed the original university project together. The original commits were all made from Diego Ruipérez's account.
