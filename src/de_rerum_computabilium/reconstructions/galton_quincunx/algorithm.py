"""
Quincunce de Galton (tablero de Galton).
Simulación del dispositivo mecánico de Francis Galton (c. 1873) para ilustrar la distribución normal.

Galton's Quincunx (Galton Board).
Simulation of Sir Francis Galton's mechanical device (c. 1873) to demonstrate the normal distribution.
"""
import random
from de_rerum_computabilium.core.trace import Trace

def galton_quincunx(beans: int, rows: int) -> Trace:
    """
    Simula la caída mecánica de bolillas a través de un tablero de Galton.
    Simulates the mechanical dropping of beans through a quincunx.
    """
    trace = Trace(
        method_name="Quincunce de Galton / Galton's Quincunx",
        historical_era="Inglaterra victoriana (c. 1873) / Victorian England (c. 1873)",
    )

    bins = [0] * (rows + 1)

    trace.add_step("init_quincunx", [beans, rows], {"bins": bins}, cost=0)

    for bean in range(beans):
        position = 0
        for row in range(rows):
            bounce = random.choice([0, 1])
            position += bounce

        bins[position] += 1
        trace.add_step(f"drop_bean_{bean}", [], position, annotation=f"Bolilla {bean} cae en la casilla {position} / Bean {bean} lands in bin {position}", cost=rows)

    trace.add_step("read_distribution", [], bins, annotation="Distribución mecánica final / Final mechanical distribution of beans", cost=0)

    return trace

if __name__ == "__main__":
    t = galton_quincunx(100, 10)
    print(t)
