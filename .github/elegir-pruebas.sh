#!/usr/bin/env bash
# Elige qué laboratorios o desafíos corre el CI y arma las matrices del workflow.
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
# Un desafío dice en desafio.json cómo se valida. Si «validacion» falta o es «pruebas», entra
# en la matriz. Si es «agente», no tiene nada para correr: se controla su estructura y se
# nombra en el resumen. Otro valor falla, aunque el desafío no haya cambiado. Nunca se
# deduce por los archivos: a uno con pruebas al que le falta algo lo frenan sus controles.
#
# GitHub no arranca una matriz de más de 256 trabajos. Los laboratorios se reparten en dos: la
# salida «pruebas» lleva los primeros 256 y «pruebas_2», el resto, o [] si no hay. Los desafíos
# van en una sola. Si no entran, falla acá: para sumar lugar hace falta otra matriz en
# validacion.yml, y que «avisar» también dependa de ella.
#
# Los nombres de archivo y los textos vienen del pull request: se tratan siempre como texto, y
# mostrar() evita que un nombre raro se lea como una orden de GitHub Actions o como Markdown.
set -euo pipefail
shopt -s nullglob

tipo=$1
case $tipo in
    labs) clave=lab; dockerfile=Dockerfile; matrices=2 ;;
    desafios) clave=desafio; dockerfile=entorno/Dockerfile; matrices=1 ;;
    *) echo "Tipo desconocido: $tipo" >&2; exit 2 ;;
esac
por_matriz=256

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

# Dice cómo se valida un desafío: «pruebas», «agente», «ilegible» u «otro» y el valor.
# Se compara dentro de jq: Bash borraría un salto de línea al final o un carácter nulo.
validacion_de() {
    jq -rs '
        if length != 1 or (.[0] | type) != "object" then "ilegible"
        elif .[0] | has("validacion") | not then "pruebas"
        else .[0].validacion | if . == "pruebas" or . == "agente" then . else "otro " + tojson end
        end' "$1" 2>/dev/null || echo ilegible
}

problema() {
    echo "::error::$(mostrar "$1"): $2"
    fallas=$((fallas + 1))
}

legible() { jq -es 'length == 1 and (.[0] | type) == "object"' "$1" >/dev/null 2>&1; }

# Solo la estructura de un desafío de agente: qué archivos y campos van y cuáles no.
# El esquema completo y las huellas de las traducciones los mira el validador de la app.
controlar_agente() {
    local archivo campo
    for archivo in {consigna,validador,comparar}{,.en}.md desafio.en.json; do
        [[ -f $1/$archivo ]] || problema "$1" "falta $archivo"
    done
    for archivo in pruebas entorno solucion trampas rubrica{,.en}.md; do
        [[ ! -e $1/$archivo && ! -L $1/$archivo ]] || problema "$1" "sobra $archivo: es de los desafíos con pruebas"
    done
    for campo in red semillas_ci escrita pruebas; do
        if jq -e --arg campo "$campo" 'has($campo)' "$1/desafio.json" >/dev/null; then
            problema "$1" "sobra el campo $campo en desafio.json: es de los desafíos con pruebas"
        fi
    done
    if [[ -f $1/desafio.en.json ]] && ! legible "$1/desafio.en.json"; then
        problema "$1" 'desafio.en.json no se puede leer como un objeto JSON'
    fi
    # La autoevaluación es optativa, pero va en los dos idiomas.
    [[ -e $1/autoevaluacion.json || -e $1/autoevaluacion.en.json ]] || return 0
    for archivo in autoevaluacion{,.en}.json; do
        if [[ ! -f $1/$archivo ]]; then
            problema "$1" "falta $archivo"
        elif ! legible "$1/$archivo"; then
            problema "$1" "$archivo no se puede leer como un objeto JSON"
        elif ! jq -e --arg en "$archivo" '.preguntas | type == (if $en == "autoevaluacion.en.json" then "object" else "array" end) and length >= 1 and length <= 5' "$1/$archivo" >/dev/null 2>&1; then
            problema "$1" "$archivo tiene que traer de 1 a 5 preguntas"
        fi
    done
}

revisar_cambios
fallas=0
pruebas='[]'
total=0
elegidos=0
total_agente=0
elegidos_agente=0
for carpeta in tramos/*/"$tipo"/*/; do
    carpeta=${carpeta%/}
    if [[ $tipo == desafios ]]; then
        if [[ ! -f $carpeta/desafio.json ]]; then
            problema "$carpeta" 'falta desafio.json'
            continue
        fi
        validacion=$(validacion_de "$carpeta/desafio.json")
        case $validacion in
            pruebas | agente) ;;
            ilegible)
                problema "$carpeta" 'desafio.json no se puede leer como un objeto JSON'
                continue ;;
            *)
                problema "$carpeta" "validacion es $(mostrar "${validacion#otro }") en desafio.json, y solo puede ser «pruebas» o «agente»"
                continue ;;
        esac
        if [[ $validacion == agente ]]; then
            total_agente=$((total_agente + 1))
            le_toca "$carpeta" || continue
            elegidos_agente=$((elegidos_agente + 1))
            controlar_agente "$carpeta"
            printf '    %s\n' "$(mostrar "$carpeta")" >> "$tmp/lista_agente"
            continue
        fi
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
    if (( total_agente )); then
        printf '    Se validan con un agente y no corren: se controla la estructura de %s de %s\n' \
            "$elegidos_agente" "$total_agente"
        if [[ -f $tmp/lista_agente ]]; then cat "$tmp/lista_agente"; fi
    fi
} | tee -a "${GITHUB_STEP_SUMMARY:-/dev/null}"
if (( fallas )); then exit 1; fi

trabajos=$(jq length <<< "$pruebas")
lugar=$((matrices * por_matriz))
if (( trabajos > lugar )); then
    motivo="Son $trabajos trabajos de $tipo y entran $lugar ($matrices x $por_matriz, el máximo de GitHub por matriz). Hay que sumar una matriz: ver .github/elegir-pruebas.sh."
    echo "::error title=No entran en las matrices::$motivo"
    printf '\n**%s**\n' "$motivo" >> "${GITHUB_STEP_SUMMARY:-/dev/null}"
    exit 1
fi
{
    echo "pruebas=$(jq -c --argjson n "$por_matriz" '.[:$n]' <<< "$pruebas")"
    if (( matrices == 2 )); then
        echo "pruebas_2=$(jq -c --argjson n "$por_matriz" '.[$n:]' <<< "$pruebas")"
    fi
} >> "${GITHUB_OUTPUT:-/dev/stdout}"
