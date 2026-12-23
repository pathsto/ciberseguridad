#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta con un usuario común. No lo abras antes de terminar.
# Sin los programas de Kerberos (el Ubuntu del CI) prueba solo el verificador. La práctica corre en la imagen de Debian 13.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
for guion in *.sh; do bash -n "$guion"; done
copia=$(mktemp -d)
trap 'bash "$copia/kdc.sh" apagar > /dev/null 2>&1 || true; rm -rf "$copia"' EXIT
cp ./*.sh ./*.py ./*.txt "$copia"
cd "$copia"
export USER=${USER:-practica} # en el contenedor del CI el usuario no tiene nombre, y kadmin.local pide uno

python3 -B - <<'PY'
import contextlib, io, pathlib, re, revisar
REAL = """baja-planillas-con-el-ticket-que-tenia sigue
baja-boyas-con-el-ticket-inicial sigue
baja-kinit-nuevo corta
vencido-planillas corta
vencido-boyas corta
vencido-kinit-nuevo corta
lista-planillas-celia corta
lista-boyas-celia sigue
clave-con-la-vieja-celia sigue
clave-sin-la-vieja-celia corta
clave-sin-la-vieja-omar corta
"""
pathlib.Path("esperado.txt").write_text(REAL)
real = dict(r.split() for r in REAL.splitlines())
vacia = pathlib.Path("respuestas.txt").read_text(encoding="utf-8")
assert set(re.findall(r"^([a-z-]+):$", vacia, re.M)) == set(real), "la plantilla y la medición no tienen las mismas filas"


def dice(texto):
    pathlib.Path("prueba.txt").write_text(texto, encoding="utf-8")
    pantalla = io.StringIO()
    with contextlib.redirect_stdout(pantalla):
        codigo = revisar.main("prueba.txt", "esperado.txt")
    return codigo, pantalla.getvalue()


completa = re.sub(r"^([a-z-]+):$", lambda m: f"{m[1]}: {real[m[1]]}", vacia, flags=re.M)
pathlib.Path("resuelta.txt").write_text(completa, encoding="utf-8")
buenas = {
    "tal cual": completa,
    "mayúsculas, punto y espacios": completa.replace(": corta", " :  Corta. ").replace(": sigue", ":SIGUE"),
    "con igual": re.sub(r"^([a-z-]+):", r"\1 =", completa, flags=re.M),
    "sin comentarios y al revés": "\n".join(reversed([r for r in completa.splitlines() if r and r[0] != "#"])),
    "con una nota al final": completa.replace(": corta", ": corta  # lo vi en el registro"),
    "se corta": completa.replace(": corta", ": se corta"),
    "guardada en Windows": "\ufeff" + completa.replace("\n", "\r\n"),
}
for nombre, texto in buenas.items():
    codigo, salio = dice(texto)
    assert codigo == 0, (nombre, salio)
assert dice(vacia)[0] == 1 and dice(vacia)[1].count("FALTA") == len(real)
for fila in real:
    otra = {"corta": "sigue", "sigue": "corta"}[real[fila]]
    codigo, salio = dice(completa.replace(f"{fila}: {real[fila]}", f"{fila}: {otra}"))
    assert codigo == 1 and f"REVISAR {fila}" in salio and salio.count("bien ") == len(real) - 1, salio
    for malo in ("", "no sé", "corta o sigue"):
        assert dice(completa.replace(f"{fila}: {real[fila]}", f"{fila}: {malo}"))[0] == 1, (fila, malo)
assert dice(completa + "otra-fila: corta\n")[0] == 1
assert dice(completa + "baja-kinit-nuevo: sigue\n")[0] == 1
print(f"revisar.py: {len(buenas)} tablas buenas aceptadas y cada fila equivocada, vacía o dudosa, marcada.")
PY

PATH=$PATH:/usr/sbin
if ! command -v krb5kdc > /dev/null || ! python3 -c 'import gssapi' 2> /dev/null; then
    echo 'Acá no están los programas de Kerberos: la práctica no corrió. Corre en la imagen de Debian 13 (docker).'
    exit 0
fi

falla() { echo "FALLA: $*" >&2; exit 1; }
titulo() { printf '\n=== %s\n' "$*"; }
# ver ESPERADO ORDEN...: muestra la orden y lo que dice, y exige ese texto (o su ausencia, con !).
ver() {
    local esperado=$1 dio=0 dijo
    shift
    echo "\$ $*"
    dijo=$("$@" 2>&1) || dio=$?
    if [[ -n $dijo ]]; then printf '%s\n' "$dijo"; fi
    if [[ $dio != 0 ]]; then echo "[código de salida $dio]"; fi
    [[ -n $esperado || $dio == 0 ]] || falla 'tenía que salir bien'
    if [[ $esperado == !* ]]; then [[ $dijo != *"${esperado#!}"* ]] || falla "no se esperaba «${esperado#!}»"
    else [[ $dijo == *"$esperado"* ]] || falla "se esperaba «$esperado»"; fi
}
clave() { sed -n "s/^$1 *//p" trabajo/contrasenas.txt; }
kinit_con() { local quien=$1; shift; kinit "$@" "$quien" <<< "$(clave "$quien")"; }
registro() { bash kdc.sh registro | wc -l | tr -d ' '; }

vence() { date -d "$(klist | sed -n 's/^[^ ]* [^ ]*  \([^ ]* [^ ]*\)  krbtgt.*/\1/p')" +%s; }

titulo 'El equipo'
grep PRETTY_NAME /etc/os-release
dpkg-query -W krb5-kdc krb5-admin-server krb5-user python3-gssapi
cat /usr/lib/systemd/system/krb5-kdc.service /usr/lib/systemd/system/krb5-admin-server.service || true

titulo '1. Crear'
ver 'listo' bash crear.sh
ver 'Ya hay un reino' bash crear.sh || true
ver '127.0.0.1:7088' ss -lntu
if ss -lntu | grep -E '(0\.0\.0\.0|\*|\[::\]):7088'; then falla 'escucha hacia afuera'; fi
source entorno.sh celia
ver 'krbtgt/MAREAS.EXAMPLE' kadmin.local list_principals
ver 'faro.example' klist -k trabajo/servicios/planillas/keytab
ver 'No credentials cache' klist

titulo '2. El ticket inicial'
ver 'Password incorrect' bash -c 'kinit celia <<< otra-cosa'
ver '' kinit_con celia
ver 'krbtgt/MAREAS.EXAMPLE' klist
ver '!planillas/' klist
ver 'kvno = ' kvno planillas/faro.example
ver 'planillas/faro.example' klist
ver '!boyas/' klist
ver 'TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for planillas/' bash kdc.sh registro
[[ $(registro) == $(grep -c '_REQ (' trabajo/kdc/registro.log) ]] || falla 'el resumen saltea pedidos'
echo 'Un renglón entero del registro:'
tail -n 1 trabajo/kdc/registro.log

titulo '3. El servicio valida'
antes=$(registro)
ver 'tickets de celia' python3 pedir.py planillas
if grep -aqF "$(clave celia)" trabajo/pedido-planillas.bin; then falla 'la contraseña va en el pedido'; fi
echo 'La contraseña no está en el pedido.'
ver 'ENTRA' python3 servicio.py planillas
ver 'RECHAZADO' python3 servicio.py planillas
[[ $(registro) == "$antes" ]] || falla 'el servicio o el pedido hablaron con el KDC'
echo "Renglones de pedidos en el registro: $antes antes y $(registro) después."
cp trabajo/pedido-planillas.bin trabajo/pedido-boyas.bin
ver 'RECHAZADO' python3 servicio.py boyas
rm trabajo/pedido-boyas.bin

titulo '3b. Con el KDC apagado'
ver 'apagado' bash kdc.sh apagar
ver 'tickets de celia' python3 pedir.py planillas
ver 'ENTRA' python3 servicio.py planillas
ver 'No se pudo' python3 pedir.py boyas
ver 'Cannot contact' kinit_con celia
ver 'corre' bash kdc.sh arrancar
ver 'krbtgt' klist

titulo '4. La baja'
ver '' kadmin.local modify_principal -allow_tix celia
ver 'DISALLOW_ALL_TIX' kadmin.local get_principal celia
ver '' klist
ver 'tickets de celia' python3 pedir.py planillas
ver 'ENTRA' python3 servicio.py planillas
ver 'tickets de celia' python3 pedir.py boyas
ver 'ENTRA' python3 servicio.py boyas
ver 'revoked' kinit_con celia
ver 'boyas/' klist
ver 'AS_REQ CLIENT LOCKED OUT: celia@' bash kdc.sh registro

titulo '4b. Vencer'
# Mientras tanto, el verificador mide en otros dos reinos.
cp resuelta.txt trabajo/respuestas.txt
bash check.sh > check.txt 2>&1 & con_check=$!
sleep 3 # para que el primero ya tenga su puerto
bash medir.sh medidas.txt > medir.txt 2>&1 & con_medir=$!
ver '' kadmin.local modify_principal +allow_tix celia
ver '' kinit_con celia -l 1m
ver 'Pedido' python3 pedir.py planillas
ver '' klist
ver '' kadmin.local modify_principal -allow_tix celia
ver 'ENTRA' python3 servicio.py planillas
sleep 20
ver 'Pedido' python3 pedir.py boyas
ver 'ENTRA' python3 servicio.py boyas
ver 'boyas/' klist
while (( $(vence) - $(date +%s) > 5 )); do sleep 1; done
ver 'Pedido' python3 pedir.py planillas
while (( $(date +%s) <= $(vence) + 3 )); do sleep 1; done
echo "Pasaron 4 segundos del vencimiento. El pedido se armó antes:"
ver 'ENTRA' python3 servicio.py planillas
ver 'No se pudo' python3 pedir.py planillas
ver 'No se pudo' python3 pedir.py boyas
ver 'xpired' kvno boyas/faro.example
ver 'revoked' kinit_con celia
ver '' klist
ver '' bash kdc.sh registro

titulo '5. Cortar antes'
ver '' kadmin.local modify_principal +allow_tix celia
ver '' kinit_con celia
ver '' python3 pedir.py planillas
ver 'ENTRA' python3 servicio.py planillas
sed -i '/^celia@/d' trabajo/servicios/planillas/permitidos.txt
ver '' python3 pedir.py planillas
ver 'no está en mi lista' python3 servicio.py planillas
ver '' python3 pedir.py boyas
ver 'ENTRA' python3 servicio.py boyas
echo celia@MAREAS.EXAMPLE >> trabajo/servicios/planillas/permitidos.txt
source entorno.sh omar
ver '' kinit_con omar
ver 'tickets de omar' python3 pedir.py planillas
ver 'ENTRA' python3 servicio.py planillas
source entorno.sh celia
k=trabajo/servicios/planillas/keytab
ver '' kadmin.local ktadd -k $k planillas/faro.example
ver '' klist -k $k
ver '' python3 pedir.py planillas
ver 'ENTRA' python3 servicio.py planillas
ver '' kadmin.local ktremove -k $k planillas/faro.example old
ver '' klist -k $k
ver '' python3 pedir.py planillas
ver 'RECHAZADO' python3 servicio.py planillas
source entorno.sh omar
ver 'tickets de omar' python3 pedir.py planillas
ver 'RECHAZADO' python3 servicio.py planillas
ver '' kinit_con omar
ver '' python3 pedir.py planillas
ver 'ENTRA' python3 servicio.py planillas
source entorno.sh celia

titulo '6. El verificador'
wait $con_check || { cat check.txt >&2; falla 'check.sh rechazó la tabla resuelta'; }
cat check.txt
grep -q 'Todo coincide' check.txt || falla 'check.sh no terminó bien'
wait $con_medir || { cat medir.txt >&2; falla 'medir.sh no terminó bien'; }
diff <(sort esperado.txt) <(sort medidas.txt) || falla 'lo medido no es lo que dice la clase'
sed 's/^baja-kinit-nuevo: corta/baja-kinit-nuevo: sigue/' resuelta.txt > mala.txt
ver 'REVISAR baja-kinit-nuevo' python3 -B revisar.py mala.txt medidas.txt
ver 'corre' bash kdc.sh estado
bash kdc.sh apagar
echo 'La práctica salió como dice la clase.'
