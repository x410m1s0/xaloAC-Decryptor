# xaloAC
"""CLI Output Formatters - Zenginleştirilmiş"""
from __future__ import annotations
from typing import List, Dict, Any
from rich.table import Table, box
from rich.console import Console
from rich.text import Text
from rich.panel import Panel
from rich.layout import Layout
from rich.columns import Columns
from rich.progress import Progress, BarColumn, TextColumn
from rich.syntax import Syntax
from rich.tree import Tree
import json

console = Console()

def format_passwords(passwords: List[Dict[str, str]]) -> Table:
    """Şifreleri tablo olarak formatla"""
    table = Table(
        title="[bold red]🔑 Şifreler[/bold red]",
        show_lines=True,
        box=box.HEAVY_HEAD,
        header_style="bold cyan",
    )
    table.add_column("Site", style="cyan", width=35)
    table.add_column("Kullanıcı", style="green", width=25)
    table.add_column("Şifre", style="red", width=30)
    table.add_column("Güç", width=10)
    
    for p in passwords:
        strength = "🔴" if len(p.get("password", "")) < 8 else "🟡" if len(p.get("password", "")) < 12 else "🟢"
        table.add_row(
            p.get("url", "")[:35],
            p.get("username", "")[:25],
            p.get("password", ""),
            strength,
        )
    
    return table

def format_cookies(cookies: List[Dict[str, Any]]) -> Table:
    """Çerezleri tablo olarak formatla"""
    table = Table(title="[bold yellow]🍪 Çerezler[/bold yellow]", box=box.ROUNDED)
    table.add_column("Domain", style="cyan", width=25)
    table.add_column("İsim", style="green", width=20)
    table.add_column("Değer", style="yellow", width=35)
    table.add_column("Güvenli", width=8)
    
    for c in cookies[:30]:
        table.add_row(
            c.get("domain", "")[:25],
            c.get("name", "")[:20],
            c.get("value", "")[:35],
            "✅" if c.get("secure") else "❌",
        )
    
    return table

def format_summary(summary: Dict[str, int]) -> Panel:
    """Özet paneli"""
    text = Text()
    emojis = {
        "passwords": "🔑",
        "cookies": "🍪",
        "cards": "💳",
        "history": "📜",
        "bookmarks": "📑",
        "autofill": "📝",
        "total": "📊",
    }
    
    for key, count in summary.items():
        emoji = emojis.get(key, "•")
        text.append(f"{emoji} {key}: ", style="bold")
        text.append(f"{count}\n", style="green")
    
    return Panel(text, title="[bold]Analiz Özeti[/bold]", border_style="cyan")

def format_system_info(info: Dict[str, str]) -> Panel:
    """Sistem bilgisi paneli"""
    layout = Layout()
    layout.split_column(
        Layout(Panel(f"🖥️ {info.get('computer_name', '?')}")),
        Layout(Panel(f"👤 {info.get('username', '?')}")),
    )
    
    tree = Tree("Sistem Bilgisi")
    tree.add(f"IP: {info.get('ip_address', '?')}")
    tree.add(f"OS: {info.get('os_version', '?')}")
    tree.add(f"CPU: {info.get('cpu', '?')}")
    tree.add(f"RAM: {info.get('ram_gb', '?')} GB")
    
    return Panel(tree, title="[bold cyan]Sistem[/bold cyan]", border_style="cyan")

def format_json_output(data: Dict[str, Any]) -> str:
    """JSON formatında çıktı"""
    return json.dumps(data, indent=2, ensure_ascii=False)

def format_error(message: str) -> Panel:
    """Hata paneli"""
    return Panel(
        f"[bold red]❌ {message}[/bold red]",
        border_style="red",
        title="HATA",
    )

def format_success(message: str) -> Panel:
    """Başarı paneli"""
    return Panel(
        f"[bold green]✅ {message}[/bold green]",
        border_style="green",
        title="BAŞARILI",
    )

def format_progress_bar() -> Progress:
    """İlerleme çubuğu"""
    return Progress(
        TextColumn("[progress.description]{task.description}"),
        BarColumn(bar_width=None),
        TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
        console=console,
    )