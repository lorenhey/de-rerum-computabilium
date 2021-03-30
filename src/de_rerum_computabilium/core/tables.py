"""
Motores de tablas históricas: simula tablas impresas y cálculo por diferencias finitas.
Historical table engines: simulates printed tables and finite difference computations.
"""
from typing import List, Callable, Tuple
import math


class DifferenceTable:
    """
    Calcula y almacena las diferencias finitas de una secuencia.
    Se utiliza en la máquina diferencial de Babbage y en interpolación histórica.

    Computes and stores the finite differences of a sequence.
    Used for Babbage's difference engine and historical interpolation.
    """
    def __init__(self, values: List[float], order: int = 3):
        self.columns = [values]
        for _ in range(order):
            prev_col = self.columns[-1]
            if len(prev_col) <= 1:
                break
            new_col = [prev_col[i+1] - prev_col[i] for i in range(len(prev_col)-1)]
            self.columns.append(new_col)

    def print_table(self):
        max_len = len(self.columns[0])
        for i in range(max_len):
            row = []
            for col in self.columns:
                if i < len(col):
                    row.append(f"{col[i]:.6f}")
                else:
                    row.append("")
            print("\t".join(row))


class LookupTable:
    """
    Simulación de una tabla impresa con registro del costo de búsquedas e interpolaciones.
    A simulated printed table that records the cost of lookups and interpolations.
    """
    def __init__(self, name: str, domain: List[float], values: List[float]):
        self.name = name
        self.domain = domain
        self.values = values
        if len(domain) != len(values):
            raise ValueError("El dominio y los valores deben tener la misma longitud / Domain and values must have same length")

    def lookup_nearest(self, x: float) -> Tuple[float, int]:
        """Devuelve el valor tabulado más cercano y su costo (1 búsqueda). / Returns the nearest tabulated value and the cost (1 lookup)."""
        nearest_idx = min(range(len(self.domain)), key=lambda i: abs(self.domain[i] - x))
        return self.values[nearest_idx], 1

    def lookup_linear_interpolate(self, x: float) -> Tuple[float, int]:
        """Devuelve el valor interpolado y su costo (2 búsquedas, 1 resta, 1 multiplicación, 1 suma). / Returns interpolated value and cost (2 lookups, 1 diff, 1 mul, 1 add)."""
        if x <= self.domain[0]:
            return self.values[0], 1
        if x >= self.domain[-1]:
            return self.values[-1], 1

        for i in range(len(self.domain) - 1):
            if self.domain[i] <= x <= self.domain[i+1]:
                x0, x1 = self.domain[i], self.domain[i+1]
                y0, y1 = self.values[i], self.values[i+1]

                t = (x - x0) / (x1 - x0)
                y = y0 + t * (y1 - y0)
                return y, 5
        return 0.0, 0
