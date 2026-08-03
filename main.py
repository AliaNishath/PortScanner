from concurrent.futures import ThreadPoolExecutor, as_completed
from rich.console import Console
from rich.progress import Progress
from rich.panel import Panel

from scanner.display import show_table
from scanner.scanner import scan_port, results
from scanner.report import save_report

console = Console()

# Project Banner
console.print(
    Panel.fit(
        "[bold cyan]PortScanner[/bold cyan]\n[white]Network Port Scanner[/white]",
        border_style="cyan",
    )
)

# User Input
try:
    target = input("Enter Target IP/Domain: ").strip()

    start_port = int(input("Enter Start Port: "))
    end_port = int(input("Enter End Port: "))

    if start_port < 1 or end_port > 65535:
        raise ValueError("Ports must be between 1 and 65535.")

    if start_port > end_port:
        raise ValueError("Start port cannot be greater than end port.")

except ValueError as e:
    console.print(f"[bold red]Error:[/bold red] {e}")
    exit()

# Scan Information
console.print(
    Panel.fit(
        f"[cyan]Target:[/cyan] {target}\n"
        f"[green]Port Range:[/green] {start_port} - {end_port}",
        title="PortScanner",
        border_style="cyan",
    )
)

# Start Scanning
with Progress() as progress:
    task = progress.add_task(
        "[green]Scanning Ports...",
        total=end_port - start_port + 1,
    )

    with ThreadPoolExecutor(max_workers=100) as executor:
        futures = [
            executor.submit(scan_port, target, port)
            for port in range(start_port, end_port + 1)
        ]

        for _ in as_completed(futures):
            progress.update(task, advance=1)

# Display Results
show_table()

# Save Report
save_report(results, target, start_port, end_port)

# Summary
console.print("\n[bold green]✓ Scan Completed Successfully[/bold green]")
console.print(f"[cyan]Target:[/cyan] {target}")
console.print(f"[yellow]Ports Scanned:[/yellow] {end_port - start_port + 1}")
console.print(f"[green]Open Ports Found:[/green] {len(results)}")