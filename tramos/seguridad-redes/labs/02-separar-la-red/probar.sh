#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh ./*.txt redes "$tmp"
cd "$tmp"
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
alcance() { "$python" -B alcance.py "$@"; }
# plan CÓDIGO NOMBRE: revisa el plan que llega por la entrada.
plan() {
    cat > trabajo/plan.txt
    corre "$1" bash check.sh plan
    echo "bien: $2"
}

echo '== parte 2: la red de hoy'
corre 0 alcance recorrer redes/antes.txt agente
cat salida.txt
dice 'Desde agente se alcanzan 6 de los otros 7 equipos, con 3 zonas'
dice 'copias     pasando por otro: agente -> admin -> copias; agente -> catalogo -> copias'
dice 'No se alcanzan: cabina'
grep -v '^permite' redes/antes.txt > sin-reglas.txt
corre 0 alcance recorrer sin-reglas.txt agente
cat salida.txt
dice 'se alcanzan 3 de los otros 7'
corre 0 alcance recorrer redes/antes.txt cabina
dice 'se alcanzan 3 de los otros 7'
corre 1 alcance tareas redes/antes.txt
[[ $(grep -c '^REVISAR' salida.txt) == 2 ]] || falla 'en la red de hoy tienen que andar todas las tareas'

echo '== parte 3: la ronda'
corre 2 bash check.sh
dice 'Falta la carpeta trabajo/'
corre 0 bash preparar.sh
corre 2 bash preparar.sh
corre 1 bash check.sh ronda
dice 'Ronda: 0 de 7'
"$python" -B - <<'PY'
# Cuatrocientas rondas. El alcance se calcula acá de otra manera y tiene que dar lo mismo.
from pathlib import Path
import alcance

hechas = 0
for texto in alcance.sortear():
    Path("azar.txt").write_text(texto, encoding="utf-8")
    red = alcance.Red("azar.txt")
    if not alcance.buena(red):
        continue
    equipos = list(red.zona_de)
    pasos = {(a, b): 1 if red.motivo(a, b) else 99 for a in equipos for b in equipos if a != b}
    for medio in equipos:
        for a, b in pasos:
            if medio not in (a, b):
                pasos[a, b] = min(pasos[a, b], pasos[a, medio] + pasos[medio, b])
    esperado = {b: n for (a, b), n in pasos.items() if a == "agente" and n < 99}
    dado = {b: len(c[0]) - 1 for b, c in red.recorrer("agente").items()}
    assert esperado == dado, texto
    assert 1 in dado.values() and max(dado.values()) >= 3 and len(dado) < 7, texto
    hechas += 1
    if hechas == 400:
        break
red = alcance.Red("trabajo/ronda.txt")
caminos = red.recorrer("agente")
with open("trabajo/respuestas.txt", "w", encoding="utf-8") as hoja:
    for equipo in red.zona_de:
        if equipo != "agente":
            print(equipo + ":", "no" if equipo not in caminos else "Directo" if len(caminos[equipo][0]) == 2 else "indirecto", file=hoja)
PY
corre 0 bash check.sh ronda
dice 'Ronda: 7 de 7'
sed 's/indirecto/directo/' trabajo/respuestas.txt > hoja.txt && cp hoja.txt trabajo/respuestas.txt
corre 1 bash check.sh ronda

echo '== parte 4: planes que sirven'
necesarias='permite agente -> catalogo 443
permite oficina -> catalogo 443
permite catalogo -> archivo 8443
permite cabina -> archivo 445
permite admin -> catalogo, archivo, copias 22'
plan 0 'el plan de la solución' <<'PLAN'
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona admin: admin
zona copias: copias

permite agente -> catalogo 443              # leer fichas y proponer
permite oficina -> catalogo 443             # consultar y corregir
permite cabina -> archivo 445               # guardar cintas
permite admin -> catalogo, archivo, copias 22   # administrar
permite copias -> servidores 22             # ir a buscar las copias
PLAN
cat salida.txt
dice 'Desde agente se alcanzan 2 de los otros 7 equipos'
plan 0 'el agente sigue con la oficina' <<PLAN
zona trabajo: oficina, impresora, agente
zona servidores: catalogo, archivo
zona sala: cabina
zona reserva: admin, copias
$necesarias
permite copias -> servidores 22
PLAN
dice 'Desde agente se alcanzan 4 de los otros 7 equipos'
dice 'Aviso: la regla'
plan 0 'una zona por equipo, con flecha tipográfica y tcp' <<PLAN
zona a: agente
zona b: oficina
zona c: impresora
zona d: admin
zona e: catalogo
zona f: archivo
zona g: copias
zona h: cabina
${necesarias//->/→}
permite oficina -> impresora tcp 631
permite copias -> catalogo 22
permite copias -> archivo todo
PLAN
plan 0 'cabina junto a los servidores' <<PLAN
zona trabajo: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo, cabina
zona reserva: admin, copias
permite agente, oficina -> catalogo 443
permite reserva -> servidores 22
PLAN

echo '== parte 4: planes que no sirven'
plan 1 'más zonas, y el servidor manda la copia' <<PLAN
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona admin: admin
zona copias: copias
$necesarias
permite servidores -> copias 22
PLAN
cat salida.txt
dice 'REVISAR  copias se alcanza: agente -> catalogo -> copias'
plan 1 'solo el archivo manda la suya: tres pasos' <<PLAN
zona escritorio: oficina, impresora
zona agente: agente
zona web: catalogo
zona servidores: archivo
zona sala: cabina
zona admin: admin
zona copias: copias
$necesarias
permite archivo -> copias 22
permite copias -> catalogo 22
PLAN
dice 'REVISAR  copias se alcanza: agente -> catalogo -> archivo -> copias'
plan 1 'el agente quedó con admin' <<PLAN
zona escritorio: oficina, impresora
zona gestion: agente, admin
zona servidores: catalogo, archivo
zona sala: cabina
zona copias: copias
$necesarias
permite copias -> servidores 22
PLAN
dice 'REVISAR  copias se alcanza: agente -> admin -> copias'
plan 1 'sin copias de seguridad' <<PLAN
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona admin: admin
zona copias: copias
$necesarias
PLAN
dice 'REVISAR  copia de archivo'
dice 'bien     copias no se alcanza'
plan 1 'la impresora quedó sin regla y con otro puerto' <<PLAN
zona oficina: oficina
zona impresora: impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona admin: admin
zona copias: copias
$necesarias
permite oficina -> impresora 443
permite copias -> servidores 22
PLAN
dice 'REVISAR  oficina -> impresora 631'
[[ $(grep -c '^REVISAR' salida.txt) == 1 ]] || falla 'tenía que fallar una sola tarea'

echo '== parte 4: archivos mal escritos'
plan 2 'falta un equipo' <<< 'zona a: agente, oficina, impresora, admin, catalogo, archivo, cabina'
dice 'no están en ninguna zona: copias'
plan 2 'un equipo en dos zonas' <<< $'zona a: agente\nzona b: agente'
dice 'agente ya está en una zona'
plan 2 'un nombre que no existe' <<< $'zona a: agente\npermite agente -> catlogo 443'
dice 'línea 2: catlogo no es un equipo ni una zona'
plan 2 'una zona que se llama como un equipo ajeno' <<< $'zona copias: copias, admin\npermite admin -> copias 22'
dice 'Cambiá el nombre de la zona'
plan 2 'sin puerto' <<< $'zona a: agente\nzona b: catalogo\npermite agente -> catalogo'
dice 'La forma es ORIGEN -> DESTINO PUERTO'

echo '== error plantado'
cat > redes/nota.txt <<'PLAN'
zona escritorio: oficina, impresora
zona agente: agente
zona servidores: catalogo, archivo
zona sala: cabina
zona reserva: admin, copias
permite agente -> catalogo 443
permite oficina -> catalogo 443
permite cabina -> archivo 445
permite reserva -> servidores 22
PLAN
corre 0 alcance tareas redes/nota.txt
dice 'Desde agente se alcanzan 2 de los otros 7'
dice 'archivo    pasando por otro: agente -> catalogo -> archivo'
corre 0 alcance recorrer redes/nota.txt catalogo
dice 'archivo    directo: misma zona'
dice 'No se alcanzan: oficina, impresora, agente, cabina, admin, copias'
corre 0 alcance recorrer redes/nota.txt copias
dice 'catalogo   directo: regla'
dice 'archivo    directo: regla'
sed -e '/^zona reserva/d' -e 's/^zona agente: agente/zona gestion: agente, admin\nzona copias: copias/' \
    -e 's/^permite reserva.*/permite admin, copias -> servidores 22\npermite admin -> copias 22/' redes/nota.txt > seis.txt
corre 1 alcance tareas seis.txt
dice 'REVISAR  copias se alcanza: agente -> admin -> copias'
sed -e '/^zona sala/d' -e 's/^zona servidores.*/&, cabina/' redes/nota.txt > siete.txt
corre 0 alcance tareas siete.txt
dice 'Desde agente se alcanzan 3 de los otros 7'
sed -e '/^zona agente/d' -e 's/^zona escritorio.*/&, agente/' redes/nota.txt > ocho.txt
corre 0 alcance recorrer ocho.txt agente
dice 'Desde agente se alcanzan 4 de los otros 7'

echo '== parte 5: los dos planes de la estación'
corre 1 alcance tareas redes/anillado-a.txt tareas-anillado.txt
cat salida.txt
dice 'Desde agente se alcanzan 2 de los otros 6 equipos, con 6 zonas'
[[ $(grep -c '^REVISAR' salida.txt) == 1 ]] || falla 'en el plan A tienen que andar todas las tareas'
corre 0 alcance tareas redes/anillado-b.txt tareas-anillado.txt
cat salida.txt
dice 'Desde agente se alcanzan 4 de los otros 6 equipos, con 3 zonas'
corre 0 alcance recorrer redes/anillado-a.txt camara
dice 'se alcanzan 4 de los otros 6'
corre 0 alcance recorrer redes/anillado-b.txt camara
dice 'se alcanzan 2 de los otros 6'
sed 's/^permite base -> copias 22/permite copias -> base 22/' redes/anillado-a.txt > c.txt
corre 0 alcance tareas c.txt tareas-anillado.txt
dice 'Desde agente se alcanzan 1 de los otros 6 equipos'
grep -v 'base -> copias' redes/anillado-a.txt > d.txt
corre 1 alcance tareas d.txt tareas-anillado.txt
dice 'REVISAR  copia de base'
calla 'REVISAR  copias se alcanza'
echo '== todo bien'
