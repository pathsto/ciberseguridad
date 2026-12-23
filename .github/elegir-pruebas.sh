#!/usr/bin/env bash
# Elige qué laboratorios o desafíos corre el CI y arma la matriz del workflow.
# Uso: elegir-pruebas.sh <labs|desafios>, desde la raíz del repo.
#
# En un pull request corren los que cambiaron; en cualquier otro caso, todos.
# Ante la duda también corren todos: si no se puede calcular la diferencia o si
# cambió algo que podría usar cualquiera (.github/, desafiar.sh, un archivo nuevo
# en la raíz).
#
# Hay laboratorios que leen textos de su clase. Por eso un cambio en una carpeta
# corre también los que la nombran en su código: el nombre va entero, sin armarlo
# por partes. Los .md no cuentan como código.
#
# Los nombres de archivo vienen del pull request: se tratan siempre como texto, y
# mostrar() evita que un nombre raro se lea como una orden de GitHub Actions o como Markdown.
set -euo pipefail
shopt -s nullglob

tipo=$1
case $tipo in
    labs) clave=lab; dockerfile=Dockerfile ;;
    desafios) clave=desafio; dockerfile=entorno/Dockerfile ;;
    *) echo "Tipo desconocido: $tipo" >&2; exit 2 ;;
esac

# Escribe un nombre ajeno en una sola línea. %q alcanza para «::orden::», que solo vale
# al principio; «##[orden]» vale en cualquier parte de la línea y se corta aparte.
mostrar() {
    local texto orden='##[' corte='# #['
    printf -v texto %q "$1"
    printf '%s' "${texto//"$orden"/$corte}"
}

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
: > "$tmp/nombres"

# Deja en $todo por qué corren todos, o vacío si corre solo lo que cambió, y en
# $tmp/nombres las carpetas y los archivos de tramos/ que cambiaron.
revisar_cambios() {
    todo=''
    if [[ ${GITHUB_EVENT_NAME:-} != pull_request ]]; then
        todo='no es un pull request'
        return
    fi
    # En un pull request, HEAD es la unión con la base: su primer padre es la base.
    # --no-renames muestra también la carpeta de la que salió un archivo movido.
    if ! git rev-parse -q --verify 'HEAD^2' >/dev/null \
        || ! git diff --name-only --no-renames -z 'HEAD^1' HEAD > "$tmp/cambios" \
        || [[ ! -s $tmp/cambios ]]; then
        todo='no se pudo calcular la diferencia con la base'
        return
    fi
    local archivo seccion resto
    while IFS= read -r -d '' archivo; do
        case $archivo in
            tramos/*/*)
                resto=${archivo#tramos/*/}
                seccion=${resto%%/*}
                resto=${resto#"$seccion"}
                resto=${resto#/}
                case $seccion in
                    clases | labs | desafios)
                        if [[ $resto == */* ]]; then
                            printf '%s\n' "${resto%%/*}" >> "$tmp/nombres"
                            continue
                        fi ;;
                    evaluacion | *.json | *.md)
                        printf '%s\n' "$seccion" >> "$tmp/nombres"
                        continue ;;
                esac ;;
            # Guías y datos del sitio: ningún laboratorio ni desafío los usa.
            README.md | CONTRIBUTING.md | COMO-ARMAR-UNA-CLASE.md | DESAFIOS.md | \
            INICIO.md | INICIO.en.md | LICENSE | camino.json | camino.en.json)
                continue ;;
        esac
        todo="cambió $(mostrar "$archivo")"
        return
    done < "$tmp/cambios"
}

le_toca() {
    [[ -z $todo ]] || return 0
    git --literal-pathspecs diff --quiet 'HEAD^1' HEAD -- "$1/" || return 0
    [[ -s $tmp/nombres ]] || return 1
    # 1 es «no lo nombra»; con cualquier otro resultado, corre.
    local estado=0
    grep -rqF --exclude='*.md' -f "$tmp/nombres" -- "$1" || estado=$?
    (( estado != 1 ))
}

revisar_cambios
pruebas='[]'
total=0
elegidos=0
for carpeta in tramos/*/"$tipo"/*/; do
    carpeta=${carpeta%/}
    if [[ $tipo == desafios && ! -f $carpeta/desafio.json ]]; then
        echo "::error::$(mostrar "$carpeta") no tiene desafio.json"
        exit 1
    fi
    total=$((total + 1))
    le_toca "$carpeta" || continue
    elegidos=$((elegidos + 1))
    modos=(linux)
    if [[ -f $carpeta/$dockerfile ]]; then modos+=(docker); fi
    printf '    %s (%s)\n' "$(mostrar "$carpeta")" "${modos[*]}" >> "$tmp/lista"
    for modo in "${modos[@]}"; do
        pruebas=$(jq -c --arg clave "$clave" --arg carpeta "$carpeta" --arg modo "$modo" \
            '. + [{($clave): $carpeta, modo: $modo}]' <<< "$pruebas")
    done
done

if [[ -n $todo ]]; then motivo="todo ($todo)"; else motivo='solo lo que cambió'; fi
{
    # Con cuatro espacios, Markdown lo muestra tal cual.
    printf '    Motivo: %s\n    Corren %s de %s en tramos/*/%s/\n' "$motivo" "$elegidos" "$total" "$tipo"
    if [[ -f $tmp/lista ]]; then cat "$tmp/lista"; fi
} | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
echo "pruebas=$pruebas" >> "${GITHUB_OUTPUT:-/dev/stdout}"
