"""
Interfaz de línea de comandos (CLI) para de-rerum-computabilium.
Command-line interface (CLI) for de-rerum-computabilium.
"""
from typing import Optional
import click
from rich.console import Console
from rich.table import Table
from rich.markdown import Markdown

console = Console()

RECONSTRUCTIONS = {
    "babylonian-sqrt": {
        "title": "Raíz cuadrada babilónica (YBC 7289)",
        "title_en": "Babylonian Square Root (YBC 7289)",
        "era": "Período paleobabilónico (c. 1800-1600 a. C.)",
        "era_en": "Old Babylonian (c. 1800-1600 BC)",
        "discipline": "Aritmética / Geometría",
        "discipline_en": "Arithmetic / Geometry",
        "module": "de_rerum_computabilium.reconstructions.babylonian_sqrt_ybc7289.algorithm",
    },
    "napier-logarithm": {
        "title": "Construcción de la tabla de logaritmos de Napier",
        "title_en": "Napier's Logarithm Table Construction",
        "era": "Edad Moderna temprana (1614)",
        "era_en": "Early Modern (1614)",
        "discipline": "Astronomía / Navegación",
        "discipline_en": "Astronomy / Navigation",
        "module": "de_rerum_computabilium.reconstructions.napier_logarithms.algorithm",
    },
    "jiuzhang-cuberoot": {
        "title": "Raíz cúbica china antigua (Kai Lifang Shu)",
        "title_en": "Ancient Chinese Cube Root (Kai Lifang Shu)",
        "era": "China, dinastía Han (c. siglo I d. C.)",
        "era_en": "Han Dynasty China (c. 1st century CE)",
        "discipline": "Aritmética / Álgebra",
        "discipline_en": "Arithmetic / Algebra",
        "module": "de_rerum_computabilium.reconstructions.jiuzhang_suanshu_cuberoot.algorithm",
    },
    "euclid-gcd": {
        "title": "Algoritmo de Euclides (antifairesis)",
        "title_en": "Euclidean Algorithm (Anthyphaeresis)",
        "era": "Grecia helenística (c. 300 a. C.)",
        "era_en": "Hellenistic Greece (c. 300 BC)",
        "discipline": "Aritmética",
        "discipline_en": "Arithmetic",
        "module": "de_rerum_computabilium.reconstructions.euclid_gcd.algorithm",
    },
    "babbage-engine": {
        "title": "Máquina Diferencial N.º 2 de Babbage",
        "title_en": "Babbage Difference Engine No. 2",
        "era": "Inglaterra victoriana (1847-1849)",
        "era_en": "Victorian England (1847-1849)",
        "discipline": "Tabulación mecánica",
        "discipline_en": "Mechanical Tabulation",
        "module": "de_rerum_computabilium.reconstructions.babbage_difference_engine.algorithm",
    },
    "prosthaphaeresis": {
        "title": "Prostaféresis (multiplicación mediante trigonometría)",
        "title_en": "Prosthaphaeresis (Multiplication via Trigonometry)",
        "era": "Renacimiento tardío (c. década de 1580)",
        "era_en": "Late Renaissance (c. 1580s)",
        "discipline": "Astronomía",
        "discipline_en": "Astronomy",
        "module": "de_rerum_computabilium.reconstructions.prosthaphaeresis.algorithm",
    },
    "ptolemy-chords": {
        "title": "Tabla de cuerdas de Ptolomeo",
        "title_en": "Ptolemy's Table of Chords",
        "era": "Astronomía helenística (c. 150 d. C.)",
        "era_en": "Hellenistic Astronomy (c. 150 AD)",
        "discipline": "Astronomía / Geometría",
        "discipline_en": "Astronomy / Geometry",
        "module": "de_rerum_computabilium.reconstructions.ptolemy_chords.algorithm",
    },
    "runge-kutta": {
        "title": "Hoja de cálculo de Kutta de 1901 (RK4)",
        "title_en": "Kutta's 1901 Worksheet (RK4)",
        "era": "Principios del siglo XX (1901)",
        "era_en": "Early 20th Century (1901)",
        "discipline": "Análisis numérico / Ecuaciones diferenciales",
        "discipline_en": "Numerical Analysis / Differential Equations",
        "module": "de_rerum_computabilium.reconstructions.runge_kutta.algorithm",
    },
    "egyptian-multiplication": {
        "title": "Multiplicación egipcia",
        "title_en": "Egyptian Multiplication",
        "era": "Antiguo Egipto (c. 1550 a. C.)",
        "era_en": "Ancient Egypt (c. 1550 BC)",
        "discipline": "Aritmética",
        "discipline_en": "Arithmetic",
        "module": "de_rerum_computabilium.reconstructions.egyptian_multiplication.algorithm",
    },
    "alkhwarizmi-quadratic": {
        "title": "Completamiento del cuadrado de al-Juarismi",
        "title_en": "Al-Khwarizmi Completing the Square",
        "era": "Edad de Oro islámica (c. 820 d. C.)",
        "era_en": "Islamic Golden Age (c. 820 AD)",
        "discipline": "Álgebra",
        "discipline_en": "Algebra",
        "module": "de_rerum_computabilium.reconstructions.alkhwarizmi_quadratic.algorithm",
    },
    "suanpan-addition": {
        "title": "Suma en suanpan (ábaco chino)",
        "title_en": "Suanpan (Abacus) Addition",
        "era": "China, dinastía Ming (c. siglo XIV)",
        "era_en": "Ming Dynasty China (c. 14th Century)",
        "discipline": "Cálculo mecánico",
        "discipline_en": "Mechanical Calculation",
        "module": "de_rerum_computabilium.reconstructions.suanpan_addition.algorithm",
    },
    "briggs-logarithm": {
        "title": "Logaritmos comunes de Briggs",
        "title_en": "Briggs' Common Logarithms",
        "era": "Edad Moderna temprana (1624)",
        "era_en": "Early Modern (1624)",
        "discipline": "Aritmética / Astronomía",
        "discipline_en": "Arithmetic / Astronomy",
        "module": "de_rerum_computabilium.reconstructions.briggs_logarithm.algorithm",
    },
    "galton-quincunx": {
        "title": "Quincunce de Galton (tablero de Galton)",
        "title_en": "Galton's Quincunx (Galton Board)",
        "era": "Inglaterra victoriana (1873)",
        "era_en": "Victorian England (1873)",
        "discipline": "Estadística / Probabilidad",
        "discipline_en": "Statistics / Probability",
        "module": "de_rerum_computabilium.reconstructions.galton_quincunx.algorithm",
    },
    "slide-rule": {
        "title": "Multiplicación con regla de cálculo",
        "title_en": "Slide Rule Multiplication",
        "era": "Siglos XVII-XX",
        "era_en": "17th-20th Century",
        "discipline": "Cálculo mecánico",
        "discipline_en": "Mechanical Calculation",
        "module": "de_rerum_computabilium.reconstructions.slide_rule.algorithm",
    },
    "merton-mean-speed": {
        "title": "Teorema de la velocidad media de Merton",
        "title_en": "Merton Mean Speed Theorem",
        "era": "Baja Edad Media (década de 1330)",
        "era_en": "High Middle Ages (1330s)",
        "discipline": "Cinemática",
        "discipline_en": "Kinematics",
        "module": "de_rerum_computabilium.reconstructions.merton_mean_speed.algorithm",
    },
    "prony-cadastre": {
        "title": "Catastro de Gaspard de Prony (nivel 3)",
        "title_en": "Gaspard de Prony's Cadastre (Tier 3)",
        "era": "Revolución francesa (década de 1790)",
        "era_en": "French Revolution (1790s)",
        "discipline": "Fábrica de cálculo humano",
        "discipline_en": "Human Computing Factory",
        "module": "de_rerum_computabilium.reconstructions.prony_cadastre.algorithm",
    },
    "shanks-pi": {
        "title": "Pi de William Shanks (707 dígitos)",
        "title_en": "William Shanks' Pi (707 digits)",
        "era": "Inglaterra victoriana (1873)",
        "era_en": "Victorian England (1873)",
        "discipline": "Teoría de números",
        "discipline_en": "Number Theory",
        "module": "de_rerum_computabilium.reconstructions.shanks_pi.algorithm",
    },
    "newton-algebraic": {
        "title": "Sustitución algebraica de Newton",
        "title_en": "Newton's Algebraic Substitution",
        "era": "Edad Moderna temprana (1669)",
        "era_en": "Early Modern (1669)",
        "discipline": "Cálculo / Álgebra",
        "discipline_en": "Calculus / Algebra",
        "module": "de_rerum_computabilium.reconstructions.newton_algebraic.algorithm",
    },
    "madhava-sine": {
        "title": "Serie del seno de Madhava",
        "title_en": "Madhava Sine Series",
        "era": "Kerala, siglo XIV (India)",
        "era_en": "14th-Century Kerala (India)",
        "discipline": "Trigonometría / Series infinitas",
        "discipline_en": "Trigonometry / Infinite Series",
        "module": "de_rerum_computabilium.reconstructions.madhava_sine.algorithm",
    },
    "archimedes-pi": {
        "title": "Pi de Arquímedes (método de exhaución)",
        "title_en": "Archimedes Pi (Method of Exhaustion)",
        "era": "Grecia helenística (c. 250 a. C.)",
        "era_en": "Hellenistic Greece (c. 250 BC)",
        "discipline": "Geometría",
        "discipline_en": "Geometry",
        "module": "de_rerum_computabilium.reconstructions.archimedes_pi.algorithm",
    },
}

LANG_OPTION_HELP = "Idioma de salida (es|en; por defecto: es). / Output language (es|en; default: es)."


def _resolve_lang(ctx: click.Context, lang: Optional[str]) -> str:
    if lang:
        return lang.lower()
    if ctx and isinstance(ctx.obj, dict) and ctx.obj.get("lang"):
        return str(ctx.obj["lang"]).lower()
    return "es"


def _tr(lang: str, es: str, en: str) -> str:
    return en if lang == "en" else es


def _info_field(info: dict, key: str, lang: str) -> str:
    if lang == "en":
        return info.get(f"{key}_en", info[key])
    return info[key]


def _print_cost(trace, lang: str) -> None:
    console.print(
        _tr(
            lang,
            f"Costo histórico de trabajo: {trace.total_cost()} operaciones",
            f"Historical labor cost: {trace.total_cost()} operations",
        )
    )


@click.group()
@click.option("--lang", type=click.Choice(["es", "en"], case_sensitive=False), default=None, help=LANG_OPTION_HELP)
@click.pass_context
def main(ctx, lang):
    """DE RERUM COMPUTABILIUM: Historia ejecutable del cálculo numérico. / An executable history of calculation."""
    ctx.ensure_object(dict)
    ctx.obj["lang"] = (lang or "es").lower()


@main.command()
@click.option("--lang", type=click.Choice(["es", "en"], case_sensitive=False), default=None, help=LANG_OPTION_HELP)
@click.pass_context
def list(ctx, lang):
    """Listar las reconstrucciones históricas disponibles. / List available historical reconstructions."""
    active_lang = _resolve_lang(ctx, lang)
    table = Table(
        title=_tr(active_lang, "Corpus de reconstrucciones", "Corpus of Reconstructions"),
        show_header=True,
        header_style="bold magenta",
    )
    table.add_column("ID", style="cyan")
    table.add_column(_tr(active_lang, "Título", "Title"), style="white")
    table.add_column(_tr(active_lang, "Época histórica", "Historical Era"), style="green")
    table.add_column(_tr(active_lang, "Disciplina", "Discipline"), style="yellow")

    for rid, info in RECONSTRUCTIONS.items():
        table.add_row(
            rid,
            _info_field(info, "title", active_lang),
            _info_field(info, "era", active_lang),
            _info_field(info, "discipline", active_lang),
        )

    console.print(table)


@main.command()
@click.argument("reconstruction_id")
@click.option("--lang", type=click.Choice(["es", "en"], case_sensitive=False), default=None, help=LANG_OPTION_HELP)
@click.pass_context
def show(ctx, reconstruction_id, lang):
    """Mostrar detalles de una reconstrucción específica. / Show details for a specific reconstruction."""
    active_lang = _resolve_lang(ctx, lang)
    if reconstruction_id not in RECONSTRUCTIONS:
        console.print(
            _tr(
                active_lang,
                f"[red]Error: Reconstrucción '{reconstruction_id}' no encontrada.[/red]",
                f"[red]Error: Reconstruction '{reconstruction_id}' not found.[/red]",
            )
        )
        return

    info = RECONSTRUCTIONS[reconstruction_id]
    console.print(f"\n[bold]{_info_field(info, 'title', active_lang)}[/bold]")
    console.print(f"{_tr(active_lang, 'Época', 'Era')}: {_info_field(info, 'era', active_lang)}")
    console.print(f"{_tr(active_lang, 'Disciplina', 'Discipline')}: {_info_field(info, 'discipline', active_lang)}")
    console.print(
        _tr(
            active_lang,
            f"\nPara ejecutar esta reconstrucción, utilice: [bold]drc run {reconstruction_id}[/bold]\n",
            f"\nTo run this reconstruction, use: [bold]drc run {reconstruction_id}[/bold]\n",
        )
    )


@main.command()
@click.argument("reconstruction_id")
@click.option(
    "--mode",
    default="historical",
    help="Modo de ejecución (historical, modern, trace). / Execution mode (historical, modern, trace).",
)
@click.option(
    "--worksheet",
    is_flag=True,
    help="Generar una hoja de trabajo imprimible en Markdown. / Generate a printable Markdown worksheet.",
)
@click.option("--lang", type=click.Choice(["es", "en"], case_sensitive=False), default=None, help=LANG_OPTION_HELP)
@click.pass_context
def run(ctx, reconstruction_id, mode, worksheet, lang):
    """Ejecutar una reconstrucción histórica. / Run a historical reconstruction."""
    active_lang = _resolve_lang(ctx, lang)
    if reconstruction_id not in RECONSTRUCTIONS:
        console.print(
            _tr(
                active_lang,
                f"[red]Error: Reconstrucción '{reconstruction_id}' no encontrada.[/red]",
                f"[red]Error: Reconstruction '{reconstruction_id}' not found.[/red]",
            )
        )
        return

    title = _info_field(RECONSTRUCTIONS[reconstruction_id], "title", active_lang)
    trace = None

    if reconstruction_id == "babylonian-sqrt":
        from de_rerum_computabilium.reconstructions.babylonian_sqrt_ybc7289.algorithm import babylonian_sqrt
        from fractions import Fraction

        console.print(f"[bold cyan]{_tr(active_lang, f'Ejecutando {title}...', f'Running {title}...')}[/bold cyan]")
        trace = babylonian_sqrt(2, Fraction(3, 2), iterations=2)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (decimal)', 'Result (Decimal)')}: {float(trace.steps[-1].result):.7f}"
            )
            console.print(
                f"{_tr(active_lang, 'Resultado (sexagesimal)', 'Result (Sexagesimal)')}: {trace.steps[-1].precision}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "napier-logarithm":
        from de_rerum_computabilium.reconstructions.napier_logarithms.algorithm import NapierTableBuilder

        console.print(f"[bold cyan]{_tr(active_lang, f'Ejecutando {title}...', f'Running {title}...')}[/bold cyan]")
        builder = NapierTableBuilder()
        builder.build_first_table()
        trace = builder.trace
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                _tr(active_lang, "Primera tabla construida (101 valores).", "Built First Table (101 values).")
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "jiuzhang-cuberoot":
        from de_rerum_computabilium.reconstructions.jiuzhang_suanshu_cuberoot.algorithm import chinese_cube_root

        N = click.prompt(
            _tr(active_lang, "Ingrese un entero para calcular su raíz cúbica", "Enter an integer to find its cube root"),
            type=int,
            default=1860872,
        )
        console.print(
            f"[bold cyan]{_tr(active_lang, f'Ejecutando {title} para {N}...', f'Running {title} for {N}...')}[/bold cyan]"
        )

        trace = chinese_cube_root(N)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado (raíz)', 'Result (Root)')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "euclid-gcd":
        from de_rerum_computabilium.reconstructions.euclid_gcd.algorithm import euclidean_algorithm_historical

        a = click.prompt(
            _tr(active_lang, "Ingrese el primer entero (magnitud)", "Enter first integer (magnitude)"),
            type=int,
            default=1071,
        )
        b = click.prompt(
            _tr(active_lang, "Ingrese el segundo entero (magnitud)", "Enter second integer (magnitude)"),
            type=int,
            default=462,
        )
        console.print(
            f"[bold cyan]{_tr(active_lang, f'Ejecutando {title} para {a} y {b}...', f'Running {title} for {a} and {b}...')}[/bold cyan]"
        )

        trace = euclidean_algorithm_historical(a, b)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (máxima medida común)', 'Result (Greatest Common Measure)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "babbage-engine":
        from de_rerum_computabilium.reconstructions.babbage_difference_engine.algorithm import babbage_engine

        cycles = click.prompt(
            _tr(active_lang, "Ingrese la cantidad de ciclos a ejecutar", "Enter number of cycles to run"),
            type=int,
            default=5,
        )
        console.print(f"[bold cyan]{_tr(active_lang, f'Ejecutando {title}...', f'Running {title}...')}[/bold cyan]")

        trace = babbage_engine(cycles, 41, 2, 2)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado final', 'Final Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "prosthaphaeresis":
        from de_rerum_computabilium.reconstructions.prosthaphaeresis.algorithm import ProsthaphaeresisComputer

        x = click.prompt(
            _tr(active_lang, "Ingrese el primer número a multiplicar", "Enter first number to multiply"),
            type=float,
            default=314.15,
        )
        y = click.prompt(
            _tr(active_lang, "Ingrese el segundo número a multiplicar", "Enter second number to multiply"),
            type=float,
            default=271.82,
        )
        console.print(f"[bold cyan]{_tr(active_lang, f'Ejecutando {title}...', f'Running {title}...')}[/bold cyan]")

        computer = ProsthaphaeresisComputer()
        trace = computer.multiply(x, y)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado', 'Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "ptolemy-chords":
        from de_rerum_computabilium.reconstructions.ptolemy_chords.algorithm import ptolemy_chords_reconstruction

        console.print(f"[bold cyan]{_tr(active_lang, f'Ejecutando {title}...', f'Running {title}...')}[/bold cyan]")

        trace = ptolemy_chords_reconstruction()
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Interpolación final (Crd 1)', 'Final Interpolation (Crd 1)')}: {trace.steps[-1].precision}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "runge-kutta":
        from de_rerum_computabilium.reconstructions.runge_kutta.algorithm import runge_kutta_historical

        console.print(
            f"[bold cyan]{_tr(active_lang, f'Ejecutando {title} (dy/dx = y)...', f'Running {title} (dy/dx = y)...')}[/bold cyan]"
        )

        trace = runge_kutta_historical(1.0, 0.1)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (y en el paso siguiente)', 'Result (y at next step)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "egyptian-multiplication":
        from de_rerum_computabilium.reconstructions.egyptian_multiplication.algorithm import egyptian_multiplication

        a = click.prompt(_tr(active_lang, "Ingrese el primer número", "Enter first number"), type=int, default=23)
        b = click.prompt(_tr(active_lang, "Ingrese el segundo número", "Enter second number"), type=int, default=15)
        trace = egyptian_multiplication(a, b)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado', 'Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "alkhwarizmi-quadratic":
        from de_rerum_computabilium.reconstructions.alkhwarizmi_quadratic.algorithm import al_khwarizmi_quadratic

        p = click.prompt(
            _tr(active_lang, "Ingrese p para x^2 + px = q", "Enter p for x^2 + px = q"),
            type=float,
            default=10.0,
        )
        q = click.prompt(_tr(active_lang, "Ingrese q", "Enter q"), type=float, default=39.0)
        trace = al_khwarizmi_quadratic(p, q)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado (raíz)', 'Result (Root)')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "suanpan-addition":
        from de_rerum_computabilium.reconstructions.suanpan_addition.algorithm import suanpan_addition

        a = click.prompt(_tr(active_lang, "Ingrese el primer número", "Enter first number"), type=int, default=274)
        b = click.prompt(_tr(active_lang, "Ingrese el segundo número", "Enter second number"), type=int, default=189)
        trace = suanpan_addition(a, b)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado', 'Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "briggs-logarithm":
        from de_rerum_computabilium.reconstructions.briggs_logarithm.algorithm import briggs_logarithm

        x = click.prompt(
            _tr(active_lang, "Ingrese x para calcular log10(x)", "Enter x to find log10(x)"),
            type=float,
            default=2.0,
        )
        trace = briggs_logarithm(x)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado', 'Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "galton-quincunx":
        from de_rerum_computabilium.reconstructions.galton_quincunx.algorithm import galton_quincunx

        beans = click.prompt(_tr(active_lang, "Ingrese la cantidad de bolillas", "Enter number of beans"), type=int, default=100)
        rows = click.prompt(_tr(active_lang, "Ingrese la cantidad de filas", "Enter number of rows"), type=int, default=10)
        trace = galton_quincunx(beans, rows)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (distribución)', 'Result (Distribution)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "slide-rule":
        from de_rerum_computabilium.reconstructions.slide_rule.algorithm import slide_rule_multiply

        a = click.prompt(_tr(active_lang, "Ingrese el primer número", "Enter first number"), type=float, default=2.5)
        b = click.prompt(_tr(active_lang, "Ingrese el segundo número", "Enter second number"), type=float, default=3.2)
        trace = slide_rule_multiply(a, b)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado', 'Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "merton-mean-speed":
        from de_rerum_computabilium.reconstructions.merton_mean_speed.algorithm import merton_mean_speed

        vi = click.prompt(_tr(active_lang, "Ingrese la velocidad inicial", "Enter initial velocity"), type=float, default=0.0)
        vf = click.prompt(_tr(active_lang, "Ingrese la velocidad final", "Enter final velocity"), type=float, default=10.0)
        t = click.prompt(_tr(active_lang, "Ingrese el tiempo", "Enter time"), type=float, default=5.0)
        trace = merton_mean_speed(vi, vf, t)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (distancia)', 'Result (Distance)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "prony-cadastre":
        from de_rerum_computabilium.reconstructions.prony_cadastre.algorithm import prony_cadastre_tier3

        trace = prony_cadastre_tier3(0.0, 0.01, -0.0001, 0.000001, 5)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (secuencia)', 'Result (Sequence)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "shanks-pi":
        from de_rerum_computabilium.reconstructions.shanks_pi.algorithm import shanks_pi

        digits = click.prompt(
            _tr(active_lang, "Ingrese la cantidad de dígitos de Pi a calcular", "Enter digits of Pi to calculate"),
            type=int,
            default=20,
        )
        trace = shanks_pi(digits)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado', 'Result')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "newton-algebraic":
        from de_rerum_computabilium.reconstructions.newton_algebraic.algorithm import newton_algebraic_method

        trace = newton_algebraic_method(2.0, 3)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (aprox. de raíz)', 'Result (Root approx)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    elif reconstruction_id == "madhava-sine":
        from de_rerum_computabilium.reconstructions.madhava_sine.algorithm import madhava_sine

        arc = click.prompt(
            _tr(
                active_lang,
                "Ingrese el arco en minutos (ej. 1800 para 30 grados)",
                "Enter arc in minutes (e.g. 1800 for 30 deg)",
            ),
            type=float,
            default=1800.0,
        )
        trace = madhava_sine(arc)
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(f"{_tr(active_lang, 'Resultado (R*sen)', 'Result (R*sin)')}: {trace.steps[-1].result}")
            _print_cost(trace, active_lang)

    elif reconstruction_id == "archimedes-pi":
        from de_rerum_computabilium.reconstructions.archimedes_pi.algorithm import archimedes_pi

        trace = archimedes_pi()
        if mode == "trace":
            console.print(trace.format(active_lang))
        else:
            console.print(
                f"{_tr(active_lang, 'Resultado (razón del 96-ágono inscrito)', 'Result (Inscribed 96-gon Ratio)')}: {trace.steps[-1].result}"
            )
            _print_cost(trace, active_lang)

    if worksheet and trace is not None:
        from de_rerum_computabilium.core.worksheet import generate_worksheet

        filename = f"{reconstruction_id}_worksheet.md"
        generate_worksheet(trace, filename, lang=active_lang)
        console.print(
            _tr(
                active_lang,
                f"[bold green]Hoja de trabajo generada en {filename}[/bold green]",
                f"[bold green]Worksheet generated at {filename}[/bold green]",
            )
        )


if __name__ == "__main__":
    main()
