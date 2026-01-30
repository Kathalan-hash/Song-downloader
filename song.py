import os
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
import yt_dlp

console = Console()

def clear():
    os.system("clear" if os.name != "nt" else "cls")

def banner():
    songd_art = r"""
  ████████╗ ██████╗ ███╗   ██╗
  ╚══██╔══╝██╔═══██╗████╗  ██║
     ██║   ██║   ██║██╔██╗ ██║
     ██║   ██║   ██║██║╚██╗██║
     ██║   ╚██████╔╝██║ ╚████║
     ╚═╝    ╚═════╝ ╚═╝  ╚═══╝
"""
    title = Text("Fast Song Downloader", style="bold cyan")
    console.print(Panel(songd_art + "\n", title=title, subtitle="[yellow]by @nex & nj[/yellow]", exp>

def download_song(song_name):
    os.makedirs("Sg-downloads", exist_ok=True)
    options = {
        "format": "bestaudio/best",
        "outtmpl": f"Sg-downloads/{song_name}.%(ext)s",
        "noplaylist": True,
        "quiet": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }
    console.print(f"[cyan]Searching and downloading: [bold]{song_name}[/bold][/cyan]")
    with yt_dlp.YoutubeDL(options) as ydl:
        ydl.download([f"ytsearch1:{song_name}"])
    return f"Sg-downloads/{song_name}.mp3"

def play_song(file_path):
    console.print(f"[green]Playing {file_path}[/green]")
    os.system(f"mpv '{file_path}'")  # Requires mpv installed

def main():
    clear()
    banner()
    song_name = console.input("[bold yellow]Enter song name: [/bold yellow]").strip()
    file_path = download_song(song_name)
    play_song(file_path)
    console.print("[bold green]Done! Exiting.[/bold green]")

if __name__ == "__main__":
    main()



