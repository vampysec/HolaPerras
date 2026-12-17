#!/usr/bin/env python3
# holaperras.py - Descarga el audio en MP3 de YouTube, uno solo o playlist completa
# Uso:
#   python holaperras.py <url>
#   python holaperras.py        (te pide la URL)
# Los videos se guardan en la carpeta ~/Vamps

import os
import sys

try:
    import yt_dlp
except ImportError:
    print("Falta yt-dlp. Instalalo con: pip install yt-dlp")
    sys.exit(1)

CARPETA = os.path.join(os.path.expanduser("~"), "Vamps")


def main():
    if len(sys.argv) > 1:
        url = sys.argv[1].strip()
    else:
        url = input("Pega la URL del video o playlist: ").strip()

    if not url:
        print("No pegaste ninguna URL.")
        return

    os.makedirs(CARPETA, exist_ok=True)

    opciones = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(CARPETA, "%(title)s.%(ext)s"),
        "noplaylist": False,
        "ignoreerrors": True,
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url])

    print("\nListo, guardado en:", CARPETA)


if __name__ == "__main__":
    main()
