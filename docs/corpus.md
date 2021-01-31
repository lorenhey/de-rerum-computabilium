# Corpus de Reconstrucciones Históricas

> *Veinte procedimientos computacionales que forjaron la civilización numérica, reconstruidos en su integridad procedural y material.*

---

## Índice Cronológico

1. [Raíz Cuadrada Babilónica (c. 1750 a.C.)](#1-raiz-cuadrada-babilonica-tablilla-ybc-7289)
2. [Multiplicación Egipcia por Duplicación (c. 1550 a.C.)](#2-multiplicacion-egipcia-papiro-rhind)
3. [Algoritmo de Euclides / Antifairesis (c. 300 a.C.)](#3-algoritmo-de-euclides-antifairesis)
4. [Método de Exhaución de Arquímedes para $\pi$ (c. 250 a.C.)](#4-metodo-de-exhaucion-de-arquimedes-para-pi)
5. [Raíz Cúbica de Jiuzhang Suanshu (c. Siglo I d.C.)](#5-raiz-cubica-de-jiuzhang-suanshu-kai-lifang-shu)
6. [Tabla de Cuerdas de Ptolomeo (c. 150 d.C.)](#6-tabla-de-cuerdas-de-ptolomeo-almagesto)
7. [Completamiento del Cuadrado de Al-Juarismi (c. 820 d.C.)](#7-completamiento-del-cuadrado-de-al-juarismi)
8. [Teorema de la Velocidad Media de Merton (c. 1330)](#8-teorema-de-la-velocidad-media-de-merton)
9. [Serie Infinita de Senos de Madhava (s. XIV)](#9-serie-infinita-de-senos-de-madhava-de-kerala)
10. [Suma Mecánica en Ábaco Suanpan (s. XIV)](#10-suma-mecanica-en-abaco-suanpan)
11. [Prostaféresis Trigonométrica (c. 1580s)](#11-prostaferesis-trigonometrica)
12. [Tablas de Logaritmos de John Napier (1614)](#12-tablas-de-logaritmos-de-john-napier)
13. [Logaritmos Decimales de Henry Briggs (1624)](#13-logaritmos-decimales-de-henry-briggs)
14. [Sustitución Algebraica de Newton (1669)](#14-sustitucion-algebraica-de-newton)
15. [Cálculo Analógico con Regla de Cálculo (s. XVII–XX)](#15-calculo-analogico-con-regla-de-calculo)
16. [Fábrica de Cálculo del Catastro de Prony (1790s)](#16-fabrica-de-calculo-del-catastro-de-prony)
17. [Máquina de Diferencias No. 2 de Babbage (1847–1849)](#17-maquina-de-diferencias-no-2-de-babbage)
18. [Quincunx de Francis Galton (1873)](#18-quincunx-de-francis-galton)
19. [Cálculo Manual de $\pi$ a 707 Cifras de William Shanks (1873)](#19-calculo-manual-de-pi-de-william-shanks)
20. [Hoja de Integración Numérica RK4 de Martin Kutta (1901)](#20-hoja-de-integracion-numerica-rk4-de-martin-kutta)

---

## 1. Raíz Cuadrada Babilónica (Tablilla YBC 7289)

* **Identificador CLI**: `babylonian-sqrt`
* **Época / Cultura**: Periodo Paleobabilónico (c. 1800–1600 a.C.).
* **Nivel de Evidencia**: **A** (Inscripción directa sobre la tablilla YBC 7289, Yale Babylonian Collection).
* **Soporte Original**: Arcilla fresca modelada a mano, grabada con estilete de caña cuneiforme biselado.

### Contexto y Mecánica Operativa
La tablilla muestra un cuadrado con sus diagonales y el número $30$ grabado en un lado. Sobre la diagonal figuran dos números sexagesimales flotantes:
$$1;24,51,10 \approx 1 + \frac{24}{60} + \frac{51}{3600} + \frac{10}{216000} = 1.41421296\dots$$
$$42;25,35 \approx 42.426388\dots = 30 \times \sqrt{2}$$

El algoritmo implementa la regla de la media aritmética entre una aproximación inicial $x_0$ y el cociente $S / x_0$ (lo que hoy llamamos incorrectamente "método de Herón" o Newton-Raphson):
$$x_{n+1} = \frac{1}{2}\left(x_n + \frac{S}{x_n}\right)$$
Partiendo de $x_0 = \frac{3}{2}$ en sexagesimal ($1;30$), dos iteraciones alcanzan una precisión de 6 cifras decimales con solo dos divisiones y dos promedios.

```bash
drc run babylonian-sqrt --mode trace
```

---

## 2. Multiplicación Egipcia (Papiro Rhind)

* **Identificador CLI**: `egyptian-multiplication`
* **Época / Cultura**: Reino Medio de Egipto, Dinastía XV (c. 1550 a.C., escriba Ahmose).
* **Nivel de Evidencia**: **A** (Papiro Rhind, Museo Británico, Problemas 69 a 78).
* **Soporte Original**: Papiro vegetal enrollado, escritura hierática trazada con pincel de junco y tintas negra y roja.

### Contexto y Mecánica Operativa
Los escribas egipcios no memorizaban tablas de multiplicar del 1 al 9. Su aritmética se basaba exclusivamente en **duplicaciones sucesivas** (multiplicación por 2) y sumas selectivas.

Para calcular $A \times B$:
1. Se abre una tabla de dos columnas: la columna izquierda comienza en $1$, la derecha en $A$.
2. Se duplican ambas columnas en cada renglón ($2 \to 2A$, $4 \to 4A$, $8 \to 8A$).
3. Se seleccionan mediante una marca oblicua ($\backslash$) los multiplicadores de la columna izquierda cuya suma sea igual a $B$ (descomposición implícita en potencias de 2, idéntica al registro de desplazamiento binario moderno).
4. Se suman los valores correspondientes de la columna derecha.

```bash
drc run egyptian-multiplication --mode trace
```

---

## 3. Algoritmo de Euclides (Antifairesis)

* **Identificador CLI**: `euclid-gcd`
* **Época / Cultura**: Grecia Helenística (c. 300 a.C.).
* **Nivel de Evidencia**: **A** (*Elementos*, Libro VII, Proposiciones 1 y 2; Libro X, Proposiciones 2 y 3).
* **Soporte Original**: Manuscrito sobre rollo de papiro, diagramas geométricos trazados con compás y regla en arena o tablas enceradas.

### Contexto y Mecánica Operativa
Euclides no formuló el algoritmo algebraicamente con la operación módulo ($a \pmod b$), sino como un procedimiento físico de conmensurabilidad de longitudes denominado **antifairesis** (*sustracción recíproca alternada*):
Dados dos segmentos de recta $AB$ y $CD$, se resta repetidamente el menor del mayor hasta obtener un resto menor que el divisor, y se intercambian los roles hasta que una medida encaje de forma exacta sin resto.

```bash
drc run euclid-gcd --mode trace
```

---

## 4. Método de Exhaución de Arquímedes para $\pi$

* **Identificador CLI**: `archimedes-pi`
* **Época / Cultura**: Siracusa, Grecia Helenística (c. 250 a.C.).
* **Nivel de Evidencia**: **A** (*Sobre la medida del círculo*, Proposición 3).
* **Soporte Original**: Papiro y demostraciones de geometría deductiva.

### Contexto y Mecánica Operativa
Arquímedes acotó rigurosamente la relación entre la circunferencia y el diámetro de un círculo inscribiendo y circunscribiendo polígonos regulares. Comenzando con un hexágono ($n=6$) y duplicando sucesivamente el número de lados cuatro veces ($12 \to 24 \to 48 \to 96$), calculó los perímetros poligonales mediante relaciones de recurrencia que exigían aproximar raíces cuadradas fraccionarias:
$$3\frac{10}{71} < \pi < 3\frac{1}{7} \quad (3.140845 < \pi < 3.142857)$$

```bash
drc run archimedes-pi --mode trace
```

---

## 5. Raíz Cúbica de Jiuzhang Suanshu (Kai Lifang Shu)

* **Identificador CLI**: `jiuzhang-cuberoot`
* **Época / Cultura**: Dinastía Han, China (c. Siglo I d.C.).
* **Nivel de Evidencia**: **A** (*Los Nueve Capítulos sobre el Arte Matemático*, Capítulo 4, Problemas 23 y 24).
* **Soporte Original**: Tablero de cómputo (*Suanpan* primitivo o tapete) sobre el que se disponían varillas de bambú rojas (positivas) y negras (negativas).

### Contexto y Mecánica Operativa
El algoritmo *Kai Lifang Shu* ("abrir el cubo") es una aplicación geométrica y posicional que anticipa en casi dos milenios el método de Ruffini-Horner. Descompone el volumen de un cubo $(a + b + c)^3$ identificando primero el orden de magnitud del dígito más significativo mediante bloques geométricos ($a^3$), restando su volumen del total y calculando el siguiente dígito $b$ dividiendo el resto entre la superficie de las tres caras ya formadas ($3a^2$).

```bash
drc run jiuzhang-cuberoot --mode trace
```

---

## 6. Tabla de Cuerdas de Ptolomeo (Almagesto)

* **Identificador CLI**: `ptolemy-chords`
* **Época / Cultura**: Alejandría Romana (c. 150 d.C., Claudio Ptolomeo).
* **Nivel de Evidencia**: **A** (*Syntaxis Mathematica / Almagesto*, Libro I, Capítulo 10).
* **Soporte Original**: Manuscrito astronómico en papiro/pergamino, sistema sexagesimal de partes ($R = 60^p$).

### Contexto y Mecánica Operativa
La *Tabla de Cuerdas* ($\text{crd}\,\alpha = 2R \sin(\alpha/2)$) fue la primera tabla trigonométrica sistemática de la historia, calculada a intervalos de medio grado ($0.5^\circ$) con tres posiciones sexagesimales de precisión (equivalente a 5 decimales modernos). Ptolomeo dedujo el teorema que lleva su nombre para cuadriláteros cíclicos, formuló las identidades de adición y sustracción de cuerdas, y utilizó una ingeniosa interpolación cuadrática para el valor de $0.5^\circ$.

```bash
drc run ptolemy-chords --mode trace
```

---

## 7. Completamiento del Cuadrado de Al-Juarismi

* **Identificador CLI**: `alkhwarizmi-quadratic`
* **Época / Cultura**: Bagdad, Casa de la Sabiduría (c. 820 d.C., Muhammad ibn Musa al-Juarismi).
* **Nivel de Evidencia**: **A** (*Al-Kitāb al-mukhtaṣar fī ḥisāb al-jabr wal-muqābala*).
* **Soporte Original**: Manuscrito en árabe clásico; álgebra retórica sin signos modernos de igualdad ($+$ o $=$).

### Contexto y Mecánica Operativa
Al-Juarismi clasificó las ecuaciones cuadráticas en seis casos canónicos. Para la forma "cuadrados y raíces iguales a números" ($x^2 + bx = c$), demostró la solución dividiendo el coeficiente lineal $b$ en cuatro rectángulos iguales adosados a los cuatro lados de un cuadrado central de lado $x$, "completando" las cuatro esquinas con cuatro cuadrados de área $(b/4)^2$, o con dos rectángulos de $(b/2)$ sobre dos lados, fundamentando geométricamente la raíz:
$$x = \sqrt{\left(\frac{b}{2}\right)^2 + c} - \frac{b}{2}$$

```bash
drc run alkhwarizmi-quadratic --mode trace
```

---

## 8. Teorema de la Velocidad Media de Merton

* **Identificador CLI**: `merton-mean-speed`
* **Época / Cultura**: Merton College, Oxford (c. 1330s, William Heytesbury, Richard Swineshead).
* **Nivel de Evidencia**: **B** (*Regulae solvendi sophismata*, Tratado de cinemática escolástica).
* **Soporte Original**: Pergamino manuscrito en latín escolástico medieval con glosas marginales.

### Contexto y Mecánica Operativa
El *Teorema de Merton* formuló por primera vez en la historia de la física que un cuerpo animado con movimiento uniformemente difome (aceleración constante) recorre en un tiempo $t$ la misma distancia que un cuerpo que se desplaza a velocidad constante igual a la media aritmética entre la velocidad inicial y la final:
$$s = \frac{v_0 + v_f}{2} \cdot t$$
Nuestra reconstrucción computa numéricamente la sumación de impulsos en intervalos infinitesimales discretos, recreando las demostraciones analíticas del siglo XIV previas a Galileo.

```bash
drc run merton-mean-speed --mode trace
```

---

## 9. Serie Infinita de Senos de Madhava de Kerala

* **Identificador CLI**: `madhava-sine`
* **Época / Cultura**: Escuela de Astronomía y Matemáticas de Kerala, India (c. Siglo XIV).
* **Nivel de Evidencia**: **B** (Textos atribuidos a Madhava preservados en el *Yuktibhāṣā* de Jyeṣṭhadeva).
* **Soporte Original**: Hojas de palma (*ola*) grabadas con estilete de hierro y tintadas con hollín.

### Contexto y Mecánica Operativa
Tres siglos antes de Isaac Newton y James Gregory, Madhava dedujo las series infinitas de potencias para el seno, el coseno y el arco tangente. Empleó unidades angulares de arco (*chapa*) y computó coeficientes mediante correcciones sucesivas de diferencias de orden superior:
$$\sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots$$
La reconstrucción evalúa la convergencia término a término contrastando el trabajo operacional del escriba indio frente a la librería científica moderna.

```bash
drc run madhava-sine --mode trace
```

---

## 10. Suma Mecánica en Ábaco Suanpan

* **Identificador CLI**: `suanpan-addition`
* **Época / Cultura**: Dinastía Ming, China (c. Siglo XIV–XVI).
* **Nivel de Evidencia**: **A** (Tratado *Suanfa Tongzong* de Cheng Dawei, 1592).
* **Soporte Original**: Marco de madera con alambres paralelos, separador longitudinal (*Liang*), 2 cuentas superiores (valor 5 cada una) y 5 cuentas inferiores (valor 1 cada una) por varilla (configuración 2:5).

### Contexto y Mecánica Operativa
El Suanpan es una máquina analógica-digital de memoria cinemática. La reconstrucción emula el registro de estado de cada varilla, los versos nemotécnicos tradicionales de adición y la gestión física de los acarreos biquinarios, computando el número exacto de movimientos de dedos requeridos para sumar columnas de cifras contables.

```bash
drc run suanpan-addition --mode trace
```

---

## 11. Prostaféresis Trigonométrica

* **Identificador CLI**: `prosthaphaeresis`
* **Época / Cultura**: Sacro Imperio Romano Germánico / Dinamarca (c. 1580s, Paul Wittich, Jost Bürgi, Tycho Brahe).
* **Nivel de Evidencia**: **A** (Manuscritos observacionales de Uraniborg).
* **Soporte Original**: Tablas de senos a 7 y 8 decimales, hojas de cálculo astronómico a pluma.

### Contexto y Mecánica Operativa
Antes de la invención de los logaritmos, multiplicar dos números de 6 u 8 cifras demandaba hasta un cuarto de hora de cálculo propenso a errores. La prostaféresis aprovechó las fórmulas trigonométricas de producto a suma atribuidas a Werner y Clavius:
$$\cos \alpha \cdot \cos \beta = \frac{1}{2}\left[\cos(\alpha - \beta) + \cos(\alpha + \beta)\right]$$
Los astrónomos normalizaban los dos factores como senos o cosenos, buscaban sus ángulos en tablas, sumaban y restaban los ángulos y calculaban la media de dos valores de tabla, eludiendo por completo la multiplicación larga.

```bash
drc run prosthaphaeresis --mode trace
```

---

## 12. Tablas de Logaritmos de John Napier

* **Identificador CLI**: `napier-logarithm`
* **Época / Cultura**: Merchiston, Escocia (1614 / 1619).
* **Nivel de Evidencia**: **A** (*Mirifici Logarithmorum Canonis Descriptio*, 1614; *Constructio*, 1619).
* **Soporte Original**: Libros de cálculo manual encuadernados; tablas con radio $10^7$ impresas en Edimburgo.

### Contexto y Mecánica Operativa
Napier concibió los logaritmos mediante una cinemática continua de dos partículas móviles: una a velocidad uniforme y otra a velocidad proporcional a la distancia que le resta por recorrer. Para eludir los decimales, fijó el seno total en $10^7$ y construyó tres tablas fundamentales de progresiones geométricas por sustracciones repetidas:
$$x_{n+1} = x_n - \frac{x_n}{10^7}$$
Nuestra reconstrucción genera la *Primera Tabla* (101 números consecutivos) computando cada resta escalonada y verificando las interpolaciones del barón escocés.

```bash
drc run napier-logarithm --mode trace
```

---

## 13. Logaritmos Decimales de Henry Briggs

* **Identificador CLI**: `briggs-logarithm`
* **Época / Cultura**: Gresham College, Londres (1624).
* **Nivel de Evidencia**: **A** (*Arithmetica Logarithmica*, Londres, 1624).
* **Soporte Original**: Folio de 300 páginas con tablas de 14 dígitos decimales para enteros del 1 al 20,000 y del 90,000 al 100,000.

### Contexto y Mecánica Operativa
Tras reunirse con Napier, Briggs propuso la base 10 con $\log_{10}(1) = 0$ y $\log_{10}(10) = 1$. Para calcular el logaritmo de un número primo, Briggs ejecutaba hasta **54 extracciones sucesivas de raíz cuadrada** a mano con 32 decimales para aproximar $\sqrt{\dots\sqrt{x}}$, calculando luego el logaritmo por proporciones directas gracias al límite:
$$\lim_{n \to \infty} 2^n \left(\sqrt[2^n]{x} - 1\right) = \ln x$$

```bash
drc run briggs-logarithm --mode trace
```

---

## 14. Sustitución Algebraica de Newton

* **Identificador CLI**: `newton-algebraic`
* **Época / Cultura**: Cambridge, Inglaterra (1669).
* **Nivel de Evidencia**: **A** (*De analysi per aequationes numero terminorum infinitas*).
* **Soporte Original**: Manuscrito universitario circulado entre Barrow y Collins.

### Contexto y Mecánica Operativa
En lugar de la fórmula diferencial moderna $x_{n+1} = x_n - f(x_n)/f'(x_n)$, Newton resolvía ecuaciones polinómicas (como $y^3 - 2y - 5 = 0$) mediante sustituciones algebraicas escalonadas. Fijaba $y = 2 + p$, expandía el polinomio, despreciaba las potencias superiores de $p$, resolvía para $p$, fijaba $p = 0.1 + q$, y reiteraba algebraicamente, generando coeficientes numéricos en cada nivel.

```bash
drc run newton-algebraic --mode trace
```

---

## 15. Cálculo Analógico con Regla de Cálculo

* **Identificador CLI**: `slide-rule`
* **Época / Cultura**: Europa / Global (Siglos XVII–XX, Oughtred, Mannheim).
* **Nivel de Evidencia**: **A** (Modelos estandarizados de celuloide sobre madera de caoba).
* **Soporte Original**: Cuerpo rígido con reglilla deslizante central y cursor con hilo reticular de vidrio.

### Contexto y Mecánica Operativa
La regla de cálculo convierte la suma mecánica de distancias espaciales en la multiplicación matemática de valores numéricos gracias a la propiedad $\log(ab) = \log a + \log b$. Nuestra reconstrucción modela el error de lectura por paralaje humano ($\pm 0.1\%$ a $\pm 0.2\%$), la longitud nominal de la escala (25 cm) y las interpolaciones visuales del cursor en las escalas C y D.

```bash
drc run slide-rule --mode trace
```

---

## 16. Fábrica de Cálculo del Catastro de Prony

* **Identificador CLI**: `prony-cadastre`
* **Época / Cultura**: París, Francia Revolucionaria (1790s).
* **Nivel de Evidencia**: **A** (*Tables du Cadastre*, Bibliothèque de l'Observatoire de Paris).
* **Soporte Original**: Formularios de papel pautado impresos en tipografía, carpetas de control y verificación por cuadernos.

### Contexto y Mecánica Operativa
El modelo sociotécnico de Gaspard de Prony que inspiró a Babbage. Los calculadores de Nivel 3 ejecutaban únicamente adiciones sobre un esquema de diferencias finitas de sexto orden:
$$f(x + h) = f(x) + \Delta f(x)$$
Nuestra reconstrucción simula la cuadrícula de trabajo del calculador de base, computando columnas completas a partir de diferencias iniciales y detectando la propagación binomial de errores por redondeo.

```bash
drc run prony-cadastre --mode trace
```

---

## 17. Máquina de Diferencias No. 2 de Babbage

* **Identificador CLI**: `babbage-engine`
* **Época / Cultura**: Londres, Inglaterra victoriana (1847–1849).
* **Nivel de Evidencia**: **A** (Planos originales de Babbage, reconstrucción física operativa en el Science Museum de Londres, 1991–2002).
* **Soporte Original**: 8,000 piezas mecánicas de bronce y acero fundido, 2.6 toneladas métricas, 3 metros de altura.

### Contexto y Mecánica Operativa
La máquina computa polinomios de hasta séptimo grado con 31 cifras de precisión decimal mediante el método de las diferencias finitas. Consta de dos fases por ciclo de manivela:
1. **Fase de Adición**: Suma simultánea de las columnas pares sobre las impares, y luego impares sobre pares.
2. **Fase de Acarreo**: Sistema de campana y palanca espiral que propaga los acarreos decimales sucesivamente en sentido ascendente.
Nuestra reconstrucción implementa el ciclo mecánico exacto de levas y enclavamientos.

```bash
drc run babbage-engine --mode trace
```

---

## 18. Quincunx de Francis Galton

* **Identificador CLI**: `galton-quincunx`
* **Época / Cultura**: Londres, Inglaterra (1873).
* **Nivel de Evidencia**: **A** (*Natural Inheritance*, 1889).
* **Soporte Original**: Caja vertical de madera con frente de vidrio, matriz triangular de clavos de bronce y compartimentos de recolección en la base.

### Contexto y Mecánica Operativa
El Quincunx es un computador analógico estocástico que demuestra empíricamente el Teorema Central del Límite. Pequeñas municiones de plomo caen por gravedad rebotando con probabilidad simétrica $p = 0.5$ hacia la izquierda o la derecha en cada nivel de clavos, acumulándose en los cajones inferiores para formar una curva de distribución normal gaussiana:
$$P(k) = \binom{n}{k} \left(\frac{1}{2}\right)^n$$

```bash
drc run galton-quincunx --mode trace
```

---

## 19. Cálculo Manual de $\pi$ de William Shanks

* **Identificador CLI**: `shanks-pi`
* **Época / Cultura**: Houghton-le-Spring, Durham, Inglaterra (1873).
* **Nivel de Evidencia**: **A** (Comunicaciones a la *Royal Society of London*).
* **Soporte Original**: Manuscritos de cálculo aritmético manual en papel de trapo, tinta ferrogálica.

### Contexto y Mecánica Operativa
Durante más de quince años, William Shanks calculó manualmente el valor de $\pi$ hasta 707 cifras decimales empleando la fórmula de Machin:
$$\frac{\pi}{4} = 4 \arctan\left(\frac{1}{5}\right) - \arctan\left(\frac{1}{239}\right)$$
En 1944, D. F. Ferguson demostró con calculadora mecánica que Shanks cometió un error de cálculo en el decimal 528 (olvidó un término de acarreo), invalidando todos los guarismos subsiguientes. Nuestra reconstrucción replica tanto la progresión correcta de Machin como el punto exacto de la errata humana de Shanks.

```bash
drc run shanks-pi --mode trace
```

---

## 20. Hoja de Integración Numérica RK4 de Martin Kutta

* **Identificador CLI**: `runge-kutta`
* **Época / Cultura**: Aquisgrán / Stuttgart, Alemania (1901).
* **Nivel de Evidencia**: **A** (*Zeitschrift für Mathematik und Physik*, 46, 1901).
* **Soporte Original**: Formularios impresos para ingenieros con columnas pautadas de diferencias y coeficientes ponderados.

### Contexto y Mecánica Operativa
Martin Kutta generalizó el esquema de Carl Runge creando el célebre método de cuarto orden (RK4) para la integración numérica de ecuaciones diferenciales ordinarias $dy/dx = f(x, y)$:
$$k_1 = h f(x_n, y_n), \quad k_2 = h f\left(x_n + \frac{h}{2}, y_n + \frac{k_1}{2}\right)$$
$$k_3 = h f\left(x_n + \frac{h}{2}, y_n + \frac{k_2}{2}\right), \quad k_4 = h f(x_n + h, y_n + k_3)$$
$$y_{n+1} = y_n + \frac{1}{6}(k_1 + 2k_2 + 2k_3 + k_4)$$
Nuestra reconstrucción modela el formulario de cálculo manual de Kutta de 1901, contabilizando las evaluaciones funcionales y sumas ponderadas por paso de integración.

```bash
drc run runge-kutta --mode trace
```
