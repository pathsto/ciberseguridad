#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica como root en un Debian 13 descartable
# (lo corre el Dockerfile) y falla si algo no da lo que dice la clase. No lo corras en tu máquina.
set -euo pipefail
cd "$(dirname "$0")"
[[ -d /evidencia && $(id -u) == 0 ]] || { echo 'Solo dentro de la imagen de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8
. /etc/os-release
echo "== $PRETTY_NAME, $(dpkg-query -W -f '${Package} ${Version}; ' sudo systemd python3 passwd)"

exigir() { [[ $2 == "$3" ]] || { echo "FALLA $1: esperaba «$2» y dio «$3»" >&2; exit 1; }; }
mostrar() { local r=0; echo "\$ $*"; "$@" 2>&1 || r=$?; if [[ $r != 0 ]]; then echo "(salida: $r)"; fi; }
instalar() { install -o root -g root -m 0440 "$1" /etc/sudoers.d/turnos-teo; }
pagina() { python3 -c 'import urllib.request as u; print(u.urlopen("http://127.0.0.1:8044/").read().decode(), end="")'; }
encender() {
    runuser -u turnos -- /usr/bin/python3 -I -B /usr/local/lib/turnos/turnos.py 2> /dev/null & servicio=$!
    local i; for i in 1 2 3 4 5 6 7 8 9 10; do if pagina > /dev/null 2>&1; then return; fi; sleep 0.5; done
    echo 'FALLA: el servicio no contesta' >&2; exit 1
}
apagar() { pkill -u turnos python3; wait "$servicio" || true; }

echo '== el sudoers que trae Debian'
grep -Ev '^(#|$)' /etc/sudoers; ls -la /etc/sudoers.d

find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n' | sort -k3 > /tmp/antes.txt
bash vivero.sh crear
ls -la /srv/turnos /usr/local/lib/turnos /usr/local/bin/turnos-ayuda
mostrar ls -l /srv/turnos /usr/local/lib/turnos
mostrar ls -ld /srv/turnos
mostrar systemd-analyze verify /etc/systemd/system/turnos.service

echo '== parte 2: la regla'
mkdir -p trabajo
cat > trabajo/turnos-teo <<'R'
teo ALL=(root) /usr/bin/systemctl restart turnos.service
teo ALL=(turnos) sudoedit /srv/turnos/avisos.txt
R
mostrar visudo -cf trabajo/turnos-teo
sed 's|/usr/bin/systemctl|systemctl|' trabajo/turnos-teo > /tmp/rota
mostrar visudo -cf /tmp/rota
echo 'teo ALL=(ALL:ALL) ALL' > /tmp/todo
mostrar visudo -cf /tmp/todo
mostrar bash check.sh
exigir 'regla de referencia' 0 "$(bash check.sh > /dev/null; echo $?)"
mostrar cvtsudoers -e -f json trabajo/turnos-teo

echo '== un nombre con punto se saltea'
install -m 0440 trabajo/turnos-teo /etc/sudoers.d/turnos.teo
mostrar sudo -l -U teo
rm /etc/sudoers.d/turnos.teo

echo '== parte 3: instalar y probar'
instalar trabajo/turnos-teo
mostrar visudo -c
mostrar sudo -l -U teo
mostrar bash check.sh instalada
echo '-- sudo -l no sabe contestar por sudoedit, aunque la regla lo permita'
mostrar sudo -l -U teo -u turnos sudoedit /srv/turnos/avisos.txt
exigir 'instalada' 0 "$(bash check.sh instalada > /dev/null; echo $?)"

echo 'teo:tres-regaderas' | chpasswd
cat > /usr/local/bin/editor-de-prueba <<'R'
#!/bin/sh
echo "el editor corre como $(id -un) y abre $1" >&2
ls -l "$1" >&2
echo 'El jueves no se riega el vivero sur: hay poda.' > "$1"
R
chmod 755 /usr/local/bin/editor-de-prueba
como_teo() {
    local r=0; echo "teo\$ $*"
    (cd /home/teo && echo tres-regaderas | runuser -u teo -- env HOME=/home/teo SUDO_EDITOR=/usr/local/bin/editor-de-prueba "$@") 2>&1 || r=$?
    echo "(salida: $r)"
}
encender; echo '-- la página al empezar'; pagina
como_teo sudo -S -k -l
como_teo sudoedit -S -k -u turnos /srv/turnos/avisos.txt
cat /srv/turnos/avisos.txt; ls -l /srv/turnos/avisos.txt
echo '-- la página sin reiniciar'; pagina | tail -n1
exigir 'sin reiniciar sigue el aviso viejo' 1 "$(pagina | grep -c martes)"
apagar; encender; echo '-- la página con el programa vuelto a arrancar (a mano: acá no hay systemd)'; pagina | tail -n1
exigir 'al reiniciar, el nuevo' 1 "$(pagina | grep -c jueves)"
apagar
echo '-- permitido por sudo; systemctl falla después porque en el contenedor no corre systemd'
como_teo sudo -S -k systemctl restart turnos.service
echo '-- no permitidos'
no=0
negado() { local s; s=$(como_teo "$@"); echo "$s"; grep -q 'not allowed to execute' <<< "$s" || { echo "FALLA: se esperaba un no" >&2; exit 1; }; no=$((no + 1)); }
negado sudo -S -k systemctl stop turnos.service
negado sudo -S -k systemctl restart ssh.service
negado sudo -S -k systemctl restart turnos.service ssh.service
negado sudo -S -k systemctl restart turnos
negado sudoedit -S -k -u turnos /srv/turnos/plantilla.txt
negado sudoedit -S -k /srv/turnos/avisos.txt
negado sudo -S -k -u turnos cat /srv/turnos/avisos.txt
negado sudo -S -k bash
exigir 'plantilla intacta' 1 "$(grep -c DIA /srv/turnos/plantilla.txt)"
echo '-- sin sudo'
como_teo sh -c 'echo x >> /srv/turnos/avisos.txt'
echo '-- con una contraseña equivocada'
(cd / && echo otra | runuser -u teo -- sudo -S -k systemctl restart turnos.service) 2>&1 || echo "(salida: $?)"

echo '== la misma regla, con teo en el grupo sudo'
usermod -aG sudo teo
mostrar sudo -l -U teo
mostrar bash check.sh instalada
exigir 'en el grupo sudo' 1 "$(bash check.sh instalada > /dev/null; echo $?)"
gpasswd -d teo sudo

echo '== cada variante: lo que dice check.sh antes de instalar contra lo que contesta sudo'
python3 -B - <<'PY'
import contextlib, io, os, subprocess, pathlib
import revisar
from variantes import BUENAS, MALAS
regla = pathlib.Path("/etc/sudoers.d/turnos-teo")


def abre(cuenta, archivo):
    """sudoedit de verdad, como teo, con un editor que no cambia nada."""
    p = subprocess.run(["runuser", "-u", "teo", "--", "env", "HOME=/home/teo", "SUDO_EDITOR=/usr/bin/true",
                        "sudoedit", "-S", "-k", "-u", cuenta, archivo],
                       input="tres-regaderas\n", text=True, capture_output=True, cwd="/home/teo")
    assert (p.returncode == 0) != ("not allowed" in p.stderr), p.stderr
    return p.returncode == 0


for buenas, grupo in ((True, BUENAS), (False, MALAS)):
    for nombre, texto in grupo.items():
        pathlib.Path("/tmp/regla").write_text(texto)
        subprocess.run(["install", "-m", "0440", "/tmp/regla", regla], check=True)
        antes, p1, _ = revisar.desde_archivo("/tmp/regla")
        with contextlib.redirect_stdout(io.StringIO()):
            despues, p2, _ = revisar.desde_sudo()
        for (cuenta, programa, archivo, _), dijo in zip(revisar.PEDIDOS, antes):
            if programa == "sudoedit":
                assert abre(cuenta, archivo) == dijo, (nombre, cuenta, archivo, dijo)
        assert antes == despues, (nombre, antes, despues)
        con = lambda r, p: bool(p) or any((s == revisar.SI) != x for x, (*_, s) in zip(r, revisar.PEDIDOS) if s != revisar.IGUAL)
        assert con(antes, p1) == con(despues, p2) == (not buenas), (nombre, p1, p2)
        print("coinciden:", nombre)
PY
instalar trabajo/turnos-teo

echo '== parte 5: setuid'
buscar() { find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n' | sort -k3; }
buscar
exigir 'lo que agregó el laboratorio' '-rwsr-xr-x root:root /usr/local/bin/turnos-ayuda' "$(buscar | comm -13 <(sort /tmp/antes.txt) <(buscar | sort))"
buscar | awk '{print $3}' | while read -r archivo; do dpkg -S "$archivo" 2>&1 || true; done
mostrar dpkg -V sudo
mostrar dpkg -V passwd
mostrar ls -l /usr/bin/passwd
echo '-- passwd, por dentro: quién lo corre y con qué permisos'
(sleep 3 | runuser -u teo -- passwd > /dev/null 2>&1 || true) &
sleep 1; quien=$(ps -o ruser,euser,args -C passwd); echo "$quien"; wait $!
[[ $quien =~ teo\ +root\ +passwd ]] || { echo 'FALLA: passwd no corrió como root para teo' >&2; exit 1; }
mostrar chmod u-s /usr/local/bin/turnos-ayuda
ls -l /usr/local/bin/turnos-ayuda

echo '== limpieza'
bash vivero.sh borrar
exigir 'restos' '' "$(ls -d /srv/turnos /usr/local/lib/turnos /usr/local/bin/turnos-ayuda /etc/sudoers.d/turnos-teo /var/lib/vivero-permisos /home/teo 2> /dev/null || true)"
! getent passwd teo turnos
visudo -c
rm -rf trabajo
