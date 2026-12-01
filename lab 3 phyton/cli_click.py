import click
from printer import PrinterService

@click.group()
def cli():
    pass

@cli.command("print")
@click.option("--output", "-o", default="tasks_click.pdf", help="Назва вихідного PDF-файлу.")
def print_tasks(output: str):
    printer = PrinterService()
    path = printer.generate_pdf(output_path=output)
    click.echo(f"[OK] PDF збережено: {path}")

if __name__ == "__main__":
    cli()
