#!/usr/bin/env python3
"""
YouTube Downloader for Termux
===============================

Un script para descargar videos de YouTube con interfaz decorada y opción de calidad.

Requisitos:
- Python 3.x
- pytube
- rich

Instalación de dependencias:
    pip install pytube rich

Uso:
    python youtube_downloader.py
"""

from pytube import YouTube
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import print
from rich.table import Table
import os
import re

# Inicializar consola con colores
console = Console()

# Logo de YouTube en ASCII
YOUTUBE_LOGO = """
[bold red]
  _____ _____ _____ _____ _____ _____ _____ _____
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
 |    -|    -|    -|    -|    -|    -|    -|    -|
 |__|__|_____|_____|_____|_____|_____|_____|
[/bold red]
"""

# Función para validar URL de YouTube
def is_valid_youtube_url(url):
    """Valida si la URL es de YouTube."""
    pattern = r'(https?://)?(www\.)?(youtube|youtu|youtube-nocookie)\.(com|be)/(watch\?v=|embed/|v/|.+\?v=)?([^&=%\?]{11})'
    return re.match(pattern, url)

# Función para mostrar el menú de calidades
def show_quality_menu(streams):
    """Muestra un menú para seleccionar la calidad del video."""
    table = Table(title="[bold yellow]Selecciona la calidad de descarga[/bold yellow]")
    table.add_column("ID", style="cyan", no_wrap=True)
    table.add_column("Calidad", style="magenta")
    table.add_column("Tipo", style="green")
    table.add_column("Tamaño", style="blue")
    
    for i, stream in enumerate(streams, 1):
        table.add_row(
            str(i),
            stream.resolution if stream.resolution else "Audio",
            "Video" if stream.includes_video_track else "Audio",
            f"{stream.filesize_mb:.2f} MB" if stream.filesize_mb else "N/A"
        )
    
    console.print(table)
    
    while True:
        try:
            choice = console.input("[bold green]Ingresa el ID de la calidad que deseas descargar: [/bold green]")
            if not choice.isdigit() or int(choice) < 1 or int(choice) > len(streams):
                console.print("[bold red]Opción inválida. Intenta de nuevo.[/bold red]")
                continue
            return streams[int(choice) - 1]
        except ValueError:
            console.print("[bold red]Opción inválida. Intenta de nuevo.[/bold red]")

# Función principal
def main():
    """Función principal del script."""
    console.print(Panel.fit(YOUTUBE_LOGO, title="[bold yellow]YouTube Downloader[/bold yellow]", border_style="red"))
    console.print("[bold green]¡Bienvenido al YouTube Downloader para Termux![/bold green]\n")
    
    # Pedir URL al usuario
    while True:
        url = console.input("[bold cyan]Ingresa la URL del video de YouTube: [/bold cyan]").strip()
        if not url:
            console.print("[bold red]La URL no puede estar vacía.[/bold red]")
            continue
        if not is_valid_youtube_url(url):
            console.print("[bold red]URL inválida. Asegúrate de que sea una URL de YouTube.[/bold red]")
            continue
        break
    
    try:
        # Crear objeto YouTube
        yt = YouTube(url)
        
        # Mostrar información del video
        console.print(Panel.fit(
            f"[bold yellow]Título:[/bold yellow] {yt.title}\n"
            f"[bold yellow]Autor:[/bold yellow] {yt.author}\n"
            f"[bold yellow]Duración:[/bold yellow] {yt.length // 60}:{yt.length % 60:02d}\n"
            f"[bold yellow]Vistas:[/bold yellow] {yt.views:,}",
            title="[bold magenta]Información del video[/bold magenta]",
            border_style="blue"
        ))
        
        # Filtrar streams disponibles
        streams = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc()
        
        if not streams:
            console.print("[bold red]No se encontraron streams disponibles para este video.[/bold red]")
            return
        
        # Mostrar menú de calidades
        selected_stream = show_quality_menu(streams)
        
        # Confirmar descarga
        console.print(f"\n[bold yellow]Descargando:[/bold yellow] {yt.title}")
        console.print(f"[bold yellow]Calidad:[/bold yellow] {selected_stream.resolution if selected_stream.resolution else 'Audio'}")
        console.print(f"[bold yellow]Tamaño:[/bold yellow] {selected_stream.filesize_mb:.2f} MB\n")
        
        # Descargar el video
        download_path = os.path.expanduser("~/Downloads")
        os.makedirs(download_path, exist_ok=True)
        
        console.print("[bold green]Descargando...[/bold green]")
        selected_stream.download(output_path=download_path)
        
        console.print(f"\n[bold green]¡Descarga completada![/bold green]")
        console.print(f"[bold yellow]Ubicación:[/bold yellow] {download_path}/{yt.title}.mp4")
        
    except Exception as e:
        console.print(f"[bold red]Ocurrió un error: {e}[/bold red]")

if __name__ == "__main__":
    main()
