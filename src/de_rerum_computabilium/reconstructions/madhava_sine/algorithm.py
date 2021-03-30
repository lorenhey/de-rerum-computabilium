"""
Serie del seno de Madhava (escuela matemática de Kerala, siglo XIV).
Evalúa el desarrollo en serie de potencias del seno con escalado histórico.

Madhava's Sine Series (Kerala School of Mathematics, 14th Century).
Evaluates the Taylor expansion of Sine using historical scaling.
"""
import math
from de_rerum_computabilium.core.trace import Trace

def madhava_sine(arc_minutes: float, radius: float = 3437.75, terms: int = 5) -> Trace:
    """
    Calcula R * sin(arc/R) registrando la acumulación histórica de Madhava.
    Computes R * sin(arc/R) tracing Madhava's historical accumulation.
    """
    trace = Trace(
        method_name="Serie del seno de Madhava / Madhava Sine Series",
        historical_era="Kerala, siglo XIV (India) / 14th-Century Kerala (India)",
    )

    trace.add_step("init_geometry", [arc_minutes, radius], {"arc": arc_minutes, "R": radius}, cost=0)

    R_sin = 0.0
    current_term = arc_minutes
    R_sin += current_term

    trace.add_step("term_1", [arc_minutes], current_term, annotation="El primer término es directamente el arco / First term is simply the arc", cost=1)

    for i in range(1, terms):
        divisor = (2 * i) * (2 * i + 1)

        arc_sq = arc_minutes ** 2
        r_sq = radius ** 2

        step_val = (current_term * arc_sq) / r_sq / divisor
        current_term = -step_val

        R_sin += current_term

        trace.add_step(f"term_{i+1}", [arc_sq, r_sq, divisor], current_term, annotation=f"Acumular término {i+1} por iteración sucesiva / Accumulate term {i+1} via Horner-like iteration", cost=4)

    trace.add_step("final_sine", [], R_sin, annotation="Valor final calculado de R * sen / Final calculated R * Sine", cost=0)

    return trace

if __name__ == "__main__":
    t = madhava_sine(1800)
    print(t)
