#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# tiene ARCHIVO TEXTO: el archivo contiene ese texto, tal cual.
tiene() { grep -qF -- "$2" "$1" || { cat "$1" >&2; falla "falta «$2»"; }; }
rechaza() { if bash check.sh "$1" > caso; then cat caso; falla "aceptó: $2"; fi; }

uname -sm
python3 --version
cp ./*.py ./*.sh "$tmp"
cd "$tmp"

echo '== partes 1 y 2: preparar y seis pedidos a mano'
if bash check.sh 2> /dev/null; then falla 'pasó sin preparar'; fi
bash preparar.sh
if bash preparar.sh 2> /dev/null; then falla 'pisó un trabajo que ya estaba'; fi
rechaza mano 'un archivo sin respuestas'
[[ $(grep -c 'así: 9 permitido 4' caso) == 6 ]] || { cat caso; falla 'el aviso tiene que usar un ejemplo que no sea una respuesta'; }
cp trabajo/respuestas.txt vacio
printf '%s\n' '1 permitido 2' '2 negado 1' '3 negado ninguna' '4 permitido 3' \
    '5 permitido 3' '6 permitido 2' > bien
cat vacio bien > trabajo/respuestas.txt
bash check.sh mano
# Otras formas de escribir lo mismo.
printf '%s\n' 'Pedido 1: Permitido, entrada 2' '2 - negado - 1' '3 denied none' '4. allowed 3' \
    '5) PERMITIDO 3' '6 allowed entry 2' > trabajo/respuestas.txt
bash check.sh mano > caso || { cat caso; falla 'no aceptó otra forma de escribir'; }
# Con una respuesta cambiada, marca esa y ninguna otra.
for cambio in '1 negado 1' '1 permitido 3' '2 permitido 3' '3 permitido 2' '3 negado 2' \
    '4 permitido 2' '5 negado 2' '5 permitido 1' '6 negado ninguna' '6 permitido 1'; do
    numero=${cambio%% *}
    { grep -v "^$numero " bien; echo "$cambio"; } > trabajo/respuestas.txt
    rechaza mano "$cambio"
    [[ $(grep -c 'revisalo' caso) == 1 ]] || { cat caso; falla "tenía que marcar uno solo con $cambio"; }
    tiene caso "Pedido $numero: revisalo"
done
cp bien trabajo/respuestas.txt

echo '== parte 4: la función'
rechaza funcion 'la función sin completar'
cat caso
tiene caso 'Falta completar decidir'
# Sale bien con la solución de referencia y con otras formas válidas de escribirla.
cp resuelto.py trabajo/acceso.py
SEMILLA=8 bash check.sh funcion
echo '-- la tabla de la parte 3'
bash check.sh tabla | tee caso
tiene caso 'nelida-comun      negado ninguna    negado 1'
tiene caso 'nelida-elevado    permitido 2       negado 1'
tiene caso 'nelida-sin-grupo  negado ninguna    permitido 2'
cat > trabajo/acceso.py <<'PY'
def decidir(token, lista, pedido):
    if lista is None:
        return ["allowed", 0]
    concedidos = set()
    n = 0
    while n < len(lista):
        e = lista[n]
        n += 1
        if e["sid"] in token:
            pendientes = {x for x in pedido if x not in concedidos}
            if e["tipo"] == "niega" and pendientes.intersection(e["permisos"]):
                return ["denied", n]
            if e["tipo"] == "permite" and token[e["sid"]] != "solo-negar":
                concedidos.update(e["permisos"])
                if concedidos.issuperset(pedido):
                    return ["allowed", n]
    return ["denied", "none"]
PY
bash check.sh > caso || { cat caso; falla 'no aceptó otra función correcta'; }

echo '== funciones equivocadas'
# mala NOMBRE VIEJO NUEVO REGLA: cambia una línea de la solución y tiene que fallar en esa regla.
mala() {
    python3 - "$2" "$3" <<'PY'
import sys
viejo, nuevo = sys.argv[1:]
with open("resuelto.py", encoding="utf-8") as archivo:
    programa = archivo.read()
assert programa.count(viejo) == 1, viejo
with open("trabajo/acceso.py", "w", encoding="utf-8") as archivo:
    archivo.write(programa.replace(viejo, nuevo))
PY
    rechaza funcion "$1"
    tiene caso "Tu función falla en: $4."
    echo "rechazada: $1"
}
mala 'usa el pedido entero al negar' 'if faltan & entrada' 'if pedido & entrada' 'negar algo que ya estaba concedido'
mala 'el SID solo para negar concede' 'elif uso == "habilitado":' 'else:' 'un SID solo para negar no concede'
mala 'el SID solo para negar no existe' 'if uso is None:' 'if uso != "habilitado":' 'un SID solo para negar sí niega'
mala 'cualquier negación corta' 'if faltan & entrada["permisos"]:' 'if True:' 'una negación de otro permiso no corta'
mala 'no junta permisos' 'faltan = faltan - entrada["permisos"]' 'faltan = set(pedido) - entrada["permisos"]' 'los permisos de varias entradas se juntan'
mala 'al final permite' 'return "negado", None' 'return "permitido", None' 'si al final falta algo'
mala 'sin lista, niega' 'return "permitido", None' 'return "negado", None' 'el archivo sin lista'
mala 'lista vacía como si faltara' 'if lista is None:' 'if not lista:' 'la lista vacía'
mala 'cuenta desde 0' 'start=1' 'start=0' 'un SID que no está en el token no cuenta'
mala 'mira a todos' 'if uso is None:' 'if False:' 'un SID que no está en el token no cuenta'
mala 'primero las negaciones' 'enumerate(lista, start=1)' 'sorted(enumerate(lista, start=1), key=lambda x: x[1]["tipo"])' 'el orden de las entradas'
printf 'def decidir(token, lista, pedido):\n    return token["no está"]\n' > trabajo/acceso.py
rechaza funcion 'una función con un error'
tiene caso 'trabajo/acceso.py se detuvo en la línea 2: KeyError'
printf 'def decidir(token, lista, pedido)\n    return 1\n' > trabajo/acceso.py
rechaza funcion 'un archivo mal escrito'
tiene caso 'se detuvo en la línea 1: SyntaxError'
echo 'Todo bien.'
