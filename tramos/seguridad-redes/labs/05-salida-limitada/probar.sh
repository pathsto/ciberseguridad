#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal, sin red, y la borra al salir.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -R ./*.py ./*.sh ./*.txt registros campanas "$tmp"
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
salida() { "$python" -B salida.py "$@"; }
# lista CÓDIGO NOMBRE: revisa la lista que llega por la entrada.
lista() {
    cat > trabajo/lista.txt
    corre "$1" bash check.sh lista
    echo "bien: $2"
}

echo '== parte 2: la semana'
corre 0 salida resumir registros/semana.txt
cat salida.txt
[[ $(wc -l < salida.txt) -eq 11 ]] || falla 'tenían que salir diez destinos'
grep -q 'pegar.example .* 48210377 ' salida.txt || falla 'falta la subida grande'
if grep -q 'indices.costos' registros/semana.txt; then falla 'la tarea mensual no tiene que estar en la semana'; fi

echo '== parte 3: listas que sirven'
corre 2 bash check.sh
dice 'Falta la carpeta trabajo/'
corre 0 bash preparar.sh
corre 2 bash preparar.sh
corre 1 bash check.sh lista
dice 'pedidos necesarios que no pasan'
buena='dns 192.168.50.3                         # buscar el proxy
permite correo.tranvias.example 443      # tarea 1
permite api.modelo.example 443           # tarea 2
permite precios.barnices.example 8443    # tarea 3
permite archivos.barnices.example 443    # tarea 3, las fotos
permite paquetes.sistema.example 443     # tarea 4
permite indices.costos.example 443       # tarea 5'
lista 0 'la de la solución' <<< "$buena"
cat salida.txt
calla 'Aviso'
cp trabajo/lista.txt solucion.txt
lista 0 'otra manera de escribirla, en otro orden' <<'LISTA'
permite INDICES.costos.example:443
permite paquetes.sistema.example. 443
permite archivos.barnices.example 443/tcp
permite precios.barnices.example tcp 8443
permite api.modelo.example:443
Permite correo.tranvias.example   443
permite correo.tranvias.example 443
DNS 192.168.50.3:53
LISTA
dice 'Aviso    línea 1'

lista 0 'con tabuladores en lugar de espacios' <<< "$(tr -s ' ' '\t' <<< "$buena")"

echo '== parte 3: listas que no sirven'
lista 1 'falta la tarea mensual' <<< "$(grep -v indices <<< "$buena")"
dice 'hay 1 pedido necesario que no pasa.'
lista 1 'falta el equipo de las fotos' <<< "$(grep -v archivos <<< "$buena")"
lista 1 'falta el DNS' <<< "$(grep -v '^dns' <<< "$buena")"
lista 1 'todo lo que aparece en la semana' <<< "$buena
permite uso.editor.example 443
permite pegar.example 443"
dice 'REVISAR  línea 8: ninguna tarea necesita uso.editor.example'
dice 'REVISAR  línea 9: ninguna tarea necesita pegar.example'
lista 1 'un comodín del proveedor' <<< "$(sed 's/^permite archivos/permite */' <<< "$buena")"
dice 'por ejemplo otro.barnices.example'
lista 1 'todo permitido' <<< $'dns 192.168.50.3\npermite * 443\npermite * 8443'
lista 1 'un puerto de más' <<< "$buena
permite precios.barnices.example 443"
dice 'en el puerto 443'
lista 1 'un DNS de afuera, además del propio' <<< "$buena
dns 203.0.113.9"
dice '203.0.113.9 no es el servidor de DNS del taller'
lista 1 'vacía' <<< '# nada'

echo '== parte 3: archivos mal escritos'
lista 2 'una dirección en lugar del nombre' <<< 'permite 198.51.100.20 443'
dice 'va el nombre del servicio'
lista 2 'una dirección, con tabuladores' <<< $'permite\t198.51.100.20\t443'
dice 'va el nombre del servicio'
lista 2 'la palabra sola' <<< 'permite'
lista 2 'una página en lugar del nombre' <<< 'permite https://api.modelo.example/ 443'
lista 2 'sin puerto' <<< 'permite api.modelo.example'
dice 'La forma es NOMBRE PUERTO'
lista 2 'un puerto que no existe' <<< 'permite api.modelo.example 70000'
lista 2 'un DNS por nombre' <<< 'dns servidor'
lista 2 'otra palabra' <<< 'permitir api.modelo.example 443'

echo '== parte 4: direcciones en lugar de nombres'
corre 0 salida por-ip solucion.txt registros/semana.txt 2026-11-02
cat salida.txt
dice 'SE CORTA api.modelo.example:443 en 198.51.100.77: 6 veces, desde 2026-11-05 11:40'
dice 'SE CUELA pegar.example:443 en 203.0.113.40: 1 vez, desde 2026-11-05 03:12'
[[ $(grep -c '^  SE ' salida.txt) == 2 ]] || falla 'tenían que ser dos diferencias'
corre 2 salida por-ip solucion.txt registros/semana.txt 2026-12-01

echo '== parte 5: pedidos nuevos'
corre 0 salida aplicar solucion.txt ejemplo.txt
cat salida.txt
dice 'Pasan 2 de 6'
corre 1 bash check.sh ronda
dice 'Ronda: 0 de 10'
"$python" -B - <<'PY'
# Mil rondas: la respuesta prevista y la lista de la solución tienen que coincidir, y no faltar ningún caso.
import salida
lista = salida.Lista("solucion.txt")
for _ in range(1000):
    pedidos = salida.sortear()
    assert len(set(pedidos)) == 10
    leidos = [salida.pedido_de(p, "") for p in pedidos]
    dadas = [salida.respuesta_de(p) for p in leidos]
    for pedido, respuesta in zip(leidos, dadas):
        pasa, quien, _ = lista.decidir(pedido)
        assert respuesta == ("pasa" if pasa else quien), pedido
    assert {"pasa", "router", "proxy"} == set(dadas)
    assert any(t == "proxy" and p not in (443, 8443) or (n, p) == ("precios.barnices.example", 443) for t, n, p in leidos)
    assert any(t != "proxy" and p == 53 and not n.startswith("192.168.") for t, n, p in leidos)
hechos = [salida.respuesta_de(salida.pedido_de(t, "")) for _, t, _ in salida.lineas("trabajo/pedidos.txt")]
with open("trabajo/respuestas.txt", "w", encoding="utf-8") as hoja:
    for i, respuesta in enumerate(hechos, 1):
        print(f"{i}: {respuesta.capitalize() if i % 2 else respuesta}", file=hoja)
PY
corre 0 bash check.sh ronda
dice 'Ronda: 10 de 10'
sed 's/: [Rr]outer/: proxy/' trabajo/respuestas.txt > hoja.txt && cp hoja.txt trabajo/respuestas.txt
corre 1 bash check.sh ronda
echo '3 pasa' > trabajo/respuestas.txt
corre 2 bash check.sh ronda

echo '== parte 6: la fundición'
corre 0 salida aplicar campanas/lista.txt campanas/pedidos.txt
cat salida.txt
dice 'PASA  proxy   proxy CONNECT k7.nube.example:443'
dice 'NO    proxy   proxy CONNECT nube.example:443'
sed 's/^permite \*/permite campanas/' campanas/lista.txt > cambiada.txt
corre 0 salida aplicar cambiada.txt campanas/pedidos.txt
cat salida.txt
dice 'PASA  proxy   proxy CONNECT campanas.nube.example:443'
dice 'NO    proxy   proxy CONNECT k7.nube.example:443'
corre 0 salida por-ip cambiada.txt campanas/noche.txt 2026-11-19
dice 'SE CUELA k7.nube.example:443'
echo '== todo bien'
