#!/usr/bin/env bash
# Corre los controles de DESAFIOS.md sobre un desafío, como lo usa quien estudia.
# Uso: probar-desafio.sh <carpeta del desafío> <linux|docker> [semillas]
#
# Para cada semilla: misma semilla da la misma instancia, no hacer nada falla al
# menos una prueba por objetivo, la solución pasa, cada trampa falla y las
# respuestas de otra semilla fallan. Al final, semillas distintas dan .esperado
# distintos. Todo con un usuario común, sin red y con tiempo límite.
set -euo pipefail
export LC_ALL=C
raiz=$(cd "$(dirname "$0")/.." && pwd)
desafio=$(cd "$1" && pwd)
modo=$2
relativo=${desafio#"$raiz"/}
trabajo=$desafio/trabajo
limite=300
# Para correrlo también en macOS, fuera del CI.
command -v timeout >/dev/null 2>&1 || timeout() { shift; "$@"; }
command -v sha256sum >/dev/null 2>&1 || sha256sum() { shasum -a 256; }
modo_de() { stat -c %a "$1" 2>/dev/null || stat -f %Lp "$1"; }

falla() { echo "::error title=$relativo ($modo)::$*"; exit 1; }
paso() { echo "  bien  $*"; }

# Con root todo se puede leer y escribir: las pruebas de permisos no probarían nada.
[[ "$(id -u)" != 0 ]] || falla 'Corré esto con un usuario común, no con root.'
[[ ! -e $trabajo ]] || falla 'Ya hay un trabajo/: no tiene que estar en el repo.'
[[ -f $desafio/solucion/resolver.sh ]] || falla 'Falta solucion/resolver.sh.'
[[ -f $desafio/solucion/explicacion.md ]] || falla 'Falta solucion/explicacion.md.'
trampas=()
for t in "$desafio"/trampas/*.sh; do [[ -f $t ]] && trampas+=("${t#"$desafio"/}"); done
(( ${#trampas[@]} >= 2 )) || falla 'Hacen falta al menos dos trampas en trampas/.'

json=$desafio/desafio.json
ids=$(jq -r '.pruebas[].id' "$json" | sort)
nobjetivos=$(jq '.objetivos | length' "$json")
for (( o = 1; o <= nobjetivos; o++ )); do
    [[ $(jq --argjson o "$o" '[.pruebas[] | select(any(.objetivos[]; . == $o))] | length' "$json") -gt 0 ]] \
        || falla "El objetivo $o no tiene ninguna prueba en desafio.json."
done
n=${3:-$(jq '.semillas_ci' "$json")}
semillas=()
for (( i = 1; i < n; i++ )); do semillas+=("ci-$i"); done
# Las que alguna vez hicieron fallar un control se prueban siempre, sin repetir
# ninguna y aunque a la última línea le falte el salto.
regresion=$desafio/pruebas/semillas-de-regresion.txt
if [[ -f $regresion ]]; then
    while read -r s || [[ -n $s ]]; do
        [[ -z $s || $s == '#'* || " ${semillas[*]-} " == *" $s "* ]] || semillas+=("$s")
    done < "$regresion"
fi
# Una semilla que cambia en cada corrida, para encontrar casos que las fijas no cubren.
semillas+=("corrida-${GITHUB_RUN_ID:-$(od -An -N4 -tx4 /dev/urandom | tr -d ' \n')}")

desafiar() { timeout "$limite" bash "$raiz/desafiar.sh" "$@" "--$modo_desafiar"; }
case $modo in
    linux) modo_desafiar=local ;;
    docker) modo_desafiar=docker ;;
    *) falla "Modo desconocido: $modo" ;;
esac
# Corre un script del desafío sobre trabajo/ en el mismo entorno que las pruebas.
correr() {
    if [[ $modo == docker ]]; then
        local id imagen
        id=$(jq -r .id "$json"); imagen="pathsto-${id//\//-}"
        timeout "$limite" docker run --rm --network none --user "$(id -u):$(id -g)" \
            -v "$desafio:/d:ro" -v "$trabajo:/d/trabajo" -w /d "$imagen" bash "$1" trabajo
    else
        (cd "$desafio" && timeout "$limite" bash "$1" trabajo)
    fi
}
generar() { rm -rf "$trabajo"; desafiar "$relativo" --semilla "$1" --sin-terminal >/dev/null; }
verificar() { desafiar --verificar "$relativo" >/dev/null 2>&1; }
huellas() {
    (cd "$trabajo" && find . ! -name resultado.json | sort | while read -r f; do
        if [[ -L $f ]]; then echo "enlace $f"
        elif [[ -d $f ]]; then echo "dir $(modo_de "$f") $f"
        else echo "archivo $(modo_de "$f") $(sha256sum < "$f" | cut -d' ' -f1) $f"; fi
    done)
}
resultado() { jq -e "$1" "$trabajo/resultado.json" >/dev/null; }

esperados=$(mktemp -d)
trap 'rm -rf "$esperados" "$trabajo"' EXIT
anteriores=''
for s in "${semillas[@]}"; do
    echo "== semilla $s ($modo)"
    generar "$s"
    ajenos=$(find "$trabajo" ! -uid "$(id -u)")
    [[ -z $ajenos ]] || falla "En trabajo/ hay archivos de otro usuario: ${ajenos//$'\n'/, }"
    huellas > "$esperados/instancia"
    cp "$trabajo/.esperado" "$esperados/$s"
    echo "  huella de .esperado: $(sha256sum < "$trabajo/.esperado" | cut -d' ' -f1)"

    if verificar; then falla "Semilla $s: sin hacer nada pasan todas las pruebas."; fi
    [[ $(jq -r '.pruebas[].id' "$trabajo/resultado.json" | sort) == "$ids" ]] \
        || falla 'Las pruebas de resultado.json no son las de desafio.json.'
    for (( o = 1; o <= nobjetivos; o++ )); do
        fallidas=$(jq -r '[.pruebas[] | select(.paso == false) | .id]' "$trabajo/resultado.json")
        jq -e --argjson o "$o" --argjson f "$fallidas" \
            '[.pruebas[] | select(any(.objetivos[]; . == $o) and (.id as $i | any($f[]; . == $i)))] | length > 0' "$json" >/dev/null \
            || falla "Semilla $s: sin hacer nada no falla ninguna prueba del objetivo $o."
    done
    paso 'sin hacer nada falla al menos una prueba por objetivo'

    if [[ -n $anteriores ]]; then
        rm -rf "$trabajo/respuestas"; cp -R "$anteriores" "$trabajo/respuestas"
        if verificar; then falla "Semilla $s: pasan las respuestas de otra semilla."; fi
        paso 'las respuestas de otra semilla fallan'
    fi

    generar "$s"
    huellas | cmp -s - "$esperados/instancia" || falla "Semilla $s: dos instancias con la misma semilla son distintas."
    paso 'la misma semilla da la misma instancia'

    correr solucion/resolver.sh >/dev/null
    verificar || { cat "$trabajo/resultado.json"; falla "Semilla $s: la solución no pasa."; }
    resultado '.aprobado == true' || falla "Semilla $s: resultado.json no dice aprobado."
    paso 'la solución pasa'
    rm -rf "$esperados/respuestas"; cp -R "$trabajo/respuestas" "$esperados/respuestas"
    anteriores=$esperados/respuestas

    for t in "${trampas[@]}"; do
        generar "$s"
        correr "$t" >/dev/null
        if verificar; then falla "Semilla $s: la trampa $t pasa las pruebas."; fi
        paso "la trampa $t falla ($(jq -r '[.pruebas[] | select(.paso == false) | .id] | join(", ")' "$trabajo/resultado.json"))"
    done
done

# En Docker, la misma semilla tiene que dar las mismas respuestas que Bash local:
# el servidor regenera la instancia donde sea. Los .tar.gz pueden diferir en bytes
# según la versión de tar; su contenido no.
if [[ $modo == docker ]]; then
    s=${semillas[0]}
    rm -rf "$trabajo"
    timeout "$limite" bash "$raiz/desafiar.sh" "$relativo" --semilla "$s" --sin-terminal --local >/dev/null
    cmp -s "$trabajo/.esperado" "$esperados/$s" || falla "Semilla $s: Docker y Bash local dan respuestas distintas."
    huellas | grep -v '\.tar\.gz$' > "$esperados/local"
    generar "$s"
    huellas | grep -v '\.tar\.gz$' | cmp -s - "$esperados/local" || falla "Semilla $s: Docker y Bash local arman instancias distintas."
    echo "== Docker y Bash local dan la misma instancia"
fi

distintos=$(cd "$esperados" && for s in "${semillas[@]}"; do sha256sum < "$s"; done | sort -u | wc -l)
(( distintos == ${#semillas[@]} )) || falla 'Hay semillas distintas que dan el mismo .esperado.'
echo "== ${#semillas[@]} semillas dan respuestas distintas"
