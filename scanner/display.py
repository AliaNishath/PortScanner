from rich.console import Console
from rich.table import Table

console = Console()

table = Table(title="Open Ports")

table.add_column("Port", style="cyan", justify="center")
table.add_column("Service", style="green")
table.add_column("Banner", style="yellow")


def add_result(port, service, banner):
    table.add_row(str(port), service, banner)


def show_table():
    console.print(table)