# Metodología y Motor de Trazas

> *"El método no es un dogma, sino una disciplina de transparencia: documentar lo comprobado, aislar lo inferido y cuantificar lo ejecutado."*

---

## 1. Niveles de Certeza Reconstructiva

Las fuentes históricas de la ciencia difieren radicalmente en su grado de especificidad algorítmica. Un texto cuneiforme babilónico puede limitarse a presentar un ejercicio concreto con sus números sin enunciar la regla abstracta; un tratado renacentista puede exponer una tabla terminada sin detallar la fórmula de interpolación; un matemático victoriano puede haber publicado únicamente el resultado final tras quince años de trabajo en solitario.

Para garantizar la integridad académica del proyecto, clasificamos cada reconstrucción en una escala de cuatro niveles de evidencia:

```
┌─────────────────────────────────────────────────────────────────────────────┐
│ NIVEL A: Reconstrucción Directa de Fuente Primaria                          │
│ El procedimiento está descrito paso a paso en el manuscrito original        │
│ y puede codificarse de forma casi literal.                                   │
├─────────────────────────────────────────────────────────────────────────────┤
│ NIVEL B: Procedimiento Reconstruido de Contexto                             │
│ El método matemático general es indudable, pero ciertos detalles            │
│ operativos menores (como redondeos intermedios) deben deducirse del contexto.│
├─────────────────────────────────────────────────────────────────────────────┤
│ NIVEL C: Reconstrucción Analítica Plausible                                 │
│ La matemática subyacente es conocida, pero la secuencia procedural          │
│ exacta se ha perdido; se implementa un flujo de trabajo históricamente fiel.│
├─────────────────────────────────────────────────────────────────────────────┤
│ NIVEL D: Implementación Experimental Hipotética                             │
│ Reconstrucción basada en evidencia fragmentaria para contrastar cómo        │
│ *pudo* haberse resuelto materialmente un cálculo determinado.               │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 2. La Arquitectura del Motor de Trazabilidad (`Trace Engine`)

El núcleo de *DE RERUM COMPUTABILIUM* no es simplemente devolver un número flotante, sino emitir una **auditoría completa del esfuerzo de cálculo**.

Cada algoritmo instancia un objeto `Trace` que registra secuencialmente objetos `Step`:

```python
class Step(BaseModel):
    step_number: int
    operation: str          # 'add', 'sub', 'mul', 'div', 'lookup', 'shift'
    operands: list[Any]     # Factores, dividendos o entradas históricas
    result: Any             # Resultado intermedio con su precisión de época
    cost: int               # Ponderación de esfuerzo operacional
    notes: str = ""         # Comentario histórico contextual
```

### Ponderación de Costes Operacionales

No todas las operaciones aritméticas demandan la misma energía a un calculador humano o a un mecanismo de levas. Adoptamos una matriz de ponderación basada en estudios de ergonomía cognitiva histórica:

| Operación | Coste Relativo | Justificación Histórica |
| :--- | :---: | :--- |
| **Suma / Resta ($+,-$)** | **1** | Operación mental directa; baja probabilidad de error con acarreo simple. |
| **Desplazamiento ($\times 10, \times 60$)** | **1** | Mover varillas en el tablero o correr una columna en el papel. |
| **Consulta en Tabla (`lookup`)** | **3** | Abrir tomo encuadernado, buscar página, fila y columna, interpolar visualmente. |
| **Multiplicación corta ($\times d$)** | **4** | Multiplicación de un número largo por un solo dígito decimal. |
| **Multiplicación general ($\times$)** | **10** | Algoritmo en celosía o por cuadrícula; múltiples productos parciales y sumas. |
| **División larga ($\div$)** | **15** | Estimación por tanteo del cociente, productos parciales y restas sucesivas. |
| **Extracción de raíz ($\sqrt{\cdot}$)** | **25** | Procedimiento iterativo de alta complejidad con dobles productos. |

Al concluir la ejecución, el método `trace.total_cost()` devuelve el valor consolidado de unidades de trabajo histórico consumidas.

---

## 3. Protocolo de Validación Numérica

Cada reconstrucción en `src/de_rerum_computabilium/reconstructions/` incluye pruebas unitarias automatizadas (`pytest`) que contrastan tres vectores:

1. **El Valor Documentado en la Fuente**:  
   El guarismo exacto que aparece impreso o grabado en el artefacto histórico original (p. ej. $1;24,51,10$ en la tablilla YBC 7289, equivalente a $1.41421296\dots$).
2. **El Valor de la Simulación Histórica**:  
   El resultado derivado de ejecutar estrictamente el código procedural con la aritmética histórica emulada.
3. **El Valor del Reloj Moderno**:  
   El valor analítico calculado mediante librerías científicas contemporáneas (`math`, `numpy`, `scipy` o `decimal` con 100 dígitos de precisión).

### Declaración de Discrepancias

Cuando la simulación histórica discrepa del valor publicado en la fuente primaria, se aplica el principio de no intervención correctiva:

$$\text{Error Histórico} = |V_{\text{fuente}} - V_{\text{simulado}}|$$
$$\text{Error Absoluto del Método} = |V_{\text{simulado}} - V_{\text{analítico}}|$$

Las divergencias se documentan explícitamente en el corpus para identificar si se debieron a:
- Una errata del cajista de imprenta o del copista del manuscrito.
- Una convención de redondeo o truncamiento local no declarada en el texto.
- Una limitación geométrica o dimensional inherente al soporte físico de la época.
