#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
lab=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
# acepta|rechaza PARTE DESCRIPCIÓN [TEXTO]: corre check.sh y mira cómo sale.
acepta() { bash check.sh "$1" > caso 2>&1 || { cat caso; falla "no aceptó: $2"; }; aceptados=$((aceptados + 1)); }
rechaza() { if bash check.sh "$1" > caso 2>&1; then falla "aceptó: $2"; fi; tiene caso "$3"; rechazados=$((rechazados + 1)); }
aceptados=0 rechazados=0
export PYTHONDONTWRITEBYTECODE=1

uname -sm
python3 --version

echo '== las capturas salen de capturas.py'
python3 capturas.py "$tmp"
for archivo in capturas/* contadores/*; do cmp "$archivo" "$tmp/$archivo"; done
cp sensor.py capturas.py revisar.py preparar.sh check.sh "$tmp"
cd "$tmp"
for lugar in equipo antes despues tunel; do
    echo "-- $lugar"
    python3 sensor.py mostrar "capturas/$lugar.pcap"
    cat "contadores/$lugar.txt"
done
if command -v tcpdump > /dev/null; then
    echo '== tcpdump lee las capturas y da por buenas las sumas de control'
    for lugar in equipo antes despues tunel; do
        TZ=UTC tcpdump -nn -vv -r "capturas/$lugar.pcap" > leida 2> /dev/null
        [[ $(grep -cE '^[0-9]{2}:' leida) == "$(head -1 "contadores/$lugar.txt" | cut -d' ' -f1)" ]] || falla "tcpdump cuenta otra cosa en $lugar"
        if grep -qiE 'incorrect|bad .*cksum|wrong' leida; then falla "suma de control en $lugar"; fi
    done
    tcpdump --version 2>&1 | head -1
fi

echo '== la tabla de la parte 3 y lo que falta en la parte 4 salen de las capturas, no de revisar.py'
python3 - <<'PY'
from itertools import combinations
import capturas
import revisar
from sensor import leer_pcap

ve = {lugar: leer_pcap(f"capturas/{lugar}.pcap") for lugar in revisar.LUGARES}
for p in ve["equipo"]:
    p["micros"] -= 137_400_000
OFICINA, ROMANEO = "10.7.1.", capturas.ROMANEO
def punta(p, lado):
    return p[lado], p["puerto_" + lado]
# Cada pregunta, contestada solo con los paquetes de un lugar.
preguntas = {
    1: lambda c: sorted(p["puerto_origen"] for p in c if p["origen"] == ROMANEO and p["flags"] and p["flags"] & 4),
    2: lambda c: sorted({p["origen"] for p in c if punta(p, "destino") == ("203.0.113.9", 22)}),
    3: lambda c: sorted({p["origen"] for p in c if p["destino"] == "192.0.2.80"}),
    4: lambda c: sorted(p["bytes"] for p in c if punta(p, "destino") == ("10.7.1.11", 6100)),
    5: lambda c: [round(max((p["micros"] for p in c if ROMANEO in (p["origen"], p["destino"])), default=0) / 1e6)],
    6: lambda c: sorted({p["origen"] for p in c if p["puerto_origen"] == 51820 and p["origen"] != "203.0.113.9"}),
}
verdad = {1: [5432], 2: ["192.0.2.201", "198.51.100.150"], 3: ["10.7.1.30"], 4: [48] * 3,
          5: [capturas.INICIO + 58], 6: ["198.51.100.40"]}
for n, contestar in preguntas.items():
    dan = {lugar: contestar(paquetes) for lugar, paquetes in ve.items()}
    bien = {lugar for lugar, dado in dan.items() if dado == verdad[n]}
    assert bien == revisar.CONTESTAN[n], (n, dan)
    print(n, "la contestan:", ", ".join(sorted(bien)))
cuentas = {par: len(revisar.cubre(par)) for par in combinations(revisar.LUGARES, 2)}
print(cuentas)
assert sorted(cuentas.values())[-2:] == [4, 5] and cuentas["antes", "tunel"] == 5
# Ningún lugar ve un paquete de balanza que no vaya a despacho.
assert not [p for c in ve.values() for p in c if "10.7.1.20" in (p["origen"], p["destino"]) and "10.7.1.11" not in (p["origen"], p["destino"])]
clave = lambda p: (punta(p, "origen"), punta(p, "destino"), p["bytes"], round(p["micros"] / 10_000))
cerca = lambda p, q: clave(p)[:3] == clave(q)[:3] and abs(p["micros"] - q["micros"]) < 1000
faltan = {p["n"] for p in ve["equipo"] if p["puerto_origen"] != 6100 and not any(cerca(p, q) for q in ve["antes"])}
print("faltan en antes:", sorted(faltan))
assert faltan == revisar.FALTAN
PY

echo '== lo que check.sh acepta y rechaza'
bash preparar.sh 7
cat trabajo/eventos.txt
rechaza todo 'una ronda sin responder' 'Pregunta 1: falta.'
# responder TEXTO: suma renglones a una copia de la plantilla.
cp trabajo/respuestas.txt plantilla
responder() { { cat plantilla; printf '%s\n' "$@"; } > trabajo/respuestas.txt; }
tabla=('1 antes despues' '2 tunel' '3 antes' '4 equipo' '5 antes, despues' '6 tunel')
responder "${tabla[@]}" 'par antes tunel' 'quedan 4'
acepta lugares 'la solución'
responder '1: después y antes' '2 = túnel' '3 before' '4 host' '5 after, before' '6 tunnel' 'pair tunnel and before' 'left 4'
acepta lugares 'con acentos, en otro orden y con nombres en inglés'
responder "${tabla[@]}" 'par antes despues' 'quedan 2 4 6'
rechaza lugares 'el par de los que más contestan por separado' 'contesta 3 de las seis'
responder "${tabla[@]}" 'par despues tunel' 'quedan 3 4'
rechaza lugares 'el segundo par' 'contesta 4 de las seis'
responder "${tabla[@]}" 'par antes tunel' 'quedan ninguna'
rechaza lugares 'no decir qué queda' 'Quedan:'
responder "${tabla[@]:1}" '1 antes despues tunel' 'par antes tunel' 'quedan 4'
rechaza lugares 'leer adentro del túnel' 'Pregunta 1: sobra'
responder "${tabla[@]:0:4}" '5 despues' '6 tunel' 'par antes tunel' 'quedan 4'
rechaza lugares 'un lugar de menos' 'Pregunta 5: falta algún lugar'
responder "${tabla[@]:0:3}" '4 nadie' '5 antes despues' '6 tunel' 'par antes tunel' 'quedan 4'
rechaza lugares 'que nadie vea la balanza' 'Pregunta 4: falta algún lugar'
responder "${tabla[@]:0:5}" '6 router' 'par antes tunel' 'quedan 4'
rechaza lugares 'un lugar que no existe' 'no entiendo'

for valor in -137.4 '- 137,4 segundos' -137 '−137.400 s'; do
    responder "corregir $valor" 'faltan 7 9 12'; acepta reloj "corregir $valor"
done
responder 'fix: -137.4' 'missing: 12, 9 and 7'; acepta reloj 'en inglés y en otro orden'
responder 'corregir +137.4' 'faltan 7 9 12'; rechaza reloj 'el signo al revés' 'el signo no'
responder 'corregir 137.4' 'faltan 7 9 12'; rechaza reloj 'sin signo' 'van el signo'
responder 'corregir -77.4' 'faltan 7 9 12'; rechaza reloj 'un minuto de menos' 'restá las dos horas'
responder 'corregir -137.4' 'faltan 1 7 9 12 16 17'; rechaza reloj 'contar la balanza como pérdida' 'alguno de esos no se perdió'
responder 'corregir -137.4' 'faltan 7 9'; rechaza reloj 'dos en lugar de tres' 'escribiste 2'
responder 'corregir -137.4' 'faltan 8 9 12'; rechaza reloj 'un ACK que sí está' 'Compará con el contador'

guardar() { printf '%s\n' "$@" > trabajo/guardar.txt; }
buenos=('guarda antes flujos 180 para 3,5 lee administración' 'guarda antes cabeceras 7 para 1 lee administración' 'guarda tunel flujos 180 para 2,6 lee administración')
guardar "${buenos[@]}"; acepta guardar 'la solución'; tiene caso 'Ocupa 19.5 GB'
guardar 'guarda antes flujos 180 para 3 lee seguridad' 'guarda antes flujos 30 para 5 lee mesa de ayuda' 'guarda antes cabeceras 7 días para 1 lee seguridad' \
    'guarda túnel flujos 180 para 2 lee seguridad' 'guarda tunel flujos 180 para 6 lee seguridad'; acepta guardar 'un renglón por pregunta'
guardar 'keep before flows 180 days for 3 and 5 read by admin' 'keep before headers 7 days for 1 read by admin' 'keep tunnel flows 180 for 2, 6 read by admin'; acepta guardar 'en inglés'
guardar 'guarda antes cabeceras 7 para 1,5 lee redes' "${buenos[0]}" "${buenos[2]}"; acepta guardar 'una pregunta nombrada también en las cabeceras'
guardar 'guarda antes contenido 7 para 1 lee redes' "${buenos[0]}" "${buenos[2]}"; rechaza guardar 'contenido' 'ninguna de esas preguntas necesita el contenido'
guardar 'guarda antes flujos 180 para 1,3,5 lee redes' "${buenos[2]}"; rechaza guardar 'flujos para el rechazo' 'no alcanzan para una'
guardar 'guarda antes flujos 7 para 1 lee redes' "${buenos[0]}" "${buenos[2]}"; rechaza guardar 'solo flujos para el rechazo' 'ese registro no alcanza'
guardar 'guarda antes cabeceras 180 para 1,3,5 lee redes' "${buenos[2]}"; rechaza guardar 'todo en cabeceras' 'No entra en el disco'
guardar "${buenos[@]:0:2}" 'guarda tunel flujos 365 para 2,6 lee redes'; rechaza guardar 'un año por las dudas' 'más días'
guardar "${buenos[@]:0:2}" 'guarda tunel flujos 90 para 2,6 lee redes'; rechaza guardar 'menos días' 'pregunta 2, 6'
guardar "${buenos[@]}" 'guarda tunel cabeceras 5 para 2 lee redes'; rechaza guardar 'más detalle del que hace falta' 'alcanza con flujos'
guardar "${buenos[@]:0:2}" 'guarda tunel flujos 180 para 2,3,6 lee redes'; rechaza guardar 'una pregunta que ese lugar no contesta' 'no se contesta la pregunta 3'
guardar "${buenos[@]:0:2}" 'guarda tunel flujos 180 para 2,6 lee todos'; rechaza guardar 'que lea cualquiera' 'decí qué puesto'
guardar "${buenos[@]:0:2}" 'guarda tunel flujos 180 para 2,6'; rechaza guardar 'sin decir quién lee' 'no lo entiendo'
guardar "${buenos[@]:1}"; rechaza guardar 'olvidarse de dos preguntas' 'pregunta 3, 5'

echo '== las rondas de eventos, resueltas con lo que está escrito en el archivo'
mv trabajo ronda-7
cat > resolver.py <<'PY'
import contextlib
import io
from datetime import datetime, timedelta, timezone
from pathlib import Path

import revisar

utc, base = timezone.utc, Path("plantilla").read_text(encoding="utf-8")
def leer(texto):
    return datetime.fromisoformat(texto.replace("Z", "+00:00"))
def corregir(horas, de, fuente, cuanto):
    return {letra: hora + (cuanto if de[letra] == fuente else timedelta(0)) for letra, hora in horas.items()}
def revisa(carpeta, horas, orden):
    renglones = [f"{letra} {hora:%H:%M:%S}" for letra, hora in horas.items()] + ["orden " + " ".join(orden)]
    (carpeta / "respuestas.txt").write_text(base + "\n".join(renglones) + "\n", encoding="utf-8")
    with contextlib.redirect_stdout(io.StringIO()) as dijo:
        bien = revisar.revisar_eventos(carpeta)
    return bien, dijo.getvalue(), renglones
rondas = [7, *range(100, 160)]
for ronda in rondas:
    carpeta = Path(f"ronda-{ronda}")
    if ronda != 7:
        with contextlib.redirect_stdout(io.StringIO()):
            revisar.preparar(ronda, carpeta)
    filas = [linea.split() for linea in (carpeta / "eventos.txt").read_text(encoding="utf-8").splitlines() if linea[0] != "#"]
    corre = leer(filas[1][1]) - leer(filas[0][1])
    de, horas = {fila[0]: fila[1] for fila in filas[2:]}, {}
    for letra, fuente, *resto in filas[2:]:
        if fuente == "balanza":
            horas[letra] = datetime.fromisoformat(" ".join(resto[:2])).replace(tzinfo=timezone(timedelta(hours=-3))).astimezone(utc)
        else:
            horas[letra] = leer(resto[0]).astimezone(utc) - (corre if fuente == "despacho" else timedelta(0))
    orden = sorted(horas, key=horas.get)
    for mal, orden_mal, pista in ((corregir(horas, de, "despacho", corre), orden, "falta corregir el reloj"),
                                  (corregir(horas, de, "balanza", timedelta(hours=-3)), orden, "no dice la zona"),
                                  (horas, orden[:2] + orden[3:1:-1] + orden[4:], "Orden:")):
        bien, dijo, _ = revisa(carpeta, mal, orden_mal)
        assert not bien and pista in dijo, (ronda, pista, dijo)
    bien, dijo, renglones = revisa(carpeta, horas, orden)  # la buena queda escrita
    assert bien, (ronda, dijo)
    if ronda == 7:
        print(*renglones, sep="\n")
print(f"{len(rondas)} rondas resueltas; con el reloj, la zona o el orden mal, ninguna pasa.")
PY
python3 resolver.py
export TRABAJO=ronda-7
acepta eventos 'la ronda 7 resuelta'
unset TRABAJO
if TRABAJO=ronda-7 bash preparar.sh 7 2> /dev/null; then falla 'pisó una ronda que ya estaba'; fi
echo "check.sh aceptó $aceptados respuestas buenas y rechazó $rechazados malas."

echo '== lo que publica la clase es lo que sale'
clase=$lab/../../clases/07-donde-poner-un-sensor
if [[ -f $clase/practica.en.md ]]; then
    python3 - "$clase" <<'PY'
import subprocess
import sys
from pathlib import Path
clase = Path(sys.argv[1])
eventos = Path("ronda-7/eventos.txt").read_text(encoding="utf-8").strip()
for lengua in ("", ".en"):
    practica = (clase / f"practica{lengua}.md").read_text(encoding="utf-8")
    for lugar in ("equipo", "antes", "despues", "tunel"):
        sale = subprocess.run([sys.executable, "sensor.py", "mostrar", f"capturas/{lugar}.pcap"], capture_output=True, text=True, check=True)
        assert sale.stdout.strip() in practica, (lengua, lugar)
        assert Path(f"contadores/{lugar}.txt").read_text(encoding="utf-8").strip() in practica, (lengua, lugar)
    assert eventos in practica, lengua
print("Las capturas, los contadores y la ronda 7 publicados coinciden, en los dos idiomas.")
PY
fi
echo 'Todo bien.'
