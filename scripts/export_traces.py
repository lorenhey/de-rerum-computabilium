"""Export verified execution traces for all 20 historical reconstructions.

Runs the real Python algorithms in ``de_rerum_computabilium.reconstructions``
with canonical default inputs and writes ``docs/assets/traces.json`` for the
static documentation site.
"""

from __future__ import annotations

import json
import math
import random
from fractions import Fraction
from pathlib import Path
from typing import Any

from de_rerum_computabilium.reconstructions.alkhwarizmi_quadratic.algorithm import (
    al_khwarizmi_quadratic,
)
from de_rerum_computabilium.reconstructions.archimedes_pi.algorithm import (
    archimedes_pi,
)
from de_rerum_computabilium.reconstructions.babbage_difference_engine.algorithm import (
    babbage_engine,
    polynomial_modern,
)
from de_rerum_computabilium.reconstructions.babylonian_sqrt_ybc7289.algorithm import (
    babylonian_sqrt,
)
from de_rerum_computabilium.reconstructions.briggs_logarithm.algorithm import (
    briggs_logarithm,
)
from de_rerum_computabilium.reconstructions.egyptian_multiplication.algorithm import (
    egyptian_multiplication,
)
from de_rerum_computabilium.reconstructions.euclid_gcd.algorithm import (
    euclidean_algorithm_historical,
    euclidean_algorithm_modern,
)
from de_rerum_computabilium.reconstructions.galton_quincunx.algorithm import (
    galton_quincunx,
)
from de_rerum_computabilium.reconstructions.jiuzhang_suanshu_cuberoot.algorithm import (
    chinese_cube_root,
)
from de_rerum_computabilium.reconstructions.madhava_sine.algorithm import (
    madhava_sine,
)
from de_rerum_computabilium.reconstructions.merton_mean_speed.algorithm import (
    merton_mean_speed,
)
from de_rerum_computabilium.reconstructions.napier_logarithms.algorithm import (
    NapierTableBuilder,
)
from de_rerum_computabilium.reconstructions.newton_algebraic.algorithm import (
    newton_algebraic_method,
)
from de_rerum_computabilium.reconstructions.prony_cadastre.algorithm import (
    prony_cadastre_tier3,
)
from de_rerum_computabilium.reconstructions.prosthaphaeresis.algorithm import (
    ProsthaphaeresisComputer,
)
from de_rerum_computabilium.reconstructions.ptolemy_chords.algorithm import (
    ptolemy_chords_reconstruction,
)
from de_rerum_computabilium.reconstructions.runge_kutta.algorithm import (
    runge_kutta_historical,
)
from de_rerum_computabilium.reconstructions.shanks_pi.algorithm import (
    shanks_pi,
)
from de_rerum_computabilium.reconstructions.slide_rule.algorithm import (
    slide_rule_multiply,
)
from de_rerum_computabilium.reconstructions.suanpan_addition.algorithm import (
    suanpan_addition,
)


def _fmt_value(val: Any) -> str:
    if isinstance(val, Fraction):
        return f"{val.numerator}/{val.denominator} ({float(val):.10f})"
    if isinstance(val, float):
        return f"{val:.10g}"
    if isinstance(val, dict):
        return ", ".join(f"{k}={_fmt_value(v)}" for k, v in val.items())
    if isinstance(val, (list, tuple)):
        if len(val) > 12:
            head = ", ".join(_fmt_value(v) for v in val[:6])
            return f"[{head}, … ({len(val)} elementos)]"
        return "[" + ", ".join(_fmt_value(v) for v in val) + "]"
    s = str(val)
    if len(s) > 48:
        return s[:45] + "…"
    return s


def _serialize_steps(trace: Any) -> list[dict[str, Any]]:
    rows = []
    for step in trace.steps:
        rows.append(
            {
                "index": step.step_index,
                "operation": step.operation,
                "operands": ", ".join(_fmt_value(o) for o in step.operands)
                if step.operands
                else "—",
                "result": _fmt_value(step.result),
                "precision": step.precision or "",
                "annotation": step.annotation or "",
                "cost": int(step.cost or 0),
            }
        )
    return rows


def build_traces_payload() -> dict[str, Any]:
    entries: list[dict[str, Any]] = []

    # 1. Babylonian sqrt(2)
    t = babylonian_sqrt(2, Fraction(3, 2), iterations=2)
    val = float(t.steps[-1].result)
    ref = math.sqrt(2)
    entries.append(
        {
            "id": "babylonian-sqrt",
            "order": 1,
            "inputs": "S = 2, x₀ = 3/2 (1;30), 2 iteraciones",
            "historical_result": f"{t.steps[-1].result} ≈ {val:.10f} (sexagesimal: {t.steps[-1].precision})",
            "modern_reference": f"√2 ≈ {ref:.10f}",
            "residual_error": f"{abs(val - ref):.2e} (abs.)",
            "note": "La tablilla YBC 7289 registra 1;24,51,10 (≈ 1,4142129630), con error absoluto de 6,00e-7 respecto de √2.",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 2. Egyptian multiplication
    t = egyptian_multiplication(23, 15)
    val = t.steps[-1].result
    entries.append(
        {
            "id": "egyptian-multiplication",
            "order": 2,
            "inputs": "a = 23, b = 15",
            "historical_result": str(val),
            "modern_reference": str(23 * 15),
            "residual_error": "0 (exacto)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 3. Euclid GCD
    t = euclidean_algorithm_historical(1071, 462)
    val = t.steps[-1].result
    ref = euclidean_algorithm_modern(1071, 462)
    entries.append(
        {
            "id": "euclid-gcd",
            "order": 3,
            "inputs": "A = 1071, B = 462",
            "historical_result": str(val),
            "modern_reference": str(ref),
            "residual_error": "0 (exacto)",
            "note": "Antifairesis por sustracción repetida (11 restas frente a 3 divisiones con resto en la variante moderna).",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 4. Archimedes pi
    t = archimedes_pi()
    val_str = str(t.steps[-1].result)
    # 3 + 1137/8069
    num_part, den_part = val_str.split("+")[1].strip().split("/")
    val_float = 3.0 + int(num_part) / int(den_part)
    entries.append(
        {
            "id": "archimedes-pi",
            "order": 4,
            "inputs": "Polígono inscrito: n = 6 → 12 → 24 → 48 → 96 lados",
            "historical_result": f"{val_str} ≈ {val_float:.10f}",
            "modern_reference": f"π ≈ {math.pi:.10f}",
            "residual_error": f"{abs(math.pi - val_float):.2e} (cota inferior)",
            "note": "Arquímedes simplifica esta fracción a la cota inferior 3 + 10/71 ≈ 3,1408450704.",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 5. Jiuzhang Suanshu cube root
    t = chinese_cube_root(1860872)
    val = t.steps[-1].result
    ref = 1860872 ** (1 / 3)
    entries.append(
        {
            "id": "jiuzhang-cuberoot",
            "order": 5,
            "inputs": "N = 1 860 872",
            "historical_result": f"{val} (resto 5; 123³ = 1 860 867)",
            "modern_reference": f"∛1 860 872 ≈ {ref:.8f}",
            "residual_error": "0 en la parte entera",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 6. Ptolemy chords
    t = ptolemy_chords_reconstruction()
    val = float(t.steps[-1].result)
    ref = 120.0 * math.sin(math.radians(0.5))
    entries.append(
        {
            "id": "ptolemy-chords",
            "order": 6,
            "inputs": "R = 60 partes; cadena 60°, 36°, 72°, 12° → 0,75° y acotación de Crd(1°)",
            "historical_result": f"Crd(1°) ≈ {val:.10f} (sexagesimal: {t.steps[-1].precision})",
            "modern_reference": f"120·sin(0,5°) ≈ {ref:.10f}",
            "residual_error": f"{abs(val - ref):.2e} (abs.)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 7. Al-Khwarizmi quadratic
    t = al_khwarizmi_quadratic(10.0, 39.0)
    val = float(t.steps[-1].result)
    ref = (-10.0 + math.sqrt(10.0**2 + 4.0 * 39.0)) / 2.0
    entries.append(
        {
            "id": "alkhwarizmi-quadratic",
            "order": 7,
            "inputs": "x² + 10x = 39 (ejemplo canónico del tratado)",
            "historical_result": f"x = {val:g}",
            "modern_reference": f"x = {ref:g}",
            "residual_error": "0 (exacto)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 8. Merton mean speed
    t = merton_mean_speed(0.0, 10.0, 5.0)
    val = float(t.steps[-1].result)
    entries.append(
        {
            "id": "merton-mean-speed",
            "order": 8,
            "inputs": "v₀ = 0, v_f = 10, t = 5",
            "historical_result": f"s = {val:g}",
            "modern_reference": "s = 25",
            "residual_error": "0 (exacto)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 9. Madhava sine
    t = madhava_sine(1800.0)
    val = float(t.steps[-1].result)
    ref = 3437.75 * math.sin(1800.0 / 3437.75)
    entries.append(
        {
            "id": "madhava-sine",
            "order": 9,
            "inputs": "arco s = 1800' (≈ 30°), R = 3437,75', 5 términos",
            "historical_result": f"R·sin(s/R) ≈ {val:.10f}",
            "modern_reference": f"3437,75·sin(1800/3437,75) ≈ {ref:.10f}",
            "residual_error": f"{abs(val - ref):.2e} (abs.)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 10. Suanpan addition
    t = suanpan_addition(274, 189)
    val = t.steps[-1].result
    entries.append(
        {
            "id": "suanpan-addition",
            "order": 10,
            "inputs": "274 + 189 (configuración 2:5)",
            "historical_result": str(val),
            "modern_reference": str(274 + 189),
            "residual_error": "0 (exacto)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 11. Prosthaphaeresis
    prosth = ProsthaphaeresisComputer()
    t = prosth.multiply(314.15, 271.82)
    val = float(t.steps[-1].result)
    ref = 314.15 * 271.82
    entries.append(
        {
            "id": "prosthaphaeresis",
            "order": 11,
            "inputs": "X = 314,15, Y = 271,82 (tabla de cosenos, R = 10⁷, paso 1')",
            "historical_result": f"{val:.6f}",
            "modern_reference": f"{ref:.6f}",
            "residual_error": f"{abs(val - ref):.4f} ({abs(val - ref) / ref:.2e} rel.)",
            "note": "El error residual proviene de la granularidad de 1 minuto de arco de la tabla trigonométrica sin interpolación.",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 12. Napier logarithms
    napier = NapierTableBuilder()
    napier.build_first_table()
    t = napier.trace
    val = float(t.steps[-1].result)
    ref = 10_000_000 * ((1.0 - 1.0 / 10_000_000) ** 100)
    entries.append(
        {
            "id": "napier-logarithm",
            "order": 12,
            "inputs": "Primera Tabla de la Constructio: R = 10⁷, razón 1 − 10⁻⁷, 100 pasos",
            "historical_result": f"x₁₀₀ = {val:.6f}",
            "modern_reference": f"10⁷·(1 − 10⁻⁷)¹⁰⁰ = {ref:.6f}",
            "residual_error": f"{abs(val - ref):.2e} (abs.)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 13. Briggs logarithms
    t = briggs_logarithm(2.0)
    val = float(t.steps[-1].result)
    ref = math.log10(2.0)
    entries.append(
        {
            "id": "briggs-logarithm",
            "order": 13,
            "inputs": "x = 2,0, 54 extracciones sucesivas de raíz cuadrada (en float64)",
            "historical_result": f"{val:.10f} (colapso de precisión IEEE-754)",
            "modern_reference": f"log₁₀(2) ≈ {ref:.10f}",
            "residual_error": f"{abs(val - ref):.6f} (subdesbordamiento float64)",
            "note": "En aritmética float64 de 53 bits, 2^(1/2⁵⁴) − 1 ≈ 3,85×10⁻¹⁷ cae por debajo de ε ≈ 2,22×10⁻¹⁶ y se redondea a 1,0 antes de restar 1. Este fenómeno ilustra por qué Briggs calculó a mano con 32 cifras decimales.",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 14. Newton algebraic
    t = newton_algebraic_method(2.0, 3)
    val = float(t.steps[-1].result)
    # Real root of y^3 - 2y - 5 = 0 via Cardano / Newton high-precision
    ref = 2.0945514815423265
    entries.append(
        {
            "id": "newton-algebraic",
            "order": 14,
            "inputs": "y³ − 2y − 5 = 0, estimación inicial y₀ = 2, 3 sustituciones",
            "historical_result": f"{val:.10f}",
            "modern_reference": f"{ref:.10f}",
            "residual_error": f"{abs(val - ref):.2e} (abs.)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 15. Slide rule
    t = slide_rule_multiply(2.5, 3.2)
    val = float(t.steps[-1].result)
    ref = 2.5 * 3.2
    entries.append(
        {
            "id": "slide-rule",
            "order": 15,
            "inputs": "a = 2,5, b = 3,2 (escalas C y D, lectura visual a 3 cifras)",
            "historical_result": f"{val:g}",
            "modern_reference": f"{ref:g}",
            "residual_error": "0 (en el caso exacto 2,5 × 3,2; resolución general ±0,5 %)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 16. Prony Cadastre
    t = prony_cadastre_tier3(0.0, 0.01, -0.0001, 0.000001, 5)
    seq = t.steps[-1].result
    entries.append(
        {
            "id": "prony-cadastre",
            "order": 16,
            "inputs": "y₀ = 0, Δ¹ = 0,01, Δ² = −0,0001, Δ³ = 10⁻⁶, 5 pasos (solo sumas)",
            "historical_result": ", ".join(f"{v:.6f}" for v in seq),
            "modern_reference": f"y₅ = {seq[-1]:.6f} (polinomio cúbico exacto)",
            "residual_error": "0 (exacto en diferencias finitas)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 17. Babbage Difference Engine No. 2
    t = babbage_engine(5, 41, 2, 2)
    val = t.steps[-1].result
    ref = polynomial_modern(5)
    entries.append(
        {
            "id": "babbage-engine",
            "order": 17,
            "inputs": "y = x² + x + 41; registros iniciales C₀ = 41, C₁ = 2, C₂ = 2; 5 ciclos",
            "historical_result": f"y(5) = {val}",
            "modern_reference": f"5² + 5 + 41 = {ref}",
            "residual_error": "0 (exacto)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 18. Galton Quincunx
    random.seed(42)
    t = galton_quincunx(100, 10)
    bins = t.steps[-1].result
    mean_sample = sum(i * c for i, c in enumerate(bins)) / sum(bins)
    entries.append(
        {
            "id": "galton-quincunx",
            "order": 18,
            "inputs": "100 municiones, 10 filas de clavos (semilla determinista 42)",
            "historical_result": f"casilleros = {bins} (media muestral = {mean_sample:.2f})",
            "modern_reference": "Binomial B(10; 0,5): media teórica = 5,00, σ = 1,58",
            "residual_error": f"Proceso estocástico (desvío muestral de media = {abs(mean_sample - 5.0):.2f})",
            "note": "Se fija random.seed(42) únicamente para que la instantánea estática publicada sea reproducible.",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 19. Shanks Pi
    t = shanks_pi(20)
    val_str = str(t.steps[-1].result)
    ref_str = "3.14159265358979323846"
    entries.append(
        {
            "id": "shanks-pi",
            "order": 19,
            "inputs": "Fórmula de Machin en enteros escalados; 20 decimales (+ 10 dígitos de guarda)",
            "historical_result": val_str,
            "modern_reference": ref_str,
            "residual_error": "0 en los 20 decimales",
            "note": "El módulo reconstruye el esquema aritmético en enteros de Machin empleado por Shanks; el error histórico documentado de Shanks ocurrió en el decimal 528 (detectado por D. F. Ferguson en 1944).",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    # 20. Runge-Kutta 1901
    t = runge_kutta_historical(1.0, 0.1)
    val = float(t.steps[-1].result)
    ref = math.exp(0.1)
    entries.append(
        {
            "id": "runge-kutta",
            "order": 20,
            "inputs": "dy/dx = y, y₀ = 1,0, paso h = 0,1, redondeo fijo a 5 decimales",
            "historical_result": f"{val:.5f}",
            "modern_reference": f"e^0,1 ≈ {ref:.10f}",
            "residual_error": f"{abs(val - ref):.2e} (abs.)",
            "note": "",
            "step_count": len(t.steps),
            "total_cost": t.total_cost(),
            "steps": _serialize_steps(t),
        }
    )

    return {
        "schema_version": 1,
        "count": len(entries),
        "reconstructions": entries,
    }


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    out_path = root / "docs" / "assets" / "traces.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = build_traces_payload()
    out_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {out_path} ({payload['count']} reconstructions).")


if __name__ == "__main__":
    main()
