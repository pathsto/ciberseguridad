"""Prueba tu arreglos.js con pruebas.html, en un navegador sin ventana.

Trabaja con una copia: no cambia tus archivos ni usa la red. Necesita Chrome, Chromium o Edge.
"""
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
NOMBRES = ("google-chrome", "google-chrome-stable", "chrome", "chromium", "chromium-browser", "microsoft-edge", "msedge")
RUTAS = (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
)


def navegador():
    if "NAVEGADOR" in os.environ:
        return shutil.which(os.environ["NAVEGADOR"])
    return next((r for r in map(shutil.which, NOMBRES + RUTAS) if r), None)


def a_mano(motivo):
    print(f"{motivo}\nAbrí pruebas.html con tu navegador: hace las mismas pruebas y muestra el resultado al pie.")
    sys.exit(2)


def main(carpeta):
    propio = carpeta / "arreglos.js"
    if not propio.is_file():
        sys.exit(f"FALLA no encontré arreglos.js en {carpeta}")
    try:
        texto = propio.read_text("utf-8-sig")
    except UnicodeDecodeError:
        sys.exit("FALLA arreglos.js no está guardado en UTF-8")
    codigo = re.sub(r"^\s*//.*$", "", texto, flags=re.M)
    if "____" in codigo:
        sys.exit("FALLA en arreglos.js queda un hueco sin completar: ____")
    if "innerHTML" in codigo:
        print("MIRÁ  arreglos.js usa innerHTML: fijate de dónde sale el texto que recibe")

    programa = navegador()
    if not programa:
        a_mano("No encontré Chrome, Chromium ni Edge.")
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        copia = Path(tmp) / "pagina"
        shutil.copytree(LAB / "inicial", copia)
        (copia / "arreglos.js").write_text(texto, "utf-8")
        orden = [programa, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={Path(tmp) / 'perfil'}",
                 "--dump-dom", (copia / "pruebas.html").as_uri()]
        try:
            r = subprocess.run(orden, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=60)
        except (OSError, subprocess.TimeoutExpired):
            a_mano("El navegador no arrancó o no terminó.")
        hallado = re.search(r'<pre id="resultado">(.*?)</pre>', r.stdout.decode("utf-8", "replace"), re.S)
    if not hallado:
        a_mano("El navegador no mostró el resultado de las pruebas.")
    resultado = html.unescape(hallado[1])
    print(resultado)
    sys.exit(0 if resultado.endswith("Todo bien.") else 1)


if __name__ == "__main__":
    # En algunas consolas de Windows no entran todos los signos: se reemplazan en lugar de cortar.
    sys.stdout.reconfigure(errors="replace")
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
