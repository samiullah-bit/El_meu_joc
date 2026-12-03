from rich.console import Console
from rich.panel import Panel

console = Console()

def mostrar(jugador):
    info = (
        f"[bold cyan]Nom:[/bold cyan] {jugador['nom']}\n"
        f"[bold green]Vida:[/bold green] {jugador['vida']} HP\n"
        f"[bold yellow]Or:[/bold yellow] {jugador['or']} monedes"
    )
    console.print(Panel(info, title="Estat del Jugador", expand=False))

if __name__ == "__main__":
    prova = {"nom": "Heroi", "vida": 85, "or": 10}
    mostrar(prova)
