# Aritmética Histórica y Sistemas de Representación

> *"El número no es una abstracción platónica aislada: está modelado por los dedos de la mano, la textura del soporte y las reglas mecánicas del cálculo."*

---

## 1. La Notación Sexagesimal Posicional Babilónica

La civilización mesopotámica en el periodo paleobabilónico (c. 2000–1600 a.C.) desarrolló el primer sistema de numeración **estrictamente posicional** de la historia humana, basado en la base 60.

### Estructura y Ausencia de Coma Fija

A diferencia de nuestro sistema decimal con punto o coma explícita, los escribas babilónicos no marcaban la posición del orden cero. La secuencia cuneiforme:

$$1;24,51,10$$

podía representar tanto:
$$1 + \frac{24}{60} + \frac{51}{3600} + \frac{10}{216000} \approx 1.414213$$
como:
$$1 \times 60 + 24 + \frac{51}{60} + \frac{10}{3600} \approx 84.8535$$

El orden de magnitud absoluto debía inferirse del contexto físico del problema (área de un campo, volumen de un dique o interés de un préstamo de grano).

### La División como Multiplicación por el Recíproco

En Babilonia, la división no existía como operación primaria autónoma. Dividir $A$ entre $B$ se ejecutaba buscando el **recíproco** $\bar{B} = \frac{1}{B}$ en tablas cerámicas normalizadas y multiplicando luego $A \times \bar{B}$.

Un número $B$ es "regular" en base 60 si sus únicos factores primos son 2, 3 y 5:

$$B = 2^\alpha \cdot 3^\beta \cdot 5^\gamma$$

Para los números regulares, el recíproco es una fracción sexagesimal finita. Para los números irregulares (que contienen factores primos como 7, 11 o 13), los escribas recurrían a ingeniosas aproximaciones fraccionarias por acotamiento.

---

## 2. Las Fracciones Unitarias Egipcias

La matemática del Antiguo Egipto (documentada en el *Papiro Rhind* y el *Papiro de Moscú*, c. 1850–1550 a.C.) concebía las partes fraccionarias exclusivamente como **fracciones unitarias** (inversos de números enteros con numerador 1, denotadas por el jeroglífico de la boca $\bar{R}$):

$$\frac{1}{n} = \bar{n}$$

La única excepción permitida era la fracción $\frac{2}{3}$.

### La Tabla $2/n$

Cualquier fracción con numerador mayor que 1 debía descomponerse en una suma de fracciones unitarias estrictamente distintas entre sí. El inicio del *Papiro Rhind* contiene la célebre **Tabla de $2/n$**, que descompone todas las fracciones con numerador 2 y denominadores impares desde 3 hasta 101:

$$\frac{2}{5} = \frac{1}{3} + \frac{1}{15}$$
$$\frac{2}{7} = \frac{1}{4} + \frac{1}{28}$$
$$\frac{2}{97} = \frac{1}{56} + \frac{1}{679} + \frac{1}{776}$$

Esta exigencia formal convertía la aritmética fraccionaria en un arte combinatorio riguroso, evitando acumulaciones de error por redondeo arbitrario.

---

## 3. Varillas de Cómputo Chinas (*Chousuan*) y Números Negativos

Desde la dinastía Han (c. Siglo II a.C.), los matemáticos chinos utilizaron un tablero cuadriculado sobre el que disponían **varillas de cálculo** (*suance*) de bambú, hueso o marfil.

```
Dígito:     1      2      3      4      5      6      7      8      9
Vertical:   │      ││     │││    ││││   │││││  ┬      ┬│     ┬││    ┬│││
Horizontal: ─      ══     ═══    ════   ═════  ┴      ┴─     ┴══    ┴═══
```

### Alternancia Vertical y Horizontal

Para evitar confusiones visuales entre columnas adyacentes sin necesidad de un símbolo explícito para el cero, se alternaban las posiciones:
* Las unidades, centenas y decenas de millar se disponían en posición **vertical**.
* Las decenas, millares y centenas de millar se disponían en posición **horizontal**.
* Un espacio vacío en la cuadrícula representaba el valor cero.

### La Primera Aritmética de Números Negativos

En el tratado *Jiuzhang Suanshu*, los matemáticos chinos formularon las reglas completas de los signos ("rojo es positivo, negro es negativo") para la resolución de sistemas de ecuaciones lineales mediante eliminación gaussiana sobre el tablero, casi dos milenios antes de su formalización en Occidente.

---

## 4. El Arte de la Interpolación sobre Tablas Impresas

Entre 1500 y 1950, la mayor parte del cálculo de ingeniería, náutica y astronomía se apoyó en **tablas impresas** (efemérides astronómicas, tablas de artillería, tablas de logaritmos de 7 a 10 decimales).

Ninguna tabla podía registrar todos los números reales continuos. El cálculo descansaba en técnicas de **interpolación**:

### Interpolación Lineal y Partes Proporcionales

Dada una función tabulada $f(x)$ para valores discretos con paso $h$, el valor intermedio para $x + \theta h$ ($0 < \theta < 1$) se obtenía mediante:

$$f(x + \theta h) \approx f(x) + \theta \cdot \Delta f(x)$$

donde $\Delta f(x) = f(x + h) - f(x)$ era la *diferencia primera*, frecuentemente tabulada en una columna lateral rotulada como **P.P.** (*partes proporcionales*).

### El Método de las Diferencias Finitas y Detección de Erratas

Para funciones de curvatura pronunciada, los calculadores recurrían a las diferencias de orden superior:

$$\Delta^2 f(x) = \Delta f(x + h) - \Delta f(x)$$
$$\Delta^3 f(x) = \Delta^2 f(x + h) - \Delta^2 f(x)$$

La tabla de diferencias permitía un control de calidad extraordinario: **una sola errata tipográfica en un valor de $f(x)$ se propaga en la columna de diferencias siguiendo los coeficientes binomiales de Pascal con signos alternados** ($\pm 1, \mp 3, \pm 3, \mp 1$), haciendo que un error tipográfico diminuto resulte escandalosamente visible para el inspector de la imprenta.

---

## 5. Aritmética de Punto Fijo Pre-IEEE-754

El estándar IEEE-754 de coma flotante (1985) homogeneizó el cálculo contemporáneo, pero impuso una abstracción que borra la gestión manual del exponente.

Históricamente, los astrónomos e ingenieros gestionaban la escala mediante **aritmética de punto fijo**:
* Napier fijó el radio del seno en $10^7$ (diez millones) para que los valores de las funciones trigonométricas fuesen números enteros de siete dígitos, evitando fracciones decimales.
* Ptolomeo fijó el radio en 60 partes ($60^p$), subdividido en 60 minutos ($'$) y 60 segundos ($''$).
* Babbage diseñó su motor con registros mecánicos de 31 dígitos decimales y una posición de coma fija seleccionable manualmente antes de iniciar la corrida de manivela.

Comprender la aritmética histórica es reconocer que la precisión nunca fue un parámetro abstracto, sino el compromiso físico entre el espacio del soporte y el límite de fatiga de los ojos humanos.
