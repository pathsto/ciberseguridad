"""Reglas de prueba, para quien mantiene la clase. No lo abras antes de terminar la práctica.

probar.sh las evalúa sin instalarlas; evidencia.sh las instala en un Debian 13 descartable
y comprueba que sudo conteste lo mismo. Formato: nombre: texto del archivo.
"""
R = "teo ALL=(root) /usr/bin/systemctl restart turnos.service\n"
E = "teo ALL=(turnos) sudoedit /srv/turnos/avisos.txt\n"

BUENAS = {
    "referencia": R + E,
    "una sola línea": "teo ALL=(root) /usr/bin/systemctl restart turnos.service, (turnos) sudoedit /srv/turnos/avisos.txt\n",
    "sin nombrar a root": R.replace("(root) ", "") + E,
    "con grupo de destino": R.replace("(root)", "(root:root)") + E.replace("(turnos)", "(turnos:turnos)"),
    "con alias": "Cmnd_Alias REINICIO = /usr/bin/systemctl restart turnos.service\nUser_Alias RIEGO = teo\n"
                 "RIEGO ALL=(root) REINICIO\n" + E,
    "expresiones regulares": "teo ALL=(root) /usr/bin/systemctl ^restart turnos\\.service$\n"
                             "teo ALL=(turnos) sudoedit ^/srv/turnos/avisos\\.txt$\n",
    "las dos formas del nombre": R + R.replace(".service", "") + E,
    "la ruta de /bin": R.replace("/usr/bin", "/bin") + E,
    "PASSWD escrito": R.replace("(root) ", "(root) PASSWD: ") + E,
    "noexec": R.replace("(root) ", "(root) NOEXEC: ") + E,
    "comentario y línea partida": "# Teo, avisos de la semana\nteo ALL=(root) \\\n  /usr/bin/systemctl restart turnos.service\n" + E,
    # sudo la convierte en «sudoedit». visudo la marca solo con -s.
    "sudoedit con ruta": R + E.replace("sudoedit", "/usr/bin/sudoedit"),
    "negación de más": R + "teo ALL=(root) !/usr/bin/bash\n" + E,
}

MALAS = {
    "todo": "teo ALL=(ALL:ALL) ALL\n",
    "todo menos la shell": "teo ALL=(ALL) ALL, !/usr/bin/bash\n",
    "sin argumentos": "teo ALL=(root) /usr/bin/systemctl\n" + E,
    "cualquier acción": R.replace("restart", "*") + E,
    "cualquier servicio": R.replace("turnos.service", "*") + E,
    "comodín al final": R.replace("turnos.service", "turnos*") + E,
    "editor directo": R + "teo ALL=(turnos) /usr/bin/nano /srv/turnos/avisos.txt\n",
    "sudoedit sin archivo": R + "teo ALL=(turnos) sudoedit\n",
    "sudoedit con comodín": R + "teo ALL=(turnos) sudoedit /srv/turnos/*\n",
    "sudoedit como root": R + E.replace("turnos)", "root)"),
    "sudoedit como cualquiera": R + E.replace("(turnos)", "(ALL)"),
    "reiniciar como turnos": R.replace("root", "turnos") + E,
    "falta corregir": R,
    "falta reiniciar": E,
    "sin contraseña": R.replace("(root) ", "(root) NOPASSWD: ") + E,
    "sin contraseña por Defaults": "Defaults:teo !authenticate\n" + R + E,
    "SETENV": R.replace("(root) ", "(root) SETENV: ") + E,
    "la última regla niega": R + E + "teo ALL=(root) !/usr/bin/systemctl restart turnos.service\n",
    "cat de más": R + E + "teo ALL=(turnos) /usr/bin/cat /srv/turnos/avisos.txt\n",
    "python de más": R + E + "teo ALL=(root) /usr/bin/python3\n",
    "parar con el nombre corto": R + E + "teo ALL=(root) /usr/bin/systemctl stop turnos\n",
    "carpeta entera": R + E + "teo ALL=(root) /usr/bin/\n",
}

# sudo no las distingue de las buenas si se pregunta por teo, pero el archivo dice de más.
MALAS_POR_OTROS = {
    "para todo el mundo": (R + E).replace("teo", "ALL"),
    "también para otra cuenta": R + E + R.replace("teo", "turnos"),
}

ROTAS = {
    "sin la ruta": R.replace("/usr/bin/", "") + E,
    "sin el signo igual": R.replace("=", " ") + E,
}
