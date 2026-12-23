#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica entera como root, en un contenedor descartable de Debian 13 con systemd
# (lo arranca probar.sh en el CI), y falla si algo no da lo que dice la clase. No lo corras en tu máquina.
set -uo pipefail
cd "$(dirname "$0")"
[[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo dentro del contenedor de prueba.' >&2; exit 1; }
export LC_ALL=C.UTF-8 SYSTEMD_PAGER='' SYSTEMD_COLORS=0
: > /tmp/fallas
titulo() { printf '\n=== %s\n' "$*"; }
falla() { echo "FALLA: $*" | tee -a /tmp/fallas; }
exigir() { [[ $2 == "$3" ]] || falla "$1: esperaba «$2» y dio «$3»"; }
mostrar() { echo "\$ $*"; "$@" 2>&1; echo "(salida: $?)"; }
distintas() { grep -c '^  DISTINTO' "$1"; }
restos() { find /etc /opt /srv /home /var/lib/tornavira-15 /var/lib/copias-agenda /var/spool/cron /usr/local ! -path '/etc/apt/*' -printf '%p %m %u\n' 2> /dev/null | grep -vE '^/etc/(passwd|shadow|group|gshadow|subuid|subgid)?-? ' | sort; }

titulo 'El equipo'
grep PRETTY_NAME /etc/os-release; dpkg-query -W -f '${Package} ${Version}\n' systemd sudo cron python3 openssh-server
echo "sshd lee: $(/usr/sbin/sshd -T 2> /dev/null | grep -i authorizedkeysfile)"
exigir 'sshd lee dos archivos' 'authorizedkeysfile .ssh/authorized_keys .ssh/authorized_keys2' "$(/usr/sbin/sshd -T 2> /dev/null | grep -i authorizedkeysfile)"
restos > /tmp/restos-antes

titulo '1. Armar'
for ajeno in /etc/cron.daily/limpieza /etc/sudoers.d/tornavira-dardo; do
    touch "$ajeno"
    if bash taller.sh crear 2> /tmp/ajeno.txt || ! grep -q "ya existe $ajeno" /tmp/ajeno.txt; then falla "crear no vio $ajeno"; fi
    [[ ! -e /var/lib/tornavira-15 && -e $ajeno ]] || falla "crear tocó algo con $ajeno puesto"
    rm "$ajeno"
done
mostrar bash taller.sh crear
if bash taller.sh crear 2> /dev/null; then falla 'crear corrió dos veces'; fi
mostrar curl -sS --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1:8045/
mostrar sudo -l -U dardo
mostrar runuser -u selva -- /usr/local/bin/ver-agenda
ls -l /var/lib/copias-agenda

titulo '2. El script como se entrega'
python3 mirar.py > /tmp/entrega.txt; exigir 'salida del script sin terminar' 2 $?
cat /tmp/entrega.txt

titulo '3. El script resuelto: primera corrida'
cp resuelto/mirar.py mirar.py; cp resuelto/decidido.json decidido.json
python3 mirar.py > /tmp/primera.txt; exigir 'primera corrida' 1 $?
cat /tmp/primera.txt
exigir 'una diferencia de antes' 1 "$(distintas /tmp/primera.txt)"
titulo 'Lo mismo, sin sudo'
# Con un mensaje propio en el journal, como en una cuenta que ya se usó.
runuser -u estudiante -- logger 'mensaje de prueba'; sleep 1; journalctl --flush; ls /var/log/journal/*
runuser -u estudiante -- python3 -B mirar.py > /tmp/comun.txt; exigir 'sin sudo' 2 $?
cat /tmp/comun.txt
titulo 'Con journalctl -q, sin sudo'
runuser -u estudiante -- journalctl -q -u agenda.service -n 1 -o cat; echo "(salida: $?)"
runuser -u estudiante -- journalctl -u agenda.service -n 1 -o cat; echo "(salida: $?)"
echo '-- por qué'; runuser -u estudiante -- id; ls -ld /var/log/journal /var/log/journal/* /var/log/journal/*/* /run/log/journal 2>&1
runuser -u estudiante -- journalctl -n 2 --no-pager; runuser -u estudiante -- env SYSTEMD_LOG_LEVEL=debug journalctl -u agenda.service -n 1 2>&1 | head -40
echo '-- y si se pregunta si existe el archivo de otra cuenta'
runuser -u estudiante -- python3 -c 'import os; print("python:", os.path.exists("/home/dardo/.ssh/authorized_keys"))'
runuser -u estudiante -- bash -c '[[ -f /home/dardo/.ssh/authorized_keys ]] && echo "bash: existe" || echo "bash: no existe"'

titulo '4. La foto'
python3 grabar.py base /tmp/base.json
chmod 666 /tmp/base.json
runuser -u estudiante -- python3 grabar.py sin-sudo /tmp/base.json
echo "FOTO-BASE $(python3 -c 'import json; print(json.dumps(json.load(open("/tmp/base.json")), ensure_ascii=False))')"

titulo '5. La clave de antes'
bash check.sh equipo; exigir 'check antes de reparar' 1 $?
sed -i "\|$(cut -d' ' -f2 claves/dardo-vieja.pub)|d" /home/dardo/.ssh/authorized_keys
python3 grabar.py parche /tmp/base.json /tmp/parche-clave-vieja.json
python3 mirar.py > /tmp/limpia.txt; exigir 'línea de base limpia' 0 $?
tail -n 2 /tmp/limpia.txt
mostrar bash check.sh equipo
python3 grabar.py base /tmp/limpio.json

titulo '6. Cada cambio, solo'
for id in $(python3 -Bc 'from cambios import CAMBIOS; print(*CAMBIOS)'); do
    dato() { python3 -Bc 'import sys; from cambios import CAMBIOS; print(CAMBIOS[sys.argv[1]][sys.argv[2]])' "$id" "$1"; }
    echo "-- $id"
    bash -euo pipefail -c "$(dato hacer)" > /tmp/hacer.txt 2>&1 || { falla "$id no se pudo hacer"; cat /tmp/hacer.txt; }
    python3 mirar.py > /tmp/cambio.txt; codigo=$?
    if [[ $(dato se_ve) == True ]]; then
        exigir "$id se ve" 1 $codigo
        awk '/^==/ {a = $2} /^  (DISTINTO|NO PUDE)|esperado:|observado:/ {print a ": " $0}' /tmp/cambio.txt
        exigir "$id, área" "$(dato area)" "$(awk '/^==/ {a = $2} /^  (DISTINTO|NO PUDE)/ {print a}' /tmp/cambio.txt | sort -u | paste -sd' ')"
    else
        exigir "$id no se ve" 0 $codigo
    fi
    esperado=''; [[ $(dato rompe) == False ]] || esperado=$(dato decision)
    exigir "$id, decisión" "$esperado" "$(python3 -B revisar.py decisiones | sed -n 's/^REVISAR  la decisión \([0-9]*\) .*/\1/p' | paste -sd' ')"
    python3 grabar.py parche /tmp/limpio.json "/tmp/parche-$id.json"
    if [[ $(dato rompe) == False ]]; then
        if python3 cambiar.py --semilla 1 > /tmp/otra.txt 2>&1 || ! grep -q 'volvelo atrás' /tmp/otra.txt; then falla "$id puesto, y empezó otra ronda"; fi
    fi
    bash -euo pipefail -c "$(dato reparar)" > /tmp/reparar.txt 2>&1 || { falla "$id no se pudo reparar"; cat /tmp/reparar.txt; }
    python3 mirar.py > /tmp/cambio.txt || { falla "$id: quedó distinto después de reparar"; cat /tmp/cambio.txt; }
    bash check.sh equipo > /tmp/check.txt || { falla "$id: check después de reparar"; cat /tmp/check.txt; }
done
echo "FOTO-CAMBIOS $(python3 -c 'import json, glob; print(json.dumps({f[12:-5]: json.load(open(f)) for f in sorted(glob.glob("/tmp/parche-*.json"))}, ensure_ascii=False))')"
if [[ -f foto/cambios.json ]]; then
    python3 - <<'PY' || falla 'las diferencias grabadas en foto/cambios.json no son las de esta máquina'
import glob, json, sys
guardado = json.load(open("foto/cambios.json"))
ahora = {f[12:-5]: json.load(open(f)) for f in glob.glob("/tmp/parche-*.json")}
# Los días de la última modificación en /etc/shadow cambian con la fecha.
import re
def parejo(x):
    return re.sub(r":(2\d{4}):0:99999", ":DIA:0:99999", json.dumps(x, sort_keys=True))
mal = [n for n in sorted(set(guardado) | set(ahora)) if parejo(guardado.get(n)) != parejo(ahora.get(n))]
for n in mal: print(n, "\n  guardado:", guardado.get(n), "\n  ahora:   ", ahora.get(n))
sys.exit(bool(mal))
PY
fi

titulo '7. Reiniciar o no: lo que dice la unidad y lo que corre'
mkdir -p /etc/systemd/system/agenda.service.d
printf '[Service]\nUser=root\n' > /etc/systemd/system/agenda.service.d/prueba.conf
systemctl daemon-reload; systemctl restart agenda.service; sleep 1
rm -r /etc/systemd/system/agenda.service.d; systemctl daemon-reload
echo "la unidad: $(systemctl show agenda.service -p User)"; echo "el proceso: $(ps -o user= -p "$(systemctl show agenda.service -p MainPID --value)")"
python3 mirar.py > /tmp/engaño.txt; exigir 'el script no ve el proceso viejo' 0 $?
bash check.sh equipo && falla 'check no vio que el proceso sigue como root'
systemctl restart agenda.service; sleep 1
echo "el proceso, después de restart: $(ps -o user= -p "$(systemctl show agenda.service -p MainPID --value)")"
bash check.sh equipo || falla 'check después de reiniciar'

titulo '8. Una ronda al azar'
if echo no | python3 cambiar.py > /dev/null 2>&1; then falla 'cambió sin confirmar'; fi
mostrar python3 cambiar.py --semilla 15
if python3 cambiar.py respuesta > /dev/null 2>&1; then falla 'mostró la respuesta sin hallazgos'; fi
if python3 cambiar.py --semilla 1 > /dev/null 2>&1; then falla 'cambió dos veces'; fi
cat /var/lib/tornavira-15/respuesta; stat -c '%a %U' /var/lib/tornavira-15/respuesta
mostrar python3 mirar.py
mkdir -p trabajo; echo 'prueba' > trabajo/hallazgos.txt
mostrar python3 cambiar.py respuesta
mostrar bash check.sh equipo
if python3 cambiar.py --semilla 2 > /tmp/otra.txt 2>&1 || ! grep -q 'todavía hay una decisión' /tmp/otra.txt; then falla 'empezó otra ronda sin reparar'; fi
python3 cambiar.py respuesta | sed -n 's/^   Una forma de repararlo: //p' | while IFS= read -r arreglo; do bash -c "$arreglo" > /dev/null 2>&1; done
sleep 1; python3 mirar.py > /tmp/final.txt; exigir 'después de reparar la ronda' 0 $?
mostrar bash check.sh equipo
mostrar curl -sS --retry 5 --retry-delay 1 --retry-connrefused http://127.0.0.1:8045/

titulo '9. Un índice vencido'
sed -i 's/^Valid-Until:.*/Valid-Until: Tue, 01 Dec 2026 00:00:00 UTC/' /var/lib/apt/lists/*-security_InRelease
python3 mirar.py > /tmp/vencido.txt; exigir 'índice vencido' 2 $?
sed -n '/== versiones/,/== registros/p' /tmp/vencido.txt

titulo '10. Borrar, con cambios sin reparar'
python3 cambiar.py --semilla 3 <<< 'es una copia'
mostrar bash taller.sh borrar
restos > /tmp/restos-despues
diff /tmp/restos-antes /tmp/restos-despues && echo 'No quedó nada.' || falla 'quedaron restos'
getent passwd | tail -n 3

titulo 'Fallas'
if [[ -s /tmp/fallas ]]; then cat /tmp/fallas; exit 1; fi
echo ninguna
