"""
Logaritmos comunes de Henry Briggs (Arithmetica Logarithmica, 1624).
Calcula log10(x) extrayendo 54 raíces cuadradas sucesivas.

Briggs' Common Logarithms (Arithmetica Logarithmica, 1624).
Briggs calculated log10(x) by extracting the square root 54 times.
"""
import math
from de_rerum_computabilium.core.trace import Trace

def briggs_logarithm(x: float, iterations: int = 54) -> Trace:
    """
    Simula el cálculo de log10(x) de Briggs mediante raíces cuadradas repetidas:
    para t muy pequeño, log10(1 + t) ≈ t * M con M = log10(e).

    Simulates Briggs' calculation of log10(x) using repeated square roots:
    for very small t, log10(1 + t) ≈ t * M where M = log10(e).
    """
    trace = Trace(
        method_name="Logaritmos comunes de Briggs / Briggs' Common Logarithms",
        historical_era="Edad Moderna temprana (1624) / Early Modern (1624)",
    )

    trace.add_step("init", [x], x, annotation="Calcular log10(x) / Calculate log10(x)", cost=0)

    current_val = x

    for i in range(1, iterations + 1):
        current_val = math.sqrt(current_val)
        trace.add_step("extract_root", [], current_val, annotation=f"Extracción de raíz cuadrada {i} / Square root extraction {i}", cost=10)

    t = current_val - 1.0
    trace.add_step("subtract_one", [current_val], t, annotation="Restar 1 para obtener el incremento pequeño 't' / Subtract 1 to find the small increment 't'", cost=1)

    multiplier = 2**iterations
    trace.add_step("power_of_two", [iterations], multiplier, annotation="Multiplicador 2^54 para revertir las raíces sucesivas / 2^54 multiplier for reversing the root divisions", cost=0)

    M = 0.43429448190325182

    result = multiplier * t * M
    trace.add_step("final_multiplication", [multiplier, t, M], result, annotation="log10(x) = 2^54 * t * M", cost=1)

    return trace

if __name__ == "__main__":
    t = briggs_logarithm(2)
    print(t)
