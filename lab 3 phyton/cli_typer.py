import typer
from printer import PrinterService

app = typer.Typer(help="CLI для менеджера завдань (Typer)")

@app.callback()
def main():
    """Керування завданнями через Typer."""
    pass

@app.command("print")
def print_tasks(output: str = typer.Option("tasks_typer.pdf", "--output", "-o", help="Шлях до PDF-файлу")):
    printer = PrinterService()
    path = printer.generate_pdf(output_path=output)
    typer.echo(f"[OK] PDF збережено: {path}")

if __name__ == "__main__":
    app()
