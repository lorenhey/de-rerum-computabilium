# de-rerum-computabilium

[Español](#español) · [English](#english)

---

## Español

Paquete en Python con implementaciones paso a paso de 20 procedimientos históricos de cálculo numérico, registro de operaciones (`Trace`) e interfaz de línea de comandos (`drc`).

### Requisitos e instalación

Requiere Python 3.12 o superior.

```bash
git clone https://github.com/lorenhey/de-rerum-computabilium.git
cd de-rerum-computabilium
pip install -e .
```

### Uso

La interfaz `drc` muestra las salidas en español por defecto y acepta `--lang es|en` para cambiar el idioma.

```bash
# Listar los 20 procedimientos disponibles
drc list

# Listar en inglés
drc list --lang en

# Ver datos básicos de un procedimiento
drc show babylonian-sqrt

# Ejecutar un procedimiento (resultado resumido)
drc run babylonian-sqrt

# Ejecutar mostrando la traza completa de pasos y operaciones
drc run babylonian-sqrt --mode trace

# Exportar la traza a una hoja de trabajo en Markdown
drc run babbage-engine --worksheet
```

### Procedimientos incluidos

| ID | Procedimiento |
| --- | --- |
| `babylonian-sqrt` | Aproximación sexagesimal de raíces cuadradas (YBC 7289) |
| `egyptian-multiplication` | Multiplicación por duplicación y suma (Papiro Rhind) |
| `euclid-gcd` | Máximo común divisor por sustracción repetida |
| `archimedes-pi` | Acotación de π con polígonos regulares hasta 96 lados |
| `jiuzhang-cuberoot` | Extracción de raíz cúbica dígito a dígito (*Jiuzhang Suanshu*) |
| `ptolemy-chords` | Construcción sexagesimal de la tabla de cuerdas (*Almagesto*) |
| `alkhwarizmi-quadratic` | Resolución de `x^2 + px = q` por completamiento del cuadrado |
| `merton-mean-speed` | Cálculo de distancia bajo aceleración uniforme (regla de Merton) |
| `madhava-sine` | Serie de potencias para el seno (escuela de Kerala) |
| `suanpan-addition` | Suma decimal en ábaco 2:5 (*suanpan*) |
| `prosthaphaeresis` | Multiplicación mediante tablas de cosenos |
| `napier-logarithm` | Construcción de la primera tabla de logaritmos de Napier |
| `briggs-logarithm` | Cálculo de `log10(x)` por raíces cuadradas sucesivas |
| `newton-algebraic` | Aproximación de raíces por sustitución polinómica (1669) |
| `slide-rule` | Multiplicación con escalas logarítmicas C y D |
| `prony-cadastre` | Tabulación por diferencias finitas de orden 3 |
| `babbage-engine` | Evaluación polinómica en ciclos de diferencias finitas |
| `galton-quincunx` | Simulación discreta del tablero de Galton |
| `shanks-pi` | Cálculo de π con fórmula de Machin en aritmética entera |
| `runge-kutta` | Integración RK4 en punto fijo (Kutta, 1901) |

### Estructura

- `src/de_rerum_computabilium/core/`: tipos numéricos (`Sexagesimal`, `FixedDecimal`), tablas (`DifferenceTable`, `LookupTable`), traza de ejecución (`Trace`, `TraceStep`) y exportación a Markdown (`worksheet.py`).
- `src/de_rerum_computabilium/reconstructions/`: módulos individuales de los 20 procedimientos.
- `src/de_rerum_computabilium/cli.py`: interfaz CLI (`drc`).
- `tests/`: pruebas con `pytest`.

### Tests

```bash
pytest
```

### Licencia

Dominio público bajo [CC0 1.0 Universal](LICENSE). Las dependencias externas declaradas en `pyproject.toml` conservan sus licencias originales.

---

## English

Python package with step-by-step implementations of 20 historical numerical calculation procedures, operation tracing (`Trace`), and a command-line interface (`drc`).

### Requirements and installation

Requires Python 3.12 or higher.

```bash
git clone https://github.com/lorenhey/de-rerum-computabilium.git
cd de-rerum-computabilium
pip install -e .
```

### Usage

The `drc` interface defaults to Spanish output and accepts `--lang es|en` to switch language.

```bash
# List all 20 available procedures
drc list

# List in English
drc list --lang en

# Show basic information for a procedure
drc show babylonian-sqrt

# Run a procedure (summary result)
drc run babylonian-sqrt

# Run showing the full step-by-step operation trace
drc run babylonian-sqrt --mode trace

# Export the trace to a Markdown worksheet
drc run babbage-engine --worksheet
```

### Included procedures

| ID | Procedure |
| --- | --- |
| `babylonian-sqrt` | Sexagesimal square-root approximation (YBC 7289) |
| `egyptian-multiplication` | Multiplication by doubling and addition (Rhind Papyrus) |
| `euclid-gcd` | Greatest common divisor by repeated subtraction |
| `archimedes-pi` | Bounding π with regular polygons up to 96 sides |
| `jiuzhang-cuberoot` | Digit-by-digit cube-root extraction (*Jiuzhang Suanshu*) |
| `ptolemy-chords` | Sexagesimal construction of the table of chords (*Almagest*) |
| `alkhwarizmi-quadratic` | Solving `x^2 + px = q` by completing the square |
| `merton-mean-speed` | Distance under uniform acceleration (Merton rule) |
| `madhava-sine` | Power series for sine (Kerala school) |
| `suanpan-addition` | Decimal addition on a 2:5 abacus (*suanpan*) |
| `prosthaphaeresis` | Multiplication using cosine tables |
| `napier-logarithm` | Construction of Napier's first logarithm table |
| `briggs-logarithm` | Computing `log10(x)` via successive square roots |
| `newton-algebraic` | Root approximation by polynomial substitution (1669) |
| `slide-rule` | Multiplication with logarithmic C and D scales |
| `prony-cadastre` | Tabulation via third-order finite differences |
| `babbage-engine` | Polynomial evaluation in finite-difference cycles |
| `galton-quincunx` | Discrete simulation of the Galton board |
| `shanks-pi` | Computing π with Machin's formula in integer arithmetic |
| `runge-kutta` | Fixed-point RK4 integration (Kutta, 1901) |

### Structure

- `src/de_rerum_computabilium/core/`: numeric types (`Sexagesimal`, `FixedDecimal`), tables (`DifferenceTable`, `LookupTable`), execution trace (`Trace`, `TraceStep`), and Markdown worksheet export (`worksheet.py`).
- `src/de_rerum_computabilium/reconstructions/`: individual modules for the 20 procedures.
- `src/de_rerum_computabilium/cli.py`: CLI interface (`drc`).
- `tests/`: test suite using `pytest`.

### Tests

```bash
pytest
```

### License

Public domain under [CC0 1.0 Universal](LICENSE). External dependencies declared in `pyproject.toml` retain their original licenses.
