# Soportes Físicos y Medios de Computación

> *"La mente piensa con herramientas; cuando el soporte cambia, cambia la propia naturaleza de lo computable."*

---

## 1. La Arqueología de los Medios Computacionales

La informática moderna tiende a reducir la historia del hardware a una rápida sucesión de tubos de vacío, transistores de germanio y circuitos integrados de silicio. Sin embargo, durante más de cuatro milenios, la humanidad desarrolló una sofisticada panoplia de **medios físicos de computación** que determinaron qué problemas podían plantearse y cuáles resultaban materialmente irresolubles.

---

## 2. Los Soportes Primarios de la Memoria Numérica

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ CRONOLOGÍA DE LOS SOPORTES COMPUTACIONALES                                  │
├─────────────────────────────────────────────────────────────────────────────┤
│ c. 2500 a.C.  Arcilla cuneiforme y estilete de caña (Mesopotamia)           │
│ c. 1800 a.C.  Papiro, tinta de carbón y caligrafía hierática (Egipto)       │
│ c. 500 a.C.   Tablero de arena (*abax*) y piedras de conteo (*calculi*)     │
│ c. 200 a.C.   Varillas de bambú (*chousuan*) sobre tapete reticulado (China)│
│ c. 1000 d.C.  Hojas de palma (*ola*) grabadas con estilete metálico (India) │
│ c. 1400 d.C.  Cuerdas de alpaca con nudos posicionales (*Quipu* inca)      │
│ c. 1500 d.C.  Ábaco de marco de madera y cuentas biquinarias (*Suanpan*)    │
│ c. 1620 d.C.  Regla de cálculo deslizante con escalas logarítmicas          │
│ c. 1670 d.C.  Tambor dentado escalonado de bronce (Leibniz)                │
│ c. 1790 d.C.  Formularios impresos normalizados de oficina (Prony)          │
│ c. 1840 d.C.  Torres de ruedas de diferencias mecánicas (Babbage)           │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Análisis Comparativo de Soportes

### A. La Arcilla Húmeda: Cómputo por Incisión Plástica
* **Materia**: Arcilla aluvial de los ríos Tigris y Éufrates, estilete de caña de sección triangular.
* **Ergonomía Operativa**: El soporte impone un tiempo límite: el escriba debe completar el cálculo antes de que la arcilla comience a secarse y endurecerse. Una vez cocida al sol o al horno, la memoria se vuelve casi indestructible (razón por la cual conservamos más de 500.000 tablillas intactas).
* **Restricción Lógica**: Difícil de borrar o enmendar; los cálculos intermedios debían realizarse en tablillas auxiliares de descarte ("borradores de arcilla") y transcribir únicamente el resultado final limpio a la tablilla definitiva.

### B. El Papiro y el Pergamino: La Memoria Lineal Flexible
* **Materia**: Médula de la planta *Cyperus papyrus* encolada en capas cruzadas o piel de ternera tratada con cal.
* **Ergonomía Operativa**: Permite textos extensos enrollados en volúmenes. La escritura con cálamo de caña y tinta vegetal o ferrogálica permite trazar diagramas geométricos continuos y tablas con columnas paralelas.
* **Restricción Lógica**: Soporte caro. Los escribas comprimían la notación matemática al máximo, utilizando abreviaturas extremas, fracciones unitarias y tablas de consulta rápida para ahorrar espacio.

### C. El Tablero de Varillas (*Chousuan*): La Matriz Dinámica
* **Materia**: Cientos de pequeñas varillas de bambú, madera de sándalo o hueso, dispuestas sobre una estera de seda cuadriculada.
* **Ergonomía Operativa**: Es el primer medio computacional puramente de **memoria de lectura y escritura (RAM física)**: las varillas se mueven, se reagrupan, se sustituyen y se borran con una velocidad asombrosa.
* **Restricción Lógica**: Volátil; al finalizar el cálculo no queda registro permanente de los pasos intermedios, únicamente la configuración final sobre la mesa.

### D. El *Quipu* Andino: La Matriz Textil Tridimensional
* **Materia**: Fibras retorcidas de lana de alpaca o algodón teñidas en una paleta cromática reglamentada.
* **Ergonomía Operativa**: Sistema posicional decimal puro sin escritura fonética. El nudo simple (1 al 9 en posiciones de decenas o centenas), el nudo largo (unidades) y el nudo en ocho representan datos cuantitativos, mientras que el color, la dirección de torsión (S o Z) y la jerarquía de cuerdas secundarias codifican la categoría administrativa o fiscal.
* **Restricción Lógica**: Memoria de almacenamiento no volátil de altísima densidad y portabilidad extrema en terrenos montañosos, pero inadecuado para operaciones aritméticas directas (que se ejecutaban en la *yupana* de piedra).

---

## 4. La Era de las Tablas Impresas: La Interfaz de Usuario en Papel

Con la imprenta de tipos móviles, el libro se convirtió en el principal periférico de cómputo de la humanidad. Una tabla de logaritmos de 10 cifras como la de **Adriaan Vlacq (1628)** o las *Tablas Trigonométricas* de **Georg von Vega (1797)** eran herramientas de alta tecnología:

* **Tipografía Funcional**: Uso de tipos de plomo con alturas de cifra no uniformes (*números elzevirianos*) para facilitar la lectura horizontal sin desviar la vista de renglón.
* **Ergonomía Visual**: Márgenes milimétricos, líneas guía en blanco cada cinco renglones y cuadros de *Partes Proporcionales* (P.P.) en el costado derecho para interpolar sin cambiar de página.
* **El Peligro del Cajista**: Un solo tipo de plomo colocado al revés o una mota de polvo en la tinta podía convertir un cálculo balístico en un desastre o hacer encallar un buque de la Royal Navy. De allí nació la obsesión victoriana de Babbage por conectar directamente la máquina de calcular a un mecanismo de estampación de matrices de imprenta estereotípica de plomo fundido.

---

## 5. El Salto al Mecanismo: De la Leva a la CPU

La transición de los soportes inertes (papel, arcilla) a los soportes dinámicos (ruedas de Ginebra, engranajes escalonados de Leibniz, levas de Babbage) representó el nacimiento del autómata de cálculo:

1. **La Representación del Número en Ángulo**:  
   Un dígito decimal deja de ser una grafía y pasa a ser una posición angular discreta ($\frac{360^\circ}{10} = 36^\circ$ por diente).
2. **El Problema del Acarreo**:  
   Sumar $1$ a $9999$ requiere levantar simultáneamente cuatro resortes de acarreo. En un tren puramente mecánico sin amortiguación, el par resistente necesario para girar la manivela crece de forma intolerable. Babbage resolvió esto mediante el **acarreo anticipado en espiral** (*anticipating carriage*), propagando el esfuerzo de manera secuencial a lo largo de un eje helicoidal.

La computación contemporánea en silicio es la heredera directa de esta lucha material: hemos sustituido el latón por el silicio dopado y el movimiento de levas por la conmutación de electrones a través de barreras de potencial, pero las leyes de conservación, la disipación térmica y la gestión de la latencia siguen siendo ineludiblemente materiales.
