"""
Genera una hoja de trabajo imprimible en Markdown a partir de una traza de ejecución.
Generates a printable Markdown worksheet from an execution trace.
"""
from de_rerum_computabilium.core.trace import Trace


def generate_worksheet(trace: Trace, filename: str, lang: str = "es"):
    """
    Exporta una `Trace` a formato Markdown listo para imprimir y completar.
    Exports a `Trace` to a Markdown format that can be printed and filled out.
    """
    with open(filename, "w", encoding="utf-8") as f:
        if lang == "en":
            f.write(f"# Historical Worksheet: {trace.method_name}\n\n")
            f.write(f"**Historical Era:** {trace.historical_era}\n\n")
            f.write("> *Try computing this value using only the tools available in that era.*\n\n")
            f.write("## Calculation Trace\n\n")
            f.write("| Step | Operation | Operands | Your Calculation | Reference Result |\n")
            f.write("|---|---|---|---|---|\n")
            for step in trace.steps:
                ops_str = ", ".join(str(o) for o in step.operands)
                f.write(f"| {step.step_index} | `{step.operation}` | `{ops_str}` |  | `{step.result}` |\n")
            f.write(f"\n**Total Historical Operations:** {trace.total_cost()}\n")
        else:
            f.write(f"# Hoja de trabajo histórica: {trace.method_name}\n\n")
            f.write(f"**Época histórica:** {trace.historical_era}\n\n")
            f.write("> *Intente calcular este valor utilizando únicamente las herramientas disponibles en esa época.*\n\n")
            f.write("## Traza de cálculo\n\n")
            f.write("| Paso | Operación | Operandos | Su cálculo | Resultado de referencia |\n")
            f.write("|---|---|---|---|---|\n")
            for step in trace.steps:
                ops_str = ", ".join(str(o) for o in step.operands)
                f.write(f"| {step.step_index} | `{step.operation}` | `{ops_str}` |  | `{step.result}` |\n")
            f.write(f"\n**Total de operaciones históricas:** {trace.total_cost()}\n")


if __name__ == "__main__":
    from de_rerum_computabilium.reconstructions.babbage_difference_engine.algorithm import babbage_engine
    t = babbage_engine(5, 41, 2, 2)
    generate_worksheet(t, "babbage_worksheet.md")
