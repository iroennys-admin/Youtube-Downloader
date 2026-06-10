# YouTube Downloader for Termux

![YouTube Logo](https://www.youtube.com/img/desktop/yt_1200.png)

Un script para descargar videos de YouTube directamente desde Termux con una interfaz decorada y opción para elegir la calidad del video.

## Características
- ✅ Interfaz decorada con colores usando `rich`.
- ✅ Validación de URLs de YouTube.
- ✅ Opción para elegir calidad de descarga (video o audio).
- ✅ Manejo de errores y mensajes claros.
- ✅ Descarga en la carpeta `~/Downloads`.

## Requisitos
- Python 3.x
- `pytube`
- `rich`

## Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/iroennys-admin/Youtube-Downloader.git
cd Youtube-Downloader
```

### 2. Instalar dependencias
```bash
pip install pytube rich
```

### 3. Ejecutar el script
```bash
python youtube_downloader.py
```

## Uso
1. Ejecuta el script:
   ```bash
   python youtube_downloader.py
   ```
2. Ingresa la URL del video de YouTube cuando se te solicite.
3. Selecciona la calidad de descarga desde el menú interactivo.
4. ¡Disfruta de tu video descargado en `~/Downloads`!

## Ejemplo
```
  _____ _____ _____ _____ _____ _____ _____ _____
 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
 |    -|    -|    -|    -|    -|    -|    -|    -|
 |__|__|_____|_____|_____|_____|_____|_____|

¡Bienvenido al YouTube Downloader para Termux!

Ingresa la URL del video de YouTube: https://www.youtube.com/watch?v=dQw4w9WgXcQ

┌─────────────────────────────────────────────────────────────────────────────┐
│ [bold magenta]Información del video[/bold magenta]                          │
├─────────────────────────────────────────────────────────────────────────────┤
│ [bold yellow]Título:[/bold yellow] Rick Astley - Never Gonna Give You Up     │
│ [bold yellow]Autor:[/bold yellow] RickAstleyVEVO                             │
│ [bold yellow]Duración:[/bold yellow] 3:33                                    │
│ [bold yellow]Vistas:[/bold yellow] 1,234,567,890                            │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────────────────┐
│ [bold yellow]Selecciona la calidad de descarga[/bold yellow]                  │
├────┬─────────────────────────┬──────────┬───────────────────────────────────┤
│ ID │ Calidad                 │ Tipo     │ Tamaño                              │
├────┼─────────────────────────┼──────────┼───────────────────────────────────┤
│ 1  │ 1080p                   │ Video    │ 50.25 MB                            │
│ 2  │ 720p                    │ Video    │ 30.12 MB                            │
│ 3  │ 480p                    │ Video    │ 15.50 MB                            │
│ 4  │ 360p                    │ Video    │ 8.25 MB                             │
│ 5  │ 144p                    │ Video    │ 3.10 MB                             │
└────┴─────────────────────────┴──────────┴───────────────────────────────────┘

Ingresa el ID de la calidad que deseas descargar: 2

[bold green]Descargando...[/bold green]

[bold green]¡Descarga completada![/bold green]
[bold yellow]Ubicación:[/bold yellow] /data/data/com.termux/files/home/Downloads/Rick Astley - Never Gonna Give You Up.mp4
```

## Contribuciones
Si deseas contribuir a este proyecto, sigue estos pasos:
1. Haz un fork del repositorio.
2. Crea una rama con tu nueva funcionalidad: `git checkout -b nueva-funcionalidad`.
3. Haz commit de tus cambios: `git commit -m "Agrega nueva funcionalidad"`.
4. Haz push a la rama: `git push origin nueva-funcionalidad`.
5. Abre un Pull Request.

## Licencia
Este proyecto está bajo la licencia MIT. Consulta el archivo [LICENSE](LICENSE) para más detalles.

## Contacto
Si tienes alguna pregunta o sugerencia, no dudes en contactarme:
- GitHub: [iroennys-admin](https://github.com/iroennys-admin)
- Email: iroennys-admin@example.com

¡Espero que disfrutes usando este script! 🎥🚀
