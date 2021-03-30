"""
Multiplicación con regla de cálculo (siglos XVII-XX).
Simula el desplazamiento y la lectura visual sobre las escalas logarítmicas C y D.

Slide Rule Multiplication (17th-20th Century).
Simulates reading and manipulating a standard slide rule on scales C and D.
"""
import math
from de_rerum_computabilium.core.trace import Trace

def slide_rule_multiply(a: float, b: float) -> Trace:
    """
    Simula la multiplicación de a y b en una regla de cálculo (escalas C y D),
    con precisión mecánicamente limitada a unas 3 cifras significativas.

    Simulates multiplying a and b on a slide rule (C and D scales),
    with precision mechanically limited to about 3 significant digits.
    """
    trace = Trace(
        method_name="Multiplicación con regla de cálculo / Slide Rule Multiplication",
        historical_era="Siglos XVII-XX / 17th-20th Century",
    )

    trace.add_step("init_problem", [a, b], {"a": a, "b": b}, cost=0)

    def normalize(val):
        power = math.floor(math.log10(val))
        norm = val / (10 ** power)
        return norm, power

    norm_a, p_a = normalize(a)
    norm_b, p_b = normalize(b)

    trace.add_step("mental_normalization", [a, b], {"norm_a": norm_a, "norm_b": norm_b, "powers": p_a + p_b}, annotation="Cálculo mental para determinar el orden de magnitud / Mental arithmetic to find order of magnitude", cost=1)

    dist_a = math.log10(norm_a)
    dist_b = math.log10(norm_b)

    trace.add_step("align_c_index", [norm_a], dist_a, annotation="Alinear índice de escala C con 'a' en escala D / Move C index to 'a' on D scale", cost=1)

    total_dist = dist_a + dist_b
    if total_dist >= 1.0:
        total_dist -= 1.0
        p_b += 1
        trace.add_step("wrap_scale", [], total_dist, annotation="El cursor excede la escala; sumar +1 mentalmente al exponente / Cursor wraps around, mental +1 to power", cost=1)

    read_val = 10 ** total_dist

    read_val_rounded = round(read_val, 2)
    trace.add_step("read_cursor", [total_dist], read_val_rounded, annotation="Lectura visual sobre la escala D (precisión limitada) / Read value from D scale visually (limited precision)", cost=1)

    final_result = read_val_rounded * (10 ** (p_a + p_b))
    trace.add_step("apply_magnitude", [read_val_rounded, p_a + p_b], final_result, annotation="Aplicar el orden de magnitud a la lectura / Apply mental magnitude to reading", cost=1)

    return trace

if __name__ == "__main__":
    t = slide_rule_multiply(2.5, 3.2)
    print(t)
