"""
Construcción de los logaritmos de John Napier (1614/1619).
John Napier's Logarithms Construction (1614/1619).
"""
import math
from de_rerum_computabilium.core.trace import Trace

class NapierTableBuilder:
    """
    Reconstruye las tablas auxiliares de Napier mediante restas proporcionales repetidas.
    Reconstructs Napier's auxiliary tables via repeated proportional subtractions.
    """
    def __init__(self, radius: int = 10_000_000):
        self.radius = radius
        self.trace = Trace(
            method_name="Construcción de la tabla de logaritmos de Napier / Napier's Logarithm Table Construction",
            historical_era="Edad Moderna temprana (1614) / Early Modern (1614)",
        )

    def build_first_table(self):
        """Primera tabla: 101 valores, razón 1 - 1/10^7. / First table: 101 values, proportion 1 - 1/10^7."""
        table = [float(self.radius)]
        self.trace.add_step("init_first_table", [self.radius], table[0], cost=0)

        for i in range(1, 101):
            prev = table[-1]
            sub_val = prev / 10_000_000
            new_val = prev - sub_val
            table.append(new_val)
            self.trace.add_step("subtract_proportion", [prev, 10_000_000], new_val, annotation=f"Primera tabla, fila {i} / First table row {i}", cost=1)

        return table

    def build_second_table(self):
        """Segunda tabla: 51 valores, razón 1 - 1/10^5. / Second table: 51 values, proportion 1 - 1/10^5."""
        table = [float(self.radius)]
        self.trace.add_step("init_second_table", [self.radius], table[0], cost=0)

        for i in range(1, 51):
            prev = table[-1]
            sub_val = prev / 100_000
            new_val = prev - sub_val
            table.append(new_val)
            self.trace.add_step("subtract_proportion", [prev, 100_000], new_val, annotation=f"Segunda tabla, fila {i} / Second table row {i}", cost=1)

        return table

    def build_third_table_skeleton(self):
        """Tercera tabla: 69 columnas, 21 filas (muestra las primeras 3 columnas). / Third table: 69 columns, 21 rows (demonstrating the first 3 columns)."""
        columns = []
        col_start = float(self.radius)
        for c in range(3):
            col = [col_start]
            for r in range(1, 21):
                prev = col[-1]
                sub_val = prev / 2000
                new_val = prev - sub_val
                col.append(new_val)
                self.trace.add_step("subtract_proportion", [prev, 2000], new_val, annotation=f"Tercera tabla, col {c}, fila {r} / Third table col {c} row {r}", cost=1)
            columns.append(col)
            col_start = col_start - col_start / 100
            self.trace.add_step("subtract_proportion", [col_start, 100], col_start, annotation=f"Inicio de columna {c+1} de la tercera tabla / Third table col {c+1} start", cost=1)

        return columns

def modern_napier_log(x: float, radius: int = 10_000_000) -> float:
    return radius * math.log(radius / x)

if __name__ == "__main__":
    builder = NapierTableBuilder()
    builder.build_first_table()
    builder.build_second_table()
    builder.build_third_table_skeleton()
    print(f"Total de restas manuales registradas / Total manual subtractions logged: {builder.trace.total_cost()}")
