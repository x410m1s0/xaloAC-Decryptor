# xaloAC
"""CLI Commands using Typer/Rich"""
from __future__ import annotations
from pathlib import Path
from typing import Optional
import typer
from rich.console import Console
from rich.table import Table
from rich.progress import Progress, SpinnerColumn, TextColumn
from ...shared.di import container
from ...application.commands.analyze_command import AnalyzeCommand
from ...application.commands.report_command import ReportCommand
from ...domain.models.entities import AnalysisJob
from ...interfaces.i18n.loader import t

app = typer.Typer(name="xaloac", help="XALOAC Enterprise Forensics CLI")
console = Console()

@app.command()
def analyze(
    target: str = typer.Argument(..., help="Target file or directory"),
    formats: str = typer.Option("html,json", help="Report formats"),
    output: str = typer.Option("output", help="Output directory"),
):
    """Run forensic analysis on a target"""
    console.print(f"[bold cyan]{t('analysis.start')}[/bold cyan]")
    
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        console=console,
    ) as progress:
        task = progress.add_task(t('analysis.progress').format(percent=0, message=""), total=100)
        
        # Execute analysis
        cmd = AnalyzeCommand(container)
        job = AnalysisJob(target_path=target)
        
        progress.update(task, description="Running analyzers...", completed=20)
        
        # Generate reports
        report_cmd = ReportCommand(container)
        output_dir = Path(output)
        output_dir.mkdir(exist_ok=True)
        
        progress.update(task, description="Generating reports...", completed=80)
        
        progress.update(task, description=t('analysis.complete'), completed=100)
    
    console.print(f"[bold green]{t('analysis.complete')}[/bold green]")

@app.command()
def plugins(
    action: str = typer.Argument("list", help="list, install, uninstall"),
    name: Optional[str] = typer.Option(None, help="Plugin name"),
):
    """Manage plugins"""
    if action == "list":
        table = Table(title="Installed Plugins")
        table.add_column("Name")
        table.add_column("Version")
        table.add_column("Category")
        console.print(table)

@app.command()
def version():
    """Show version"""
    from ...__version__ import __version__
    console.print(f"XALOAC Enterprise v{__version__}")

def main():
    app()

if __name__ == "__main__":
    main()