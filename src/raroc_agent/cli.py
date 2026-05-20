import sys
from pathlib import Path
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from raroc_agent.config import Settings
from raroc_agent.loader import load_system_prompt
from raroc_agent.agent import RarocAgent

console = Console()

WELCOME = """
**Asistente RAROC - Banca March**

Soy un agente de IA especializado en la metodología RAROC.
Puedo ayudarte con:
- Interpretación de resultados de la herramienta
- Diagnóstico de valores extraños (RAROC 999%, negativos, etc.)
- Dudas metodológicas sobre el cálculo

Escribe `reset` para iniciar una nueva conversación.
Escribe `exit` o pulsa Ctrl+C para salir.
"""


def build_agent() -> RarocAgent:
    """Initialize settings, load docs, build agent."""
    settings = Settings()
    docs_dir = Path(settings.docs_dir)
    system_prompt = load_system_prompt(docs_dir)
    return RarocAgent(system_prompt=system_prompt, settings=settings)


def run_interactive(agent: RarocAgent) -> None:
    """Start the interactive REPL loop."""
    console.print(Panel(Markdown(WELCOME), border_style="blue"))

    while True:
        try:
            user_input = console.input("\n[bold cyan]Tú:[/bold cyan] ").strip()
        except (KeyboardInterrupt, EOFError):
            console.print("\n[dim]Hasta luego.[/dim]")
            break

        if not user_input:
            continue

        if user_input.lower() == "exit":
            console.print("[dim]Hasta luego.[/dim]")
            break

        if user_input.lower() == "reset":
            agent.reset()
            console.print("[dim]Conversación reiniciada.[/dim]")
            continue

        console.print("\n[bold green]Agente:[/bold green]")
        try:
            with console.status("[dim]Pensando...[/dim]"):
                reply = agent.ask(user_input)
            console.print(Markdown(reply))
        except Exception as e:
            console.print(f"[red]Error consultando el agente:[/red] {e}")


def run_single_query(agent: RarocAgent, query: str) -> None:
    """Run a single query and print the result (for scripted use)."""
    try:
        reply = agent.ask(query)
        console.print(Markdown(reply))
    except Exception as e:
        console.print(f"[red]Error consultando el agente:[/red] {e}")
        sys.exit(1)


def main() -> None:
    """Entry point — interactive mode or single query from args."""
    try:
        agent = build_agent()
    except FileNotFoundError as e:
        console.print(f"[red]Error:[/red] {e}")
        sys.exit(1)
    except ValueError as e:
        console.print(f"[red]Configuración:[/red] {e}")
        sys.exit(1)

    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        run_single_query(agent, query)
    else:
        run_interactive(agent)
