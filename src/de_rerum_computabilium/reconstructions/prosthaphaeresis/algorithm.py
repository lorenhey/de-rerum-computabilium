"""
Prostaféresis: multiplicación mediante tablas trigonométricas (Tycho Brahe / Wittich, c. década de 1580).
Prosthaphaeresis: multiplication via trigonometric tables (Tycho Brahe / Wittich, c. 1580s).
"""
import math
from de_rerum_computabilium.core.trace import Trace

class ProsthaphaeresisComputer:
    """
    Simulador de multiplicación por tablas de cosenos mediante la identidad de prostaféresis.
    Simulator for multiplication via cosine tables using the prosthaphaeresis identity.
    """
    def __init__(self, radius: int = 10**7, resolution_minutes: int = 1):
        self.R = radius
        self.resolution = resolution_minutes
        self.table = {}
        self.trace = Trace(
            method_name="Prostaféresis / Prosthaphaeresis",
            historical_era="Renacimiento tardío (c. década de 1580) / Late Renaissance (c. 1580s)",
        )

        for minutes in range(0, 180 * 60 + 1, self.resolution):
            angle_rad = math.radians(minutes / 60.0)
            self.table[minutes] = int(round(self.R * math.cos(angle_rad)))

    def _reverse_lookup(self, value: int) -> int:
        best_angle = min(self.table.keys(), key=lambda k: abs(self.table[k] - value))
        self.trace.add_step("reverse_lookup", [value], best_angle, annotation="Hallar ángulo para el valor escalado / Find angle for scaled value", cost=1)
        return best_angle

    def multiply(self, X: float, Y: float) -> Trace:
        def scale(val: float):
            power = math.floor(math.log10(val)) if val > 0 else 0
            target_digits = math.floor(math.log10(self.R))
            shift = target_digits - power - 1
            scaled_val = int(val * (10 ** shift))
            return scaled_val, shift

        x, x_shift = scale(X)
        y, y_shift = scale(Y)

        self.trace.add_step("scale", [X, Y], (x, y), annotation="Escalar entradas al rango de la tabla / Scale inputs to table range", cost=0)

        A = self._reverse_lookup(x)
        B = self._reverse_lookup(y)

        S = A + B
        D = abs(A - B)
        self.trace.add_step("angle_arithmetic", [A, B], (S, D), annotation="Suma y diferencia de ángulos / Sum and difference of angles", cost=2)

        u = self.table[S]
        v = self.table[D]
        self.trace.add_step("forward_lookup", [S, D], (u, v), annotation="Buscar cosenos de S y D / Lookup cosines of S and D", cost=2)

        z = (u + v) // 2
        self.trace.add_step("prosthesis", [u, v], z, annotation="Sumar y dividir por 2 (núcleo del producto) / Add and halve (the multiplication core)", cost=2)

        result = z * self.R / (10 ** (x_shift + y_shift))
        self.trace.add_step("descale", [z], result, annotation="Ajustar el punto decimal para el resultado final / Adjust decimal point for final result", cost=0)

        return self.trace

if __name__ == "__main__":
    computer = ProsthaphaeresisComputer()
    t = computer.multiply(314.15, 271.82)
    print(t)
