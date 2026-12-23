"""Para quien mantiene la clase: escribe en una terminal como lo haría una persona.
Uso: teclado.py COMANDO < guion. Cada línea del guion: lo que hay que esperar, un tabulador y lo que se escribe."""
import os
import pty
import select
import sys
import time

pasos = [linea.rstrip("\n").split("\t") for linea in sys.stdin if linea.strip()]
pid, fd = pty.fork()
if pid == 0:
    os.execvp("bash", ["bash", "-c", sys.argv[1]])
visto = b""
limite = time.time() + 120
while time.time() < limite:
    if pasos and pasos[0][0].encode() in visto:
        time.sleep(0.3)
        os.write(fd, pasos.pop(0)[1].encode() + b"\n")
        visto = b""
    if select.select([fd], [], [], 0.2)[0]:
        try:
            trozo = os.read(fd, 4096)
        except OSError:
            break
        if not trozo:
            break
        visto += trozo
        sys.stdout.buffer.write(trozo)
        sys.stdout.flush()
print()
if pasos:
    sys.exit(f"No apareció: {pasos[0][0]}")
