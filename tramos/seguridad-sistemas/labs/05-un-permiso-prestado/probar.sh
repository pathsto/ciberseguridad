#!/usr/bin/env bash
# Para quien mantiene la clase: comprueba el verificador con un usuario común, sin sudo.
# En la imagen de Debian 13 muestra además la práctica, que corrió al armarla.
set -euo pipefail
cd "$(dirname "$0")"
if [[ -f /evidencia/salida.txt ]]; then cat /evidencia/salida.txt; fi

for guion in vivero.sh evidencia.sh check.sh; do bash -n "$guion"; done
if [[ $(id -u) != 0 ]]; then
    ! bash vivero.sh crear 2> /dev/null || { echo 'vivero.sh corrió sin root' >&2; exit 1; }
    ! bash check.sh instalada 2> /dev/null || { echo 'check.sh instalada corrió sin root' >&2; exit 1; }
fi
if ! id -un > /dev/null 2>&1; then
    # visudo no corre para un número sin cuenta. En la imagen, esta parte ya corrió al armarla, como «nobody».
    [[ -f /evidencia/salida.txt ]] || { echo 'Este usuario no tiene nombre: no puedo probar el verificador.' >&2; exit 1; }
    grep -a 'reglas buenas aceptadas' /evidencia/verificador.txt
    exit 0
fi
python3 -B - <<'PY'
import pathlib, shutil, subprocess, tempfile
from variantes import BUENAS, MALAS, MALAS_POR_OTROS, ROTAS

lab = pathlib.Path(tempfile.mkdtemp())
for nombre in ("check.sh", "revisar.py"):
    shutil.copy(nombre, lab)


def correr():
    p = subprocess.run(["bash", "check.sh"], cwd=lab, text=True, capture_output=True)
    return p.returncode, p.stdout + p.stderr


assert correr()[0] == 2, "sin archivo"
(lab / "trabajo").mkdir()


def exigir(nombre, texto, codigo, dice):
    (lab / "trabajo/turnos-teo").write_text(texto, encoding="utf-8")
    salio, dijo = correr()
    assert salio == codigo and dice in dijo, f"{nombre}: salió {salio}\n{dijo}"


for nombre, texto in BUENAS.items():
    exigir(nombre, texto, 0, "BIEN")
for nombre, texto in {**MALAS, **MALAS_POR_OTROS}.items():
    exigir(nombre, texto, 1, "REVISAR")
for nombre, texto in ROTAS.items():
    exigir(nombre, texto, 1, "visudo no la acepta")
exigir("vacía", "# nada\n", 1, "ninguna regla")
exigir("con vencimiento", "teo ALL=(root) NOTAFTER=20300101000000Z /usr/bin/systemctl restart turnos.service\n", 3, "NO SÉ")
exigir("comodín al final", MALAS["comodín al final"], 1, "restart turnos.service ssh.service")
shutil.rmtree(lab)
print(f"{len(BUENAS)} reglas buenas aceptadas, {len(MALAS) + len(MALAS_POR_OTROS)} que dejan de más o de menos "
      f"rechazadas y {len(ROTAS)} mal escritas detectadas: bien.")
PY
