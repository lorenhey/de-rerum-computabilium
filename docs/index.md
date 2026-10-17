# DE RERUM COMPUTABILIUM

> *Sobre la naturaleza de las cosas computables: Una historia material y ejecutable del cálculo numérico.*

---

## Manifiesto

Detrás de cada resultado numérico contemporáneo existe una densa historia de trabajo humano, restricciones físicas y soportes materiales. El software moderno destaca por ocultar ese esfuerzo: una función como `math.log(x)` o `np.sin(x)` devuelve una respuesta en nanosegundos, borrando el hecho de que, durante siglos, disponer de una tabla de logaritmos requirió décadas de cómputo manual, comprobación cruzada, corrección tipográfica e impresión en cuero.

**DE RERUM COMPUTABILIUM** es un proyecto de ingeniería histórica dedicado a reconstruir el coste material, algorítmico y humano del cálculo antes del computador electrónico. No nos limitamos a exponer fórmulas abstractas: reconstruimos paso a paso los procedimientos operativos exactos, las limitaciones de precisión de cada soporte y el esfuerzo acumulado que demandaba resolver problemas numéricos en distintas civilizaciones y épocas.

```
                    ┌────────────────────────────────────────┐
                    │       DE RERUM COMPUTABILIUM           │
                    │   Historia Material del Algoritmo      │
                    └──────────────────┬─────────────────────┘
                                       │
         ┌─────────────────────────────┼─────────────────────────────┐
         ▼                             ▼                             ▼
┌──────────────────┐          ┌──────────────────┐          ┌──────────────────┐
│  1. El Algoritmo │          │   2. El Soporte  │          │   3. El Trabajo  │
│  Pasos exactos   │          │  Arcilla, caña,  │          │ Conteo de sumas, │
│  sin anacronismo │          │  tablas, engran. │          │ productos, horas │
└──────────────────┘          └──────────────────┘          └──────────────────┘
```

---

## Los Tres Pilares de la Historia Ejecutable

Toda reconstrucción en este repositorio respeta tres principios fundamentales:

1. **El Algoritmo Histórico Auténtico**:
   Reconstruimos el método procedural efectivo utilizado por sus protagonistas (por ejemplo, el método de Ruffini-Horner sobre tablero de varillas en la China Han, o las sustracciones sucesivas de Napier), sin proyectar retrospectivamente conceptos modernos como el cálculo infinitesimal, los límites formales o la aritmética de coma flotante.

2. **El Soporte y sus Restricciones**:
   El cálculo nunca ocurre en el vacío. Está determinado por su soporte físico: la base sexagesimal sobre tablillas de arcilla húmeda en Babilonia, las fracciones unitarias sobre papiro en el Egipto faraónico, los errores de acarreo en ábacos de cuentas o la precisión truncada de tablas trigonométricas impresas.

3. **El Coste del Trabajo Humano (Material Complexity)**:
   A través de nuestro motor de trazabilidad (`Trace Engine`), cada suma, multiplicación, división y consulta tabular queda registrada y ponderada. Hacemos visible cuántas operaciones elementales requería calcular una raíz, un seno o una tabla de tiro de artillería.

---

## El Enfoque de los Dos Relojes

Para evitar tanto el *presentismo* (juzgar un método del pasado como "ineficiente" frente a una CPU moderna) como el *romanticismo acrítico* (idealizar técnicas antiguas sin comprender su desgastante realidad operativa), el proyecto implementa un contraste continuo:

* **El Reloj Histórico**: Simula la secuencia con las restricciones de base, dígitos y reglas de redondeo de la fuente original, contabilizando cada operación elemental.
* **El Reloj Moderno**: Ejecuta un modelo de alta precisión analítica en coma flotante de 64 o 128 bits para medir el error residual absoluto y relativo de la aproximación histórica.

---

## El Corpus de Reconstrucciones

El catálogo abarca más de tres milenios de historia científica a través de 20 reconstrucciones computacionales completamente operativas y comprobadas:

| Época / Civilización | Algoritmo / Procedimiento | Soporte Original | Dominio |
| :--- | :--- | :--- | :--- |
| **Babilonia (c. 1750 a.C.)** | Raíz Cuadrada de 2 (Tablilla YBC 7289) | Tablilla de arcilla cuneiforme | Aritmética sexagesimal |
| **Egipto (c. 1550 a.C.)** | Multiplicación por duplicación (Papiro Rhind) | Papiro y tinta de carbón | Aritmética lineal |
| **Grecia (c. 300 a.C.)** | Antifairesis / Máximo Común Divisor (Euclides) | Geometría de segmentos | Teoría de números |
| **Grecia (c. 250 a.C.)** | Cuadratura y aproximación de $\pi$ (Arquímedes) | Polígonos de 96 lados | Geometría métrica |
| **China Han (c. Siglo I d.C.)** | Extracción de raíz cúbica (*Jiuzhang Suanshu*) | Tablero de varillas (*Chousuan*) | Álgebra tabular |
| **Alejandría (c. 150 d.C.)** | Tabla de Cuerdas trigonométricas (Ptolomeo) | Manuscrito astronómico | Trigonometría esférica |
| **Bagdad (c. 820 d.C.)** | Completamiento del cuadrado (Al-Juarismi) | Texto retórico geométrico | Álgebra fundacional |
| **Oxford (c. 1330)** | Teorema de la velocidad media de Merton | Lógica escolástica | Cinemática uniforme |
| **Kerala, India (s. XIV)** | Serie infinita de senos (Madhava de Sangamagrama) | Versos nemotécnicos en sánscrito | Análisis infinitesimal |
| **China Ming (s. XIV)** | Aritmética de cuentas sobre ábaco (*Suanpan*) | Ábaco de marco de madera | Cómputo comercial |
| **Europa (c. 1580s)** | Prostaféresis trigonométrica (Wittich y Bürgi) | Tablas de senos a mano | Astronomía observacional |
| **Escocia (1614)** | Tablas de logaritmos (*Descriptio* de Napier) | Progresión geométrica truncada | Reducción de productos |
| **Inglaterra (1624)** | Logaritmos decimales base 10 (Henry Briggs) | Radicación sucesiva repetida | Tabulación sistemática |
| **Inglaterra (1669)** | Sustitución algebraica iterativa (Newton) | Series de potencias | Álgebra y cálculo |
| **Europa (s. XVII–XX)** | Regla de cálculo logarítmica | Cursor y escalas graduadas | Cálculo analógico |
| **Francia (1790s)** | Cadastre: Fábrica de cálculo humano (Prony) | División manufacturera del trabajo | Producción masiva de tablas |
| **Londres (1847–1849)** | Máquina de Diferencias No. 2 (Charles Babbage) | Ruedas dentadas y levas de acero | Tabulación mecánica |
| **Inglaterra (1873)** | Quincunx y distribución normal (Francis Galton) | Tablero de clavos y municiones | Probabilidad empírica |
| **Inglaterra (1873)** | Cálculo manual de $\pi$ a 707 decimales (Shanks) | Manuscrito y pluma | Análisis de series |
| **Alemania (1901)** | Hoja de cálculo de integración numérica RK4 (Kutta) | Formularios tabulares | Ecuaciones diferenciales |

---

## Instalación y Exploración Rápida

El proyecto está empaquetado como módulo Python moderno con CLI interactiva mediante `rich`:

```bash
# Clonar el repositorio
git clone https://github.com/lorenhey/de-rerum-computabilium.git
cd de-rerum-computabilium

# Instalar dependencias con uv o pip
pip install -e .

# Listar todas las reconstrucciones disponibles
drc list

# Inspeccionar los detalles históricos y técnicos de un algoritmo
drc show babylonian-sqrt

# Ejecutar el procedimiento y visualizar la traza de operaciones
drc run babylonian-sqrt --mode trace
```

---

## Estructura de la Documentación

* **[Filosofía](philosophy.md)**: El fundamento epistemológico del cálculo como proceso físico, la figura histórica del calculador humano y la contabilidad del trabajo computacional.
* **[Metodología](methodology.md)**: La taxonomía de certezas reconstructivas (Niveles A al D), la arquitectura del motor de trazas (`Trace`) y el protocolo de validación.
* **[Corpus de Reconstrucciones](corpus.md)**: Análisis detallado, código ejecutable, contexto histórico y evaluación de error de cada uno de los 20 algoritmos.
* **[Aritmética Histórica](historical-arithmetic.md)**: Sistemas numéricos no decimales, cálculo sexagesimal, fracciones egipcias, varillas chinas y métodos de interpolación en tablas.
* **[Soportes Computacionales](computational-media.md)**: Del estilete sobre arcilla al silicio: cómo la materia impone la lógica del cálculo.
* **[Bibliografía y Fuentes](bibliography.md)**: Catálogo exhaustivo de tratados clásicos, ediciones críticas y estudios modernos de historia de la computación.
