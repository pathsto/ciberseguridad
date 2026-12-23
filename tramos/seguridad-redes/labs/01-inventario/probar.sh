#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica en una carpeta temporal. No lo abras antes de terminarla.
set -euo pipefail
CDPATH='' cd -- "$(dirname -- "$0")"
tmp=$(mktemp -d "${TMPDIR:-/tmp}/inventario.XXXXXXXX")
escucha=''
trap '[[ -z $escucha ]] || kill "$escucha" 2> /dev/null || true; rm -rf "$tmp"' EXIT
cp -R red red.py preparar.sh check.sh "$tmp/"
cd "$tmp"
fallar() { echo "FALLÓ: $*" >&2; exit 1; }

# da <código> <texto esperado> [ronda]: lo que tiene que contestar check.sh.
da() {
    local codigo=$1 texto=$2 estado=0
    shift 2
    bash check.sh "$@" > salida.txt 2>&1 || estado=$?
    [[ $estado == "$codigo" ]] || { cat salida.txt; fallar "salió con $estado y no con $codigo ($texto)"; }
    grep -Fq -- "$texto" salida.txt || { cat salida.txt; fallar "no dijo «$texto»"; }
}

echo '== la red de la clase'
da 2 'Corré primero: bash preparar.sh'
bash preparar.sh 1
da 1 'router: servicios de ss/router.txt sin anotar: 3'
cat > inventario-bien.txt <<'TXT'
router | udp/53 | red | T7 | Irma
router | tcp/53 | red | T7 | Irma
router | udp/67 | red | T7 | Irma
router | tcp/22 | red | T6 | Irma
sondas | tcp/22 | red | T6 | Hugo
sondas | tcp/1883 | red | T2 | Hugo
sondas | tcp/8080 | red | T3 | Hugo
sondas | tcp/5432 | local | T4 | Hugo
archivos | tcp/22 | red | T6 | Irma
archivos | tcp/445 | red | T1 | Irma
archivos | tcp/21 | red | nadie | Irma
archivos | tcp/631 | local | nadie | Irma
balanza | tcp/22 | red | T6 | Celia
balanza | tcp/5000 | red | T5 | Celia
TXT
cat > hallazgos-bien.txt <<'TXT'
equipo sin plano | 192.168.60.57 | dhcp.leases | vecinos.txt
servicio sin uso | archivos | tcp/21 | ss/archivos.txt | intentos.txt
cambió de dirección | sensor-2 | 192.168.60.46
TXT
poner() { cp inventario-bien.txt trabajo/inventario.txt; cp hallazgos-bien.txt trabajo/hallazgos.txt; }
poner
da 0 'Todo coincide'

echo '== otras formas válidas de escribir lo mismo'
sed 's/tcp\/\([0-9]*\)/\1\/TCP/; s/Hugo/ hugo /; s/| red |/| Red |/; s/nadie/Ninguna/; s/^router/Router/' inventario-bien.txt | sort -r > trabajo/inventario.txt
printf '%s\n' 'servicio sin uso | Archivos | 21/tcp | intentos | archivos.txt' 'cambio de direccion | sensor-2 | 192.168.60.46' \
    'equipo sin plano | 192.168.60.57 | vecinos | dhcp' > trabajo/hallazgos.txt
da 0 'Todo coincide'
sed 's/| red |/| network |/; s/nadie/nobody/' inventario-bien.txt > trabajo/inventario.txt
da 0 'Todo coincide'

echo '== cada error tiene su aviso'
# mal <código> <aviso> <archivo> <sed>
mal() {
    poner
    sed "$4" "$3-bien.txt" > "trabajo/$3.txt"
    ! cmp -s "$3-bien.txt" "trabajo/$3.txt" || fallar "la prueba no cambió nada: $4"
    da "$1" "$2"
}
mal 1 'sondas tcp/5432: el alcance no coincide' inventario '/5432/s/local/red/'
mal 1 'sondas tcp/1883: el alcance no coincide' inventario '/1883/s/red/local/'
mal 1 'archivos tcp/21: el alcance no coincide' inventario '/tcp\/21 /s/red/local/'
mal 1 'balanza tcp/5000: las tareas no coinciden' inventario '/5000/s/T5/nadie/'
mal 1 'archivos tcp/21: las tareas no coinciden' inventario '/tcp\/21 /s/nadie/T1/'
mal 1 'sondas tcp/8080: el dueño no es' inventario '/8080/s/Hugo/Celia/'
mal 1 'archivos: servicios de ss/archivos.txt sin anotar: 1' inventario '/631/d'
mal 1 'archivos tcp/23: no está en los archivos de ss/' inventario 's/tcp\/21 /tcp\/23 /'
mal 1 'router tcp/53: está dos veces' inventario 's/udp\/53/tcp\/53/'
mal 2 'se esperan cinco campos' inventario '3s/ | Irma//'
mal 2 'el puerto se escribe como' inventario '3s/udp\/67/dhcp/'
mal 2 'el alcance es' inventario '3s/red/afuera/'
mal 2 'las tareas se escriben como' inventario '3s/T7/todos/'
mal 1 'no es la de un equipo que falte en el plano' hallazgos 's/60.57/60.46/'
mal 1 'revisá en qué dos archivos aparece' hallazgos 's/vecinos.txt/intentos.txt/'
mal 1 'revisá en qué dos archivos aparece' hallazgos 's/vecinos.txt/dhcp.leases/'
mal 1 'no es un servicio expuesto que ninguna tarea use' hallazgos 's/tcp\/21/tcp\/631/'
mal 1 'no es un servicio expuesto que ninguna tarea use' hallazgos 's/archivos | tcp\/21/balanza | tcp\/5000/'
mal 1 'se lo ve funcionando' hallazgos 's/intentos.txt/tareas.txt/'
mal 1 'cambió de dirección: no coincide' hallazgos 's/60.46/60.42/'
mal 1 'falta completarlo' hallazgos 's/ | 192.168.60.46/ | ?/'
mal 2 'falta el renglón «servicio sin uso»' hallazgos '/^servicio/d'
poner
if bash preparar.sh > /dev/null 2>&1; then fallar 'pisó una carpeta con trabajo'; fi

echo '== redes nuevas, resueltas por otro camino'
# Este programa no usa red.py: saca el alcance de los intentos, y no de las direcciones de ss.
cat > resolver.py <<'PY'
import re
from pathlib import Path

r = Path("trabajo/ronda")
leer = lambda n: [x for x in (r / n).read_text(encoding="utf-8").splitlines() if x and x[0] != "#"]
plano = [re.split(r"\s*\|\s*", x) for x in leer("plano.txt")]
tareas = [re.split(r"\s*\|\s*", x) for x in leer("tareas.txt")]
de = {ip: (nombre, duenio) for nombre, ip, _, duenio, _ in plano}
inventario, sobra = [], None
for x in leer("intentos.txt"):
    ip, puerto = re.search(r"to (\S+) (?:port )?(\d+)", x).groups()
    nombre, duenio = de[ip]
    programa = re.search(rf':{puerto} .*"([a-z]+)"', (r / f"ss/{nombre}.txt").read_text(encoding="utf-8"))[1]
    usan = " ".join(t[0] for t in tareas if nombre in t[3] and f"({programa})" in t[4])
    alcance = "local" if "refused" in x else "red"
    inventario.append(f"{nombre} | tcp/{puerto} | {alcance} | {usan or 'nadie'} | {duenio}")
    if alcance == "red" and not usan:
        assert sobra is None and "succeeded" in x, "tiene que sobrar uno solo, y contestar"
        sobra = f"{nombre} | tcp/{puerto} | ss/{nombre}.txt | intentos.txt"
macs = {mac: (nombre, ip) for nombre, ip, mac, _, _ in plano}
prestamos = [x.split()[1:3] for x in leer("dhcp.leases")]
ajenos = [ip for mac, ip in prestamos if mac not in macs]
mudados = [(macs[mac][0], ip) for mac, ip in prestamos if mac in macs and macs[mac][1] != ip]
assert len(ajenos) == len(mudados) == 1 and sobra
assert any(x.startswith(ajenos[0] + " lladdr") for x in leer("vecinos.txt"))
(r / "inventario.txt").write_text("\n".join(inventario) + "\n", encoding="utf-8")
(r / "hallazgos.txt").write_text(f"equipo sin plano | {ajenos[0]} | dhcp.leases | vecinos.txt\nservicio sin uso | {sobra}\n"
                                 f"cambió de dirección | {mudados[0][0]} | {mudados[0][1]}\n", encoding="utf-8")
PY
for numero in 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30; do
    rm -rf trabajo
    bash preparar.sh "$numero" > /dev/null
    da 1 'sin anotar' ronda
    python3 resolver.py || fallar "no pude resolver la red $numero"
    da 0 'Todo coincide' ronda
done
rm -rf trabajo
bash preparar.sh > /dev/null
python3 resolver.py
da 0 'Todo coincide' ronda

echo '== el formato de ss y de nc en este equipo'
if command -v ss > /dev/null && command -v nc > /dev/null; then
    ss -V
    python3 -c '
import socket, time
s = socket.create_server(("127.0.0.1", 0))
print(s.getsockname()[1], flush=True)
time.sleep(60)' > puerto.txt &
    escucha=$!
    for _ in 1 2 3 4 5 6 7 8 9 10; do [[ ! -s puerto.txt ]] || break; sleep 0.3; done
    puerto=$(cat puerto.txt)
    ss -ltunp | tee salida.txt
    # Lo mismo que lee red.py: el protocolo, la dirección con su puerto y, para un proceso propio, el programa.
    awk -v p="127.0.0.1:$puerto" '$1 == "tcp" && $5 == p && $7 ~ /"python3?[^"]*",pid=/ { bien = 1 } END { exit !bien }' salida.txt \
        || fallar 'ss no mostró el programa propio como se esperaba'
    nc -nvz -w 3 127.0.0.1 "$puerto" 2>&1 | tee salida.txt
    grep -q "^Connection to 127.0.0.1 $puerto port \[tcp/\*\] succeeded!" salida.txt || fallar 'nc no dijo succeeded'
    kill "$escucha"; wait "$escucha" 2> /dev/null || true; escucha=''
    { nc -nvz -w 3 127.0.0.1 "$puerto" 2>&1 || true; } | tee salida.txt
    grep -q "^nc: connect to 127.0.0.1 port $puerto (tcp) failed: Connection refused" salida.txt || fallar 'nc no dijo refused'
else
    echo 'Sin ss o sin nc: esta parte no se probó.'
fi
echo 'Pruebas completas.'
