"""
Módulo central de traza para registrar los pasos de los algoritmos históricos.
Core tracing module to record the steps of historical algorithms.
"""
from typing import Any, List, Optional
from pydantic import BaseModel
import json


class TraceStep(BaseModel):
    step_index: int
    operation: str
    operands: list[Any]
    result: Any
    precision: Optional[str] = None
    annotation: Optional[str] = None
    cost: Optional[int] = 1  # unidad básica de trabajo / basic unit of work


class Trace(BaseModel):
    method_name: str
    historical_era: str
    steps: List[TraceStep] = []

    def add_step(self, operation: str, operands: list[Any], result: Any, precision: str = None, annotation: str = None, cost: int = 1):
        step = TraceStep(
            step_index=len(self.steps) + 1,
            operation=operation,
            operands=operands,
            result=result,
            precision=precision,
            annotation=annotation,
            cost=cost
        )
        self.steps.append(step)

    def total_cost(self) -> int:
        return sum(step.cost for step in self.steps if step.cost)

    def format(self, lang: str = "es") -> str:
        """Formatea la traza en español (`es`) o inglés (`en`). / Format the trace in Spanish (`es`) or English (`en`)."""
        if lang == "en":
            header = f"Trace for: {self.method_name} ({self.historical_era})"
            footer = f"Total historical operations: {self.total_cost()}"
        else:
            header = f"Traza para: {self.method_name} ({self.historical_era})"
            footer = f"Total de operaciones históricas: {self.total_cost()}"
        out = [header]
        for step in self.steps:
            ops = ", ".join(str(o) for o in step.operands)
            s = f"[{step.step_index}] {step.operation}({ops}) -> {step.result}"
            if step.annotation:
                s += f"  # {step.annotation}"
            out.append(s)
        out.append(footer)
        return "\n".join(out)

    def __str__(self) -> str:
        return self.format("es")
