#!/usr/bin/env bash
# Resuelve la práctica de punta a punta en una carpeta temporal y prueba el verificador con
# trabajos que valen y con trabajos que no. No lo abras antes de terminar.
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C.UTF-8
base=$(mktemp -d)
pid=''
limpiar() { [[ -z $pid ]] || kill "$pid" 2> /dev/null || true; rm -rf "$base"; }
trap limpiar EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
# mostrar COMANDO: lo escribe, lo corre y deja su código de salida en $salio.
mostrar() { echo "\$ $1"; salio=0; eval "$1" || salio=$?; }
# espera CODIGO TEXTO PARTE: qué tiene que contestar check.sh
espera() {
    local codigo=0 dicho
    dicho=$(bash check.sh "$3" 2>&1) || codigo=$?
    [[ $codigo == "$1" && $dicho == *"$2"* ]] || falla "esperaba $1 «$2» y salió $codigo «$dicho»"
    echo "comprobado: $dicho"
}

debian13=no
if grep -q '^VERSION_CODENAME=trixie$' /etc/os-release && command -v sqv > /dev/null; then debian13=si; fi
echo "== Sistema"
grep PRETTY_NAME /etc/os-release
echo "Debian 13 con sqv: $debian13"

if [[ $debian13 == no ]]; then
    # Fuera de Debian 13 la firma se prueba con una clave y un índice hechos para la ocasión.
    export GNUPGHOME="$base/gnupg"
    mkdir -m 700 "$GNUPGHOME"
    gpg --batch --quiet --passphrase '' --quick-gen-key 'prueba <prueba@example.org>' rsa3072 sign never
    gpg --batch --quiet --export > "$base/llavero.gpg"
    printf 'Origin: Prueba\nLabel: Debian\nSuite: stable\nSHA256:\n 00 1 main/Packages\n' > "$base/Release"
    gpg --batch --quiet --clearsign --output "$base/InRelease" "$base/Release"
    gpgconf --kill gpg-agent || true
    export LLAVERO="$base/llavero.gpg"
fi

export TRABAJO="$base/trabajo"
echo "== preparar.sh"
bash preparar.sh 8
mismo=$(cat "$TRABAJO/casos.txt")
echo "$mismo"
bash preparar.sh 9 > /dev/null 2>&1 && falla 'preparar.sh pisó una ronda'
TRABAJO="$base/otra" bash preparar.sh 8 > /dev/null
[[ $mismo == "$(cat "$base/otra/casos.txt")" ]] || falla 'la ronda 8 no es siempre igual'

# --- Parte 2
indice="$TRABAJO/indice"
espera 2 'Se copia al empezar' firma
rama=trixie
if [[ $debian13 == si ]]; then
    # La rama que ofrece la versión candidata de sudo, como la busca quien estudia.
    candidata() { awk '$1 == "Candidate:" {print $2}'; }
    rama_de() { # La versión, y la salida de apt-cache policy por la entrada
        awk -v v="$1" '$1 == "***" {esta = $2 == v; next} /^     [^ ]/ {esta = $1 == v; next}
            esta && match($0, /trixie[a-z-]*\//) {print substr($0, RSTART, RLENGTH - 1); exit}'
    }
    apt-cache policy sudo > "$base/policy"
    version=$(candidata < "$base/policy")
    rama=$(rama_de "$version" < "$base/policy")
    # Sin actualizar, con otra versión instalada, la rama y el paquete tienen que ser los mismos.
    for vieja in 1.9.16p2-3+deb13u5 1.9.16p2-3+deb13u8; do
        awk -v v="$vieja" '/^Package: /{es = $2 == "sudo"} es && /^Version: /{$0 = "Version: " v} {print}' \
            /var/lib/dpkg/status > "$base/status"
        apt-cache -o Dir::State::status="$base/status" policy sudo | tee "$base/policy"
        grep -q "Installed: $vieja\$" "$base/policy" || falla "no quedó simulada la $vieja"
        [[ $(candidata < "$base/policy") == "$version" ]] || falla "con la $vieja cambia la candidata"
        [[ $(rama_de "$version" < "$base/policy") == "$rama" ]] || falla "con la $vieja cambia la rama"
        apt-cache -o Dir::State::status="$base/status" show --no-all-versions sudo | grep -q "^Version: $version\$" ||
            falla "con la $vieja, apt-cache show no muestra la candidata"
    done
    echo "comprobado: la candidata es $version, de $rama, también sin actualizar"
    cp /var/lib/apt/lists/*_dists_"$rama"_InRelease "$indice/InRelease"
else
    cp "$base/InRelease" "$indice/InRelease"
fi
chmod u+w "$indice/InRelease"
espera 1 'todavía no está' firma
if [[ $debian13 == si ]]; then
    llavero=/usr/share/keyrings/debian-archive-keyring.gpg
    # En la salida, las rutas quedan como las ve quien estudia.
    raiz=$PWD
    cd "$base"
    echo "== SALIDAS A: la firma"
    mostrar 'apt-cache policy sudo'
    mostrar 'ls /var/lib/apt/lists/'
    mostrar 'head -n 12 trabajo/indice/InRelease'
    firmar() { mostrar "sqv --keyring $llavero --output trabajo/indice/$2 --cleartext trabajo/indice/$1; echo \"salida: \$?\""; }
    firmar InRelease firmado | tee "$base/r1"
    mostrar "sed 's/^Label: Debian/Label: Debiam/' trabajo/indice/InRelease > trabajo/indice/alterado"
    mostrar 'diff trabajo/indice/InRelease trabajo/indice/alterado'
    firmar alterado firmado-2 | tee "$base/r2"
    mostrar "{ echo 'Label: Otra cosa'; cat trabajo/indice/InRelease; } > trabajo/indice/agregado"
    firmar agregado firmado-3 | tee "$base/r3"
    mostrar 'ls -l trabajo/indice'
    mostrar 'head -n 3 trabajo/indice/firmado-3' || true
    mostrar "grep '^Label' trabajo/indice/firmado-2"
    mostrar "grep '^Label' trabajo/indice/firmado-3" | tee "$base/r4"
    [[ $(grep -c '^Label' "$base/r4") == 1 ]] || falla 'el Label de afuera llegó a la salida de sqv'
    grep -q 'salida: 0' "$base/r3" || falla 'un texto agregado afuera hace fallar la firma'
    [[ -s trabajo/indice/firmado-2 ]] || falla 'sqv ya no deja un archivo cuando la firma falla'
    grep -q 'salida: 0' "$base/r1" || falla 'el índice de Debian no verifica'
    grep -q 'salida: 0' "$base/r2" && falla 'la copia alterada verifica'
    echo "== SALIDAS B: la cadena de hashes"
    arq=$(dpkg --print-architecture)
    mostrar 'dpkg --print-architecture'
    lista=$(echo /var/lib/apt/lists/*_dists_"$rama"_main_binary-"$arq"_Packages)
    mostrar "sha256sum $lista"
    mostrar "grep ' main/binary-$arq/Packages\$' trabajo/indice/firmado"
    grep -q "$(sha256sum "$lista" | cut -d' ' -f1)" trabajo/indice/firmado || falla 'el hash de Packages no está en el índice'
    cp /paquete/sudo_*.deb .
    mostrar 'ls sudo_*.deb'
    mostrar 'sha256sum sudo_*.deb'
    mostrar "apt-cache show --no-all-versions sudo | grep -E '^(Version|Filename|SHA256):'"
    apt-cache show --no-all-versions sudo | grep -q "$(sha256sum sudo_*.deb | cut -d' ' -f1)" || falla 'el hash del paquete no coincide'
    grep -q "^SHA256: $(sha256sum sudo_*.deb | cut -d' ' -f1)\$" "$lista" || falla 'el paquete no está en la lista comprobada'
    echo "== SALIDAS C: la versión"
    mostrar "dpkg-query -W -f '\${Package} \${Version} | \${source:Package} \${source:Version}\\n' sudo login sqv"
    mostrar "dpkg --compare-versions \"\$(dpkg-query -W -f '\${source:Version}' sudo)\" ge 1.9.16p2-3+deb13u8; echo \"salida: \$?\""
    echo "== SALIDAS E: apt reemplaza coreutils y libc6 con sleep andando"
    mostrar 'cat /evidencia/antes.txt'
    mostrar 'cat /evidencia/despues.txt'
    [[ $(grep -c '(deleted)' /evidencia/antes.txt) == 0 ]] || falla 'había archivos borrados antes'
    grep -q 'sleep.*(deleted)' /evidencia/despues.txt || falla 'apt no dejó corriendo el programa anterior'
    grep -q 'libc.*(deleted)' /evidencia/despues.txt || falla 'apt no dejó en uso la biblioteca anterior'
    cd "$raiz"
else
    sed 's/^Label: Debian/Label: Debiam/' "$indice/InRelease" > "$indice/alterado"
fi
espera 0 'tu copia alterada no' firma

echo "== check.sh firma: qué acepta y qué no"
probar_copia() { # CODIGO TEXTO, y la copia por la entrada
    cat > "$indice/alterado"
    espera "$1" "$2" firma
}
sed 's/^Suite: stable/Suite: oldstable/' "$indice/InRelease" | probar_copia 0 'tu copia alterada no'
sed '/^Suite: /d' "$indice/InRelease" | probar_copia 0 'tu copia alterada no'
sed 's/$/\r/; s/^Label: Debian/Label: Debiam/' "$indice/InRelease" | probar_copia 0 'tu copia alterada no'
probar_copia 1 'todavía verifica' < "$indice/InRelease"
{ echo 'Label: Otra cosa'; cat "$indice/InRelease"; } > "$base/afuera"
probar_copia 1 'todavía verifica' < "$base/afuera"
probar_copia 1 'faltan las marcas' <<< 'Label: Debiam'
probar_copia 1 'faltan las marcas' < /dev/null
awk '/BEGIN PGP SIGNATURE/ {firma = 1} firma && /^[A-Za-z0-9+\/]{60}/ && !hecho {hecho = 1; next} {print}' \
    "$indice/InRelease" | probar_copia 1 'cambiaste el bloque'
LLAVERO=/no/existe espera 2 'no puedo leer las claves' firma

# --- Parte 4
echo "== check.sh versiones: 60 rondas"
espera 1 'falta escribir si o no en 1, 2, 3, 4, 5, 6, 7, 8' versiones
python3 -B - << 'P'
import collections, casos
vistas = collections.Counter()
for ronda in range(60):
    armados = casos.armar(ronda)
    assert len(armados) == 8 and len({uno["paquete"] for uno in armados}) == 8
    vistas[sum(casos.respuesta(uno) == "si" for uno in armados)] += 1
assert len(vistas) > 3, vistas
print("cuántos «si» hubo por ronda:", dict(sorted(vistas.items())))
P
contestar() { # RONDA ESTILO
    python3 -B - "$1" "$2" "$TRABAJO/respuestas.txt" << 'P'
import sys, casos
ronda, estilo, archivo = int(sys.argv[1]), sys.argv[2], sys.argv[3]
forma = {"comun": str, "tilde": lambda r: r.replace("si", "Sí"), "ingles": lambda r: {"si": "YES", "no": "No"}[r],
         "motivo": lambda r: f"{r}, por la fila de trixie", "alreves": lambda r: {"si": "no", "no": "si"}[r]}[estilo]
with open(archivo, "w", encoding="utf-8") as hoja:
    for uno in casos.armar(ronda):
        hoja.write(f"{uno['numero']} {uno['paquete']}: {forma(casos.respuesta(uno))}\n")
P
}
for estilo in comun tilde ingles motivo; do
    contestar 8 "$estilo"
    espera 0 'los ocho casos' versiones
done
echo "== Respuestas de la ronda 8"
contestar 8 comun
cat "$TRABAJO/respuestas.txt"
contestar 8 alreves
espera 1 'volvé a mirar 1, 2, 3, 4, 5, 6, 7, 8' versiones
contestar 8 comun
sed -i '3s/:.*/: quizás/' "$TRABAJO/respuestas.txt"
espera 1 'falta escribir si o no en 3' versiones
contestar 8 comun

# --- Parte 5
echo "== SALIDAS D: el proceso"
espera 1 'todavía no está' proceso
# Los comandos corren en la carpeta temporal, con las rutas de la consigna.
laboratorio=$PWD
revisar() { (cd "$laboratorio" && espera "$@"); }
cd "$base"
limpio() { sed "s#$base#/home/vos/09-que-version-corre#g"; }
mostrar 'cp /usr/bin/sleep trabajo/programa/balanza'
trabajo/programa/balanza 100000 &
pid=$!
sleep 0.5
echo "\$ trabajo/programa/balanza 100000 &   (pid=$pid)"
mostrar 'ls -l /proc/$pid/exe' | limpio
mostrar 'sha256sum /proc/$pid/exe trabajo/programa/balanza'
revisar 1 'sigue siendo la primera copia' proceso
nueva() {
    cp /usr/bin/sleep trabajo/programa/balanza.nueva
    echo "$1" >> trabajo/programa/balanza.nueva
}
nueva 'version 2'
mostrar 'mv trabajo/programa/balanza.nueva trabajo/programa/balanza'
mostrar 'ls -l /proc/$pid/exe' | limpio
mostrar 'sha256sum /proc/$pid/exe trabajo/programa/balanza'
ls -l "/proc/$pid/exe" | grep -q '(deleted)' || falla 'no aparece (deleted)'
[[ $(sha256sum < "/proc/$pid/exe") != "$(sha256sum < trabajo/programa/balanza)" ]] || falla 'los hashes son iguales'
revisar 1 'archivos viejos' proceso
echo '-- Escribir encima, en lugar de reemplazar:'
mostrar 'cp /usr/bin/sleep trabajo/programa/prueba; trabajo/programa/prueba 5 & sleep 0.5; cp /usr/bin/true trabajo/programa/prueba'
wait $! 2> /dev/null || true
rm -f trabajo/programa/prueba
reiniciar() {
    kill "$pid"
    wait "$pid" 2> /dev/null || true
    LD_LIBRARY_PATH=${1:-} trabajo/programa/balanza 100000 &
    pid=$!
    sleep 0.5
}
reiniciar
echo '-- Después de reiniciar:'
mostrar 'ls -l /proc/$pid/exe' | limpio
mostrar 'sha256sum /proc/$pid/exe trabajo/programa/balanza'
revisar 0 'usa los archivos que están ahora' proceso
# Otro proceso viejo al lado del nuevo no pasa.
mv trabajo/programa/balanza trabajo/programa/balanza.guardada
nueva 'version 3'; mv trabajo/programa/balanza.nueva trabajo/programa/balanza
revisar 1 'archivos viejos' proceso
reiniciar
echo '-- La biblioteca:'
mostrar "ldd /usr/bin/sleep | awk '/libc\\.so/ {print \$3}'"
cp "$(ldd /usr/bin/sleep | awk '/libc\.so/ {print $3}')" trabajo/programa/libc.so.6
reiniciar "$PWD/trabajo/programa"
mostrar 'grep -m1 "libc\.so" /proc/$pid/maps' | limpio
revisar 0 'usa los archivos que están ahora' proceso
cp trabajo/programa/libc.so.6 trabajo/programa/libc.nueva
mostrar 'mv trabajo/programa/libc.nueva trabajo/programa/libc.so.6'
mostrar 'ls -l /proc/$pid/exe' | limpio
mostrar 'grep -m1 "libc\.so" /proc/$pid/maps' | limpio
grep 'libc\.so' "/proc/$pid/maps" | grep -q '(deleted)' || falla 'la biblioteca vieja no aparece'
revisar 1 'una biblioteca' proceso
reiniciar "$PWD/trabajo/programa"
revisar 0 'usa los archivos que están ahora' proceso
cd "$laboratorio"
sed 's/^Label: Debian/Label: Debiam/' "$indice/InRelease" > "$indice/alterado"
echo "== check.sh, las tres partes"
bash check.sh
kill "$pid"; wait "$pid" 2> /dev/null || true; pid=''
espera 1 'no hay ninguna balanza' proceso
echo 'Todo bien.'
