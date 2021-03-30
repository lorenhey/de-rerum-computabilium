"""
Completamiento del cuadrado de al-Juarismi (c. 820 d. C.).
Resuelve geométricamente x^2 + px = q según el Kitab al-jabr wa-l-muqabala.

Al-Khwarizmi's Completing the Square (c. 820 AD).
From The Compendious Book on Calculation by Completion and Balancing.
Solves x^2 + px = q geometrically.
"""
import math
from de_rerum_computabilium.core.trace import Trace

def al_khwarizmi_quadratic(p: float, q: float) -> Trace:
    """
    Resuelve x^2 + px = q siguiendo los pasos geométricos de al-Juarismi.
    Solves x^2 + px = q using the geometric steps of Al-Khwarizmi.
    """
    trace = Trace(
        method_name="Completamiento del cuadrado / Completing the Square",
        historical_era="Edad de Oro islámica (c. 820 d. C.) / Islamic Golden Age (c. 820 AD)",
    )

    trace.add_step("init_equation", [p, q], f"x^2 + {p}x = {q}", annotation="Cuadrados y raíces iguales a números / Roots and squares equal to numbers", cost=0)

    # "You halve the number of roots"
    half_p = p / 2.0
    trace.add_step("halve_roots", [p], half_p, annotation="Tomar la mitad del número de raíces (p/2) / Halve the number of roots (p/2)", cost=1)

    # "Multiply this by itself"
    square_half_p = half_p * half_p
    trace.add_step("square_half_roots", [half_p], square_half_p, annotation="Elevar al cuadrado la mitad de las raíces (p/2)^2 / Square the halved roots (p/2)^2", cost=1)

    # "Add this to the numbers"
    total_area = square_half_p + q
    trace.add_step("add_to_numbers", [square_half_p, q], total_area, annotation="Sumar el cuadrado a la constante q (completamiento geométrico) / Add the squared half-roots to the constant q (Completing the geometric square)", cost=1)

    # "Extract the root of this"
    root_area = math.sqrt(total_area)
    trace.add_step("extract_root", [total_area], root_area, annotation="Extraer la raíz cuadrada del cuadrado completado / Take the square root of the completed square", cost=5)

    # "Subtract from this half the number of roots"
    x = root_area - half_p
    trace.add_step("subtract_half_roots", [root_area, half_p], x, annotation="Restar la mitad de las raíces para hallar x / Subtract the half-roots to find x", cost=1)

    return trace

if __name__ == "__main__":
    t = al_khwarizmi_quadratic(10, 39)
    print(t)
