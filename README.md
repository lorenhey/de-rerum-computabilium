# DE RERUM COMPUTABILIUM

> *Una historia material y ejecutable del cálculo numérico.*

[![Sitio Web](https://img.shields.io/badge/Documentación-GitHub%20Pages-blue?style=flat-square)](https://lorenhey.github.io/de-rerum-computabilium/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-blue?style=flat-square)](https://www.python.org/)
[![Licencia](https://img.shields.io/badge/Licencia-MIT-green?style=flat-square)](LICENSE)

Detrás de cada resultado numérico contemporáneo existe una densa historia de trabajo humano, restricciones físicas y soportes materiales. El software moderno se destaca por ocultar ese esfuerzo: una tabla de logaritmos parece obsoleta únicamente porque alguien ya la calculó, verificó, imprimió y encuadernó en cuero.

**DE RERUM COMPUTABILIUM** es un proyecto de ingeniería histórica dedicado a reconstruir el coste material, algorítmico y humano del cálculo previo a la computadora electrónica. No nos limitamos a exponer fórmulas abstractas: reconstruimos paso a paso los procedimientos operativos exactos, las limitaciones de precisión de cada soporte y el esfuerzo acumulado que demandaba resolver problemas numéricos en distintas épocas y civilizaciones.

📖 **Documentación interactiva y ensayos completos**: [https://lorenhey.github.io/de-rerum-computabilium/](https://lorenhey.github.io/de-rerum-computabilium/)

---

## ¿Qué es una Historia Ejecutable?

Tratamos la computación no como una verdad matemática abstracta, sino como un **procedimiento físico e histórico**.

Al ejecutar una reconstrucción en este proyecto, se observa:

1. **El Algoritmo**: Los pasos específicos utilizados históricamente (p. ej., el método de Ruffini-Horner sobre tablero de varillas en la China Han, o las sustracciones repetidas de John Napier).
2. **El Soporte**: Las restricciones físicas de las herramientas (tablillas de arcilla en base 60, tablas impresas de precisión truncada, máquinas de diferencias de engranajes).
3. **El Trabajo Humano**: Cada suma, multiplicación, división y consulta de tabla queda registrada y ponderada en un contador de operaciones.

---

## El Corpus

El repositorio contiene 20 reconstrucciones históricas a lo largo de tres milenios:

* **Aritmética Antigua**: Raíz sexagesimal babilónica (YBC 7289), multiplicación egipcia por duplicación (Papiro Rhind), algoritmo de Euclides geométrico, extracción de raíz cúbica china (*Jiuzhang Suanshu*).
* **Astronomía y Trigonometría**: Tabla de cuerdas de Ptolomeo, completamiento del cuadrado de Al-Juarismi, serie infinita de senos de Madhava (Escuela de Kerala), prostaféresis de Wittich y Bürgi.
* **La Revolución de los Logaritmos**: Construcción de tablas de Napier (1614), logaritmos decimales de Henry Briggs (1624), regla de cálculo analógica.
* **La Era de las Tablas y la Mecanización**: Fábrica de cálculo humano del Catastro de Prony, Máquina de Diferencias No. 2 de Babbage, quincunx de Galton, cálculo manual de 707 dígitos de $\pi$ por Shanks (1873) y hoja de cálculo RK4 de Kutta (1901).

---

## Exploración con la Interfaz de Línea de Comandos (CLI)

```bash
# Instalar dependencias
pip install -e .

# Listar todas las reconstrucciones disponibles
drc list

# Mostrar detalles históricos y contexto de una reconstrucción
drc show jiuzhang-cuberoot

# Ejecutar el procedimiento y visualizar la traza de operaciones paso a paso
drc run babylonian-sqrt --mode trace
```

---

## Metodología y los Dos Relojes

Reconstruimos los algoritmos a partir de fuentes primarias y estudios historiográficos verificados, contrastando dos modelos en paralelo:

1. **El Reloj Histórico**: Una traza paso a paso que respeta estrictamente la base, precisión y limitaciones del soporte de la época.
2. **El Reloj Moderno**: Un cálculo analítico equivalente en alta precisión para validar el resultado histórico y medir con exactitud el error residual.

No proyectamos conceptos modernos (como $e$, límites formales o aritmética de coma flotante) hacia el pasado salvo que los actores históricos contasen con una noción matemáticamente equivalente.

---

## Licencia

Distribuido bajo la Licencia MIT. Consulte el archivo `LICENSE` para más información.
