# DE RERUM COMPUTABILIUM

> *Una historia material y ejecutable del cálculo numérico.*

[![Sitio web](https://img.shields.io/badge/Sitio%20web-GitHub%20Pages-003399?style=flat-square)](https://lorenhey.github.io/de-rerum-computabilium/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-111111?style=flat-square)](https://www.python.org/)
[![Dominio público](https://img.shields.io/badge/Dominio%20p%C3%BAblico-CC0%201.0-111111?style=flat-square)](LICENSE)

Detrás de cada resultado numérico contemporáneo existe una historia de trabajo humano, restricciones físicas y soportes materiales. El software moderno oculta ese esfuerzo: una función de biblioteca devuelve un valor en nanosegundos, borrando las décadas de cómputo manual, comprobación cruzada e impresión que sostuvieron las tablas históricas.

**DE RERUM COMPUTABILIUM** reconstruye en Python veinte procedimientos históricos de cálculo previos a la computadora electrónica, registrando cada operación elemental y contrastando la salida histórica frente a una referencia numérica moderna.

Sitio web publicado (HTML, CSS y JS puros sin dependencias CDN): [https://lorenhey.github.io/de-rerum-computabilium/](https://lorenhey.github.io/de-rerum-computabilium/)

---

## ¿Qué es una Historia Ejecutable?

Cada reconstrucción trata el cálculo como un **procedimiento físico e histórico** articulado en tres ejes:

1. **El procedimiento**: la secuencia operativa documentada en la fuente (por ejemplo, el método *Kai Lifang Shu* sobre tablero de varillas en la China Han o las sustracciones sucesivas de John Napier).
2. **El soporte**: las restricciones del medio material (arcilla sexagesimal, papiro, cuentas de ábaco, tablas impresas con granularidad finita, registros mecánicos o formularios de punto fijo).
3. **El trabajo computacional**: cada paso, sus operandos, su resultado intermedio y una ponderación entera de esfuerzo quedan registrados mediante `Trace` y `TraceStep` (`src/de_rerum_computabilium/core/trace.py`).

---

## El Corpus (20 reconstrucciones)

* **Antigüedad**: raíz cuadrada babilónica (YBC 7289), multiplicación egipcia (Papiro Rhind), antifairesis de Euclides, exhaución de Arquímedes para $\pi$, raíz cúbica *Kai Lifang Shu* (*Jiuzhang Suanshu*) y tabla de cuerdas de Ptolomeo (*Almagesto*).
* **Edad Media y Escuela de Kerala**: completamiento del cuadrado de Al-Juarismi, teorema de la velocidad media de Merton, serie infinita de senos de Madhava y suma mecánica en ábaco *Suanpan*.
* **Temprana Edad Moderna**: prostaféresis trigonométrica, tablas de logaritmos de John Napier (1614/1619), logaritmos decimales de Henry Briggs (1624), sustitución algebraica iterativa de Newton (1669) y multiplicación analógica con regla de cálculo.
* **Era industrial y siglo XX temprano**: Catastro de Prony (Nivel 3), Máquina de Diferencias N.º 2 de Babbage, quincunx de Galton, cálculo entero de $\pi$ según Machin/Shanks (1873) y hoja de integración numérica RK4 de Martin Kutta (1901).

---

## Uso por línea de comandos (CLI)

```bash
# Instalar el paquete en modo editable
pip install -e .

# Listar las 20 reconstrucciones disponibles
drc list

# Mostrar metadatos de una reconstrucción
drc show jiuzhang-cuberoot

# Ejecutar un procedimiento y visualizar la traza paso a paso
drc run babylonian-sqrt --mode trace

# Exportar una hoja de trabajo imprimible en Markdown
drc run babbage-engine --worksheet
```

---

## Sitio web estático y exportación de trazas

La documentación publicada en `docs/` está escrita en HTML, CSS y JavaScript puros, sin frameworks ni recursos CDN externos, con soporte para apariencia **Sistema / Oscuro / Claro** en blanco y negro clásicos.

Las trazas verificadas que muestra la sección del Corpus se generan directamente desde el motor Python:

```bash
# Regenerar docs/assets/traces.json ejecutando las 20 reconstrucciones
python scripts/export_traces.py

# Previsualizar el sitio localmente
python -m http.server 8000 --directory docs

# Ejecutar la suite de pruebas
pytest
```

---

## Metodología de los Dos Relojes

Cada reconstrucción contrasta dos referencias en paralelo:

1. **Reloj histórico**: ejecuta la secuencia procedural respetando la representación y limitaciones del soporte original, contabilizando pasos y operaciones.
2. **Reloj moderno**: evalúa el mismo problema en Python estándar (`math`, `fractions`) para cuantificar el error residual y documentar abiertamente discrepancias de redondeo, granularidad tabular o límites de `float64`.

---

## Licencia y dominio público

**Dominio público — CC0 1.0 Universal.**

Toda la obra original de este repositorio (código fuente en `src/`, scripts en `scripts/`, pruebas en `tests/`, documentación y sitio web estático en `docs/`, y este `README.md`) se dedica al dominio público mediante la declaración [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). Consultá el texto legal íntegro en [`LICENSE`](LICENSE).

Las dependencias externas de Python declaradas en `pyproject.toml` e instaladas mediante gestores de paquetes (`pip` / `uv`, como `click`, `numpy`, `pydantic`, `pytest`, `pyyaml`, `rich`, `scipy`, `mypy` y `ruff`) no forman parte de la obra dedicada a CC0 y conservan sus licencias originales.
