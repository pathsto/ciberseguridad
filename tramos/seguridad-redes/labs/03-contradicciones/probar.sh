#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh ./*.txt capturas plantillas "$tmp"
cd "$tmp"
export PYTHONIOENCODING=utf-8
python=${PYTHON:-python3}
falla() { echo "FALLA: $*" >&2; exit 1; }
# corre CÓDIGO COMANDO...: guarda la salida en salida.txt y exige ese código.
corre() {
    local esperado=$1 dio=0
    shift
    "$@" > salida.txt 2>&1 || dio=$?
    [[ $dio == "$esperado" ]] || { cat salida.txt; falla "$* salió con $dio y se esperaba $esperado"; }
}
dice() { grep -qF -- "$1" salida.txt || { cat salida.txt; falla "falta: $1"; }; }
calla() { if grep -qF -- "$1" salida.txt; then cat salida.txt; falla "no tenía que decir: $1"; fi; }
programa() { "$python" -B capturas.py "$@"; }

echo '== las capturas guardadas'
if grep -nE '^ *(import|from) +(socket|subprocess|ssl|http|urllib|scapy)' ./*.py; then falla 'el laboratorio no usa la red'; fi
mkdir otra
"$python" -B armar.py otra
for t in arp dhcp anuncios; do
    cmp "capturas/$t.pcap" "otra/$t.pcap" || falla "capturas/$t.pcap no es la que arma armar.py"
    corre 0 programa ver "capturas/$t.pcap"
    cp salida.txt "$t.txt"
    echo "-- $t"
    cat salida.txt
done
grep -qF '192.168.70.10 está en 00:00:5e:00:53:77' arp.txt || falla 'arp'
[[ $(grep -c 'DHCP OFFER' dhcp.txt) == 4 ]] || falla 'dhcp: cuatro ofertas'
[[ $(grep -c 'anuncio de router' anuncios.txt) == 4 ]] || falla 'anuncios: cuatro'
corre 2 programa ver no-existe.pcap
corre 2 programa ver equipos.txt
if command -v tcpdump > /dev/null; then
    for t in arp dhcp anuncios; do
        if ! tcpdump -envvr "capturas/$t.pcap" > "$t.tcpdump" 2> error.txt; then
            cat error.txt; echo "tcpdump no pudo leer $t: sigo sin él"; continue
        fi
        if grep -qiE 'bad|wrong|incorrect|truncated' "$t.tcpdump"; then cat "$t.tcpdump"; falla "tcpdump ve algo mal en $t"; fi
    done
    echo 'tcpdump lee las tres y no marca errores'
else
    echo 'sin tcpdump: esa parte no se probó acá'
fi

echo '== casos: respuestas que valen y que no'
corre 2 bash check.sh
dice 'Falta la carpeta trabajo/'
corre 0 bash preparar.sh
corre 2 bash preparar.sh
corre 1 bash check.sh casos
dice 'Capturas: 0 de 3'
# casos CÓDIGO ARP MAC DHCP MAC ANUNCIOS MAC
casos() {
    printf 'arp paquetes: %s\narp mac: %s\ndhcp paquetes: %s\ndhcp mac: %s\nanuncios paquetes: %s\nanuncios mac: %s\n' \
        "${@:2}" > trabajo/casos.txt
    corre "$1" bash check.sh casos
}
x=00:00:5e:00:53
casos 0 '8, 13' $x:77 '3, 8' $x:88 5 $x:88
cat salida.txt
casos 0 8 77 3 88 5 88
casos 0 13 00-00-5E-00-53-77 '8 y 3' 88 5 88
casos 0 '8, 9, 13, 14' 77 '3, 8, 12' 88 '5, 6, 7' 88
dice 'el 9 muestra una consecuencia'
casos 1 '7, 8' 77 3 88 5 88              # el cambio de placa estaba previsto
dice 'el 7 no contradice la lista'
casos 1 6 31 3 88 5 88                   # una pregunta de quien todavía no tiene dirección
casos 1 10 10 3 88 5 88                  # el aviso del planos verdadero
casos 1 9 77 3 88 5 88                   # solo la consecuencia
dice 'falta el paquete'
casos 1 8 10 3 88 5 88                   # la MAC de la lista, no la del paquete
casos 1 8 77 7 02 5 88                   # la segunda OFFER, del servidor de la lista
casos 1 8 77 12 88 5 88
casos 1 8 77 3 88 3 03                   # el router de respaldo está en la lista
casos 1 8 77 3 88 ninguna ninguna
casos 1 8 77 3 88 5 ''
casos 1 8 77 3 88 99 88
dice 'no hay un paquete 99'
casos 2 ocho 77 3 88 5 88
printf 'arp paquetes: 8\n' > trabajo/casos.txt
corre 2 bash check.sh casos
dice 'falta el renglón'

echo '== ronda: seiscientas redes al azar'
"$python" -B - <<'PY'
# La trama que no corresponde la dice quien armó la ronda; el verificador la busca comparando con la lista.
import contextlib, io, random, shutil
from pathlib import Path
import armar, capturas

carpeta = capturas.TRABAJO / "ronda"
vistas = set()
for semilla in range(600):
    shutil.rmtree(carpeta)
    armar.ronda(carpeta, semilla)
    _, malas, tramas = armar.armar_ronda(random.Random(semilla))
    lista = capturas.Lista(carpeta / "equipos.txt")
    buenas = []
    for tipo in capturas.TIPOS:
        paquetes = capturas.abrir(carpeta / f"{tipo}.pcap")
        esperada = {}
        if tipo in malas:
            n = [t for _, t in tramas[tipo]].index(malas[tipo]) + 1
            esperada = {n: capturas.mac(malas[tipo][6:12])}
            vistas.add((tipo, esperada[n] in lista.nombre))
        assert capturas.contradicciones(paquetes, tipo, lista)[0] == esperada, (semilla, tipo)
        n, mac = next(iter(esperada.items()), ("ninguna", "ninguna"))
        buenas += [f"{tipo} paquetes: {n}", f"{tipo} mac: {mac}"]
    def revisa(renglones):
        (capturas.TRABAJO / "ronda.txt").write_text("\n".join(renglones), encoding="utf-8")
        with contextlib.redirect_stdout(io.StringIO()):
            return capturas.comprobar("ronda")
    assert revisa(buenas), semilla
    for i in (0, 2, 4):  # cambiar una sola respuesta tiene que alcanzar para que no pase
        otra = list(buenas)
        cambio = ("1", "00:00:5e:00:53:01") if "ninguna" in otra[i] else ("ninguna", "ninguna")
        otra[i], otra[i + 1] = (otra[j].split(":")[0] + ": " + c for j, c in ((i, cambio[0]), (i + 1, cambio[1])))
        assert not revisa(otra), (semilla, i)
assert vistas == {("arp", False), ("dhcp", False), ("anuncios", False), ("anuncios", True)}, vistas
print("600 rondas: el verificador encuentra la trama que no corresponde y rechaza el cambio de una respuesta")
PY

echo '== medida: las que cubren y las que no'
corre 1 bash check.sh medida
dice 'Todavía no elegiste ninguna medida.'
# medida CÓDIGO AISLAR DHCP ANUNCIOS VIGILAR
medida() {
    printf 'aislar: %s\ndhcp solo desde: %s\nanuncios solo desde: %s\nvigilar: %s\n' "${@:2}" > trabajo/medida.txt
    corre "$1" bash check.sh medida
}
medida 0 '' 2 '1, 9' si
cat salida.txt
medida 0 '4, 5, 7, 8, 10' '' '' no
cat salida.txt
medida 0 '4, 5, 7, 8, 10' 2 '1, 9' sí
calla vigilada
medida 0 '' '' '' si                     # vigilar no frena nada, y eso se dice
[[ $(grep -c 'vigilada' salida.txt) == 3 ]] || falla 'vigilar solo'
medida 1 '' 2 '1, 9' no                  # ARP sigue llegando sin que nadie lo sepa
[[ $(grep -c REVISAR salida.txt) == 1 ]] || falla 'solo falta ARP'
medida 1 '' 2 1 si                       # se olvida del router de reserva
cat salida.txt
dice 'no recibe el anuncio de respaldo'
medida 1 '' '2, 8' '1, 9' no
medida 1 '4, 5, 6, 7, 8, 10' '' '' si    # aísla el plotter de quienes lo usan
dice 'se cortó: mesa con plotter'
medida 1 '1, 2, 3, 4, 5, 6, 7, 8, 9, 10' '' '' no
medida 1 '7, 8' '' '' no                 # aísla solo a los dos que sobran
medida 2 11 '' '' no
medida 2 '' '' '' quizás

echo '== todo junto'
casos 0 8 77 3 88 5 88
medida 0 '' 2 '1, 9' si
corre 1 bash check.sh  # la ronda quedó con respuestas cambiadas
echo 'Laboratorio: bien'
