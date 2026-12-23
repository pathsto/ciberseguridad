#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# muestra COMANDO...: lo corre, lo muestra y deja la salida en $tmp/salida.
muestra() {
    echo "\$ $*"
    "$@" > "$tmp/salida" 2>&1 || { cat "$tmp/salida"; falla "terminó mal: $*"; }
    cat "$tmp/salida"
}
# resultados: la columna PASA o NO PASA de la última salida, en un solo renglón.
resultados() { grep -oE '(NO )?PASA' "$tmp/salida" | sed 's/NO PASA/no/; s/PASA/sí/' | tr '\n' ' '; }
espera() { [[ "$(resultados)" == "$1 " ]] || falla "se esperaba $1"; }

uname -sm
python3 --version
cp ./*.py check.sh "$tmp"
cd "$tmp"

echo '== parte 1: los dos primeros casos del RFC 4231'
muestra python3 primer_mac.py
python3 - <<'PY'
from pathlib import Path
archivo = Path("primer_mac.py")
texto = archivo.read_text(encoding="utf-8")
marca = "    # Agregá acá el caso 2.\n"
assert texto.count(marca) == 1
archivo.write_text(texto.replace(marca, '''    (b"Jefe", b"what do ya want for nothing?",
     "5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843"),
'''), encoding="utf-8")
PY
muestra python3 primer_mac.py
[[ $(grep -c '^  coincide$' salida) == 2 ]] || falla 'no coinciden los dos casos'
sed 's/b"Hi There"/b"Hi there"/' primer_mac.py > cambiado.py
muestra python3 cambiado.py
[[ $(grep -c 'NO COINCIDE' salida) == 1 ]] || falla 'el mensaje cambiado tenía que dar otro MAC'

echo '== parte 3: cuatro avisos'
muestra python3 cuatro_avisos.py;            espera 'sí no no sí'
muestra python3 cuatro_avisos.py --hash;     espera 'sí sí no sí'
muestra python3 cuatro_avisos.py --acomodar; espera 'no no no no'
python3 - <<'PY'
from pathlib import Path
archivo = Path("cuatro_avisos.py")
texto = archivo.read_text(encoding="utf-8")
marca = "]\n\nfor nombre"
assert texto.count(marca) == 1
renglon = """casos.append(("5 otro orden", b'{"pan":"figaza","sucursal":"puerto","bandejas":4}', bueno))
con_numero = b'{"sucursal":"puerto","numero":101,"hora":1796893200,"pan":"figaza","bandejas":4}'
su_mac = calcular(CLAVE_COMUN, con_numero)
casos.append(("6 con numero", con_numero, su_mac))
casos.append(("7 otro numero", con_numero.replace(b"101", b"102"), su_mac))"""
archivo.write_text(texto.replace(marca, f"]\n{renglon}\n\nfor nombre"), encoding="utf-8")
PY
muestra python3 cuatro_avisos.py;            espera 'sí no no sí no sí no'

echo '== parte 4: quién pudo hacerlo'
muestra python3 quien_fue.py;                espera 'sí sí sí no sí no sí no'

echo '== parte 5: el receptor como se entrega'
if bash check.sh > salida; then cat salida; falla 'el receptor sin completar no puede pasar'; fi
cat salida
grep -qF 'Casos para revisar: 6 de 15' salida || falla 'cambió la cantidad de casos'

echo '== parte 5: receptores completos'
# armar PASOS: escribe receptor.py con ese texto en lugar de los pasos 2, 3 y 4.
cp receptor.py entregado.py
armar() {
    python3 - "$1" <<'PY'
import sys
from pathlib import Path
antes, resto = Path("entregado.py").read_text(encoding="utf-8").split("    # Paso 2.")
Path("receptor.py").write_text(antes + sys.argv[1] + "\n", encoding="utf-8")
PY
}
bueno() {
    armar "$2"
    bash check.sh > salida || { cat salida; falla "rechazó una versión buena: $1"; }
    grep -qF 'Todo coincide: 15 casos' salida || falla "sin el cierre: $1"
    echo "acepta   $1"
}
malo() {
    armar "$2"
    if bash check.sh > salida; then falla "aprobó una versión mala: $1"; fi
    echo "rechaza  $1 ($(grep -c '^REVISAR' salida))"
}
n='aviso["numero"]'
tarde='abs(ahora - aviso["hora"]) > 300'
bueno 'la de la solución' "    if $tarde:
        return \"fuera de hora\"
    if $n in aceptados:
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
cat salida
bueno 'primero el número y después la hora' "    if $n in aceptados:
        return \"repetido\"
    if $tarde:
        return \"fuera de hora\"
    aceptados.append($n)
    return \"acepta\""
bueno 'la diferencia sin abs, con dos comparaciones' "    demora = ahora - aviso[\"hora\"]
    if demora > 300 or demora < -300:
        return \"fuera de hora\"
    if $n not in aceptados:
        aceptados.append($n)
        return \"acepta\"
    return \"repetido\""
malo 'solo la hora' "    if $tarde:
        return \"fuera de hora\"
    return \"acepta\""
malo 'solo el número' "    if $n in aceptados:
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
malo 'no mira la hora adelantada' "    if ahora - aviso[\"hora\"] > 300:
        return \"fuera de hora\"
    if $n in aceptados:
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
malo 'rechaza a los 300 justos' "    if abs(ahora - aviso[\"hora\"]) >= 300:
        return \"fuera de hora\"
    if $n in aceptados:
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
malo 'anota antes de mirar la hora' "    if $n in aceptados:
        return \"repetido\"
    aceptados.append($n)
    if $tarde:
        return \"fuera de hora\"
    return \"acepta\""
malo 'reconoce los repetidos por el MAC' "    if $tarde:
        return \"fuera de hora\"
    if mac in aceptados:
        return \"repetido\"
    aceptados.append(mac)
    return \"acepta\""
malo 'pide un número mayor que el último' "    if $tarde:
        return \"fuera de hora\"
    if aceptados and $n <= max(aceptados):
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
malo 'recuerda solo el último' "    if $tarde:
        return \"fuera de hora\"
    if $n in aceptados[-1:]:
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
malo 'mira pero no anota' "    if $tarde:
        return \"fuera de hora\"
    if $n in aceptados:
        return \"repetido\"
    return \"acepta\""
malo 'rechaza todo' '    return "repetido"'
malo 'no devuelve nada' '    return None'
# Con el paso 1 borrado también tiene que avisar.
armar "    if $tarde:
        return \"fuera de hora\"
    if $n in aceptados:
        return \"repetido\"
    aceptados.append($n)
    return \"acepta\""
sed 's/return "mac"/pass/' receptor.py > sin_mac.py && mv sin_mac.py receptor.py
if bash check.sh > salida; then falla 'aprobó un receptor que no comprueba el MAC'; fi
echo "rechaza  no comprueba el MAC ($(grep -c '^REVISAR' salida))"
echo 'Todo bien.'
