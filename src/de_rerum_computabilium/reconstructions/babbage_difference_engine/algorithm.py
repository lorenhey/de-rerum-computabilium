"""
Máquina Diferencial N.º 2 de Charles Babbage (c. 1847-1849).
Tabulación polinómica mediante el método de diferencias finitas.

Charles Babbage's Difference Engine No. 2 (c. 1847-1849).
Polynomial tabulation via method of finite differences.
"""
from de_rerum_computabilium.core.trace import Trace

def babbage_engine(cycles: int, initial_c0: int, initial_c1: int, initial_c2: int) -> Trace:
    """
    Simula el encadenamiento mecánico par/impar de la Máquina Diferencial
    para un polinomio de grado 2 (p. ej. y = x^2 + x + 41).

    Simulates the Odd/Even mechanical pipeline of the Difference Engine
    for a degree 2 polynomial (e.g., y = x^2 + x + 41).
    """
    trace = Trace(
        method_name="Máquina Diferencial N.º 2 de Babbage / Babbage Difference Engine No. 2",
        historical_era="Inglaterra victoriana (1847-1849) / Victorian England (1847-1849)",
    )

    C0 = initial_c0
    C1 = initial_c1
    C2 = initial_c2

    trace.add_step("init_registers", [C0, C1, C2], {"C0": C0, "C1": C1, "C2": C2}, cost=0)

    for cycle in range(1, cycles + 1):
        C0 = C0 + C1
        trace.add_step("even_to_odd", [C1], C0, annotation=f"Ciclo {cycle}, paso 1: C1 se suma a C0 / Cycle {cycle}, Step 1: C1 adds to C0", cost=1)

        C1 = C1 + C2
        trace.add_step("odd_to_even", [C2], C1, annotation=f"Ciclo {cycle}, paso 2: C2 se suma a C1 / Cycle {cycle}, Step 2: C2 adds to C1", cost=1)

        trace.add_step("print_result", [], C0, annotation=f"Resultado para x={cycle}: {C0} / Result for x={cycle} is {C0}", cost=0)

    return trace

def polynomial_modern(x: int) -> int:
    return x**2 + x + 41

if __name__ == "__main__":
    t = babbage_engine(5, 41, 2, 2)
    print(t)
