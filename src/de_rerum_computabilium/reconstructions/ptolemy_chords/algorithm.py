"""
Tabla de cuerdas de Ptolomeo (Almagesto, c. 150 d. C.).
Construcción de la tabla trigonométrica en base 60.

Ptolemy's Table of Chords (Almagest, c. 150 AD).
Constructing the trigonometric table in base-60.
"""
import math
from de_rerum_computabilium.core.trace import Trace

def to_sexagesimal(value: float) -> str:
    integer_part = int(value)
    remainder = value - integer_part
    minutes_full = remainder * 60
    minutes = int(minutes_full)
    seconds_full = (minutes_full - minutes) * 60
    seconds = round(seconds_full)
    return f"{integer_part}; {minutes:02d}, {seconds:02d}"

def ptolemy_chords_reconstruction() -> Trace:
    """
    Reconstruye la derivación geométrica de Crd(1°) en el Almagesto de Ptolomeo.
    Reconstructs the geometric derivation of Crd(1°) in Ptolemy's Almagest.
    """
    trace = Trace(
        method_name="Tabla de cuerdas de Ptolomeo / Ptolemy's Table of Chords",
        historical_era="Astronomía helenística (c. 150 d. C.) / Hellenistic Astronomy (c. 150 AD)",
    )
    results = {}

    results[60] = 60.0
    trace.add_step("geometric_base", [], 60.0, annotation="Hexágono Crd(60) / Hexagon Crd(60)", cost=0)

    crd_36 = math.sqrt(4500) - 30
    results[36] = crd_36
    trace.add_step("decagon_geometry", [], crd_36, precision=to_sexagesimal(crd_36), annotation="Crd(36) por razón áurea / Crd(36) via Golden Ratio", cost=3)

    crd_72 = math.sqrt(9000 - 1800 * math.sqrt(5))
    results[72] = crd_72
    trace.add_step("pentagon_geometry", [crd_36], crd_72, precision=to_sexagesimal(crd_72), annotation="Crd(72) mediante s5^2 = s6^2 + s10^2 / Crd(72) via s5^2 = s6^2 + s10^2", cost=4)

    def crd_sup(crd_A):
        return math.sqrt(120**2 - crd_A**2)

    def crd_diff(crd_A, crd_B):
        return (crd_A * crd_sup(crd_B) - crd_B * crd_sup(crd_A)) / 120.0

    def crd_half(crd_A):
        return math.sqrt(60 * (120 - crd_sup(crd_A)))

    results[12] = crd_diff(results[72], results[60])
    trace.add_step("ptolemy_difference", [results[72], results[60]], results[12], precision=to_sexagesimal(results[12]), annotation="Crd(12) = Crd(72 - 60)", cost=8)

    angles = [12, 6, 3, 1.5, 0.75]
    for i in range(len(angles) - 1):
        results[angles[i+1]] = crd_half(results[angles[i]])
        trace.add_step("ptolemy_half_angle", [results[angles[i]]], results[angles[i+1]], precision=to_sexagesimal(results[angles[i+1]]), annotation=f"Crd({angles[i+1]})", cost=5)

    lower_bound = (2/3) * results[1.5]
    upper_bound = (4/3) * results[0.75]

    results[1] = (lower_bound + upper_bound) / 2
    trace.add_step("aristarchus_inequality", [lower_bound, upper_bound], results[1], precision=to_sexagesimal(results[1]), annotation="Interpolación de Crd(1) / Crd(1) interpolation", cost=2)

    return trace

if __name__ == '__main__':
    t = ptolemy_chords_reconstruction()
    print(t)
