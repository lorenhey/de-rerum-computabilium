"""
Método original de Newton para extracción de raíces (De analysi per aequationes, 1669).
Método de sustitución algebraica (anterior a la formulación diferencial moderna).

Newton's Original Root Method (De analysi per aequationes, 1669).
Algebraic substitution method (not the modern calculus version).
"""
import math
from de_rerum_computabilium.core.trace import Trace

def shift_polynomial(coeffs, a, trace, step_num):
    """
    Desplaza un polinomio P(x) a P(x + a).
    Shifts a polynomial P(x) to P(x + a).
    """
    n = len(coeffs)
    new_coeffs = [0.0] * n

    cost = 0
    for i in range(n):
        for k in range(i + 1):
            term = coeffs[i] * math.comb(i, k) * (a ** (i - k))
            new_coeffs[k] += term
            cost += 3

    trace.add_step(f"algebraic_expansion_step_{step_num}", [a], new_coeffs, annotation=f"Expandir algebraicamente P(var + {a}) / Expand P(var + {a}) algebraically", cost=cost)
    return new_coeffs

def newton_algebraic_method(initial_guess: float, iterations: int = 3) -> Trace:
    """
    Simula el método original de sustitución de Newton de 1669 para y^3 - 2y - 5 = 0.
    Simulates Newton's original 1669 substitution method for y^3 - 2y - 5 = 0.
    """
    trace = Trace(
        method_name="Método algebraico original de Newton / Newton's Original Algebraic Method",
        historical_era="Edad Moderna temprana (1669) / Early Modern (1669)",
    )

    coeffs = [-5.0, -2.0, 0.0, 1.0]

    trace.add_step("init_polynomial", [], coeffs, annotation="Coeficientes de y^3 - 2y - 5 = 0 / Coefficients of y^3 - 2y - 5 = 0", cost=0)

    current_coeffs = coeffs.copy()
    root = 0.0
    guess = initial_guess

    for i in range(1, iterations + 1):
        root += guess
        current_coeffs = shift_polynomial(current_coeffs, guess, trace, i)

        c0, c1 = current_coeffs[0], current_coeffs[1]

        raw_next = -c0 / c1 if c1 != 0 else 0
        trace.add_step(f"linear_truncation_{i}", [c0, c1], raw_next, annotation="Descartar términos de orden superior para hallar la siguiente corrección / Drop higher order terms to find next correction", cost=2)

        if raw_next != 0:
            mag = math.floor(math.log10(abs(raw_next)))
            factor = 10 ** (mag - 1)
            rounded = round(raw_next / factor) * factor
        else:
            rounded = 0

        trace.add_step(f"human_rounding_{i}", [raw_next], rounded, annotation="Redondear la corrección para mantener la aritmética manejable / Round correction for manageable arithmetic", cost=0)
        guess = rounded

    root += guess
    trace.add_step("final_sum", [], root, annotation="Sumar todas las correcciones / Sum all corrections", cost=1)

    return trace

if __name__ == "__main__":
    t = newton_algebraic_method(2.0, 3)
    print(t)
