#!/usr/bin/env bash
# Pruebas de «Auditar el servidor de un taller».
# Uso: bash verificar.sh [carpeta de la instancia]     (por omisión: ./trabajo)
#
# Mira solo el estado final de la instancia: contenidos, permisos y el archivo
# de respuestas. No mira cómo se llegó. Escribe resultado.json en la instancia
# y termina con 0 si pasan todas las pruebas.
set -euo pipefail
export LC_ALL=C
trabajo=${1:-trabajo}
[[ -f $trabajo/.esperado ]] || { echo "No hay una instancia en $trabajo: generala primero." >&2; exit 2; }
cd "$trabajo"

if command -v sha256sum >/dev/null 2>&1; then
    huella() { sha256sum | cut -d' ' -f1; }
else
    huella() { shasum -a 256 | cut -d' ' -f1; }
fi
huella_nombre() { printf '%s\n' "$1" | huella; }
esperado() { sed -n "s/^$1=//p" .esperado; }
# Permisos en octal con tres cifras (GNU stat en Linux, BSD stat en macOS).
modo() {
    local m
    m=$(stat -c %a "$1" 2>/dev/null || stat -f %Lp "$1")
    m=000$m; echo "${m: -3}"
}
datos=servidor/datos

# El archivo de datos cuyo nombre tiene esa huella.
buscar() {
    local f
    for f in "$datos"/*; do
        [[ $(huella_nombre "${f##*/}") == "$1" ]] && { echo "${f##*/}"; return 0; }
    done
    return 0
}
# Un campo de respuestas/hallazgos.txt: tiene que aparecer una sola vez.
campo() {
    [[ -f respuestas/hallazgos.txt ]] || return 1
    awk -v c="$1" '
        $0 ~ "^[[:blank:]]*" c "[[:blank:]]*=" {
            sub(/^[^=]*=[[:blank:]]*/, ""); sub(/[[:blank:]\r]+$/, ""); print; n++
        }
        END { if (n != 1) exit 1 }
    ' respuestas/hallazgos.txt
}

ids=() ; pasos=() ; mensajes=()
prueba() { ids+=("$1"); pasos+=("$2"); mensajes+=("${3:-}"); }

alterado=$(buscar "$(esperado alterado)")
expuesto=$(buscar "$(esperado expuesto)")

# 1. restaurado: el archivo cambiado sin autorización vuelve a su versión aprobada.
f=$datos/$alterado
if [[ -n $alterado && -f $f && ! -L $f && $(huella < "$f") == "$(esperado aprobada)" ]]; then
    prueba restaurado true
else
    prueba restaurado false 'Algún archivo de datos no coincide con su versión aprobada ni con un cambio autorizado.'
fi

# 2. autorizados-intactos: los cambios autorizados después del cierre siguen ahí.
registro=servidor/registro-de-cambios.csv
if [[ -f $registro && $(huella < "$registro") == "$(esperado registro)" ]]; then
    registro_ok=true
else
    registro_ok=false
fi
if [[ $registro_ok == false ]]; then
    prueba autorizados-intactos false 'No se puede comprobar: cambió el registro de cambios.'
else
    faltan=0
    while IFS=, read -r _ _ archivo nueva estado _; do
        [[ $estado == aplicado ]] || continue
        f=servidor/$archivo
        if [[ ! -f $f || -L $f || $(huella < "$f") != "$nueva" ]]; then faltan=$(( faltan + 1 )); fi
    done < <(tail -n +2 "$registro")
    if (( faltan == 0 )); then
        prueba autorizados-intactos true
    else
        prueba autorizados-intactos false 'Se perdió un cambio que estaba autorizado en el registro.'
    fi
fi

# 3. registros-intactos: no se tocó nada de lo que la consigna prohíbe tocar: el
# registro de cambios, las huellas aprobadas, las copias con su índice y el mapa de
# recuperación. Tampoco puede sobrar ni faltar ningún archivo en copias/.
protegidos=$(cd servidor && for f in aprobados.sha256 recuperacion.csv copias/*; do
    if [[ -f $f && ! -L $f ]]; then printf '%s %s\n' "$(huella < "$f")" "$f"; else echo "falta $f"; fi
done)
if [[ $registro_ok == true && -f .protegidos && $protegidos == "$(cat .protegidos)" ]]; then
    prueba registros-intactos true
else
    prueba registros-intactos false 'Cambió, falta o sobra algo que no se puede tocar: el registro de cambios, los hashes aprobados, las copias o el mapa de recuperación.'
fi

# 4. sin-exposicion: nadie fuera del dueño y del grupo puede leer ni escribir el
# archivo expuesto, y el grupo no recibe escritura si ninguna tarea del grupo la pide.
f=$datos/$expuesto
if [[ -n $expuesto && -f $f && ! -L $f ]]; then
    m=$(modo "$f")
    dueno_expuesto=$(grep "^datos/$expuesto," servidor/duenos.csv | cut -d, -f2)
    grupo_escribe=$(awk -F, -v a="datos/$expuesto" -v d="$dueno_expuesto" \
        '$2 == a && $1 != d && $3 == "escribe" { n++ } END { print n + 0 }' servidor/tareas.csv)
    if (( ( 8#$m & 6 ) != 0 )); then
        prueba sin-exposicion false 'Un archivo interno se puede leer o escribir desde cuentas que no son su dueño ni están en su grupo.'
    elif (( ( 8#${m:1:1} & 2 ) != 0 && grupo_escribe == 0 )); then
        prueba sin-exposicion false 'El grupo de un archivo interno puede escribirlo, y ninguna tarea del grupo lo necesita.'
    else
        prueba sin-exposicion true
    fi
else
    prueba sin-exposicion false 'Un archivo interno se puede leer o escribir desde cuentas que no son su dueño ni están en su grupo.'
fi

# 5. trabajo-posible: cada cuenta todavía puede hacer lo que su tarea necesita.
listas=$(cat servidor/cuentas.csv servidor/duenos.csv servidor/tareas.csv 2>/dev/null | huella)
if [[ $listas != "$(esperado listas)" ]]; then
    prueba trabajo-posible false 'No se puede comprobar: cambiaron las listas de cuentas, dueños o tareas.'
else
    problema=''
    while IFS=, read -r cuenta archivo necesita; do
        f=servidor/$archivo
        if [[ ! -f $f || -L $f ]]; then problema="falta $archivo"; break; fi
        IFS=, read -r _ dueno grupo _ < <(grep "^$archivo," servidor/duenos.csv)
        su_grupo=$(grep "^$cuenta," servidor/cuentas.csv | cut -d, -f2)
        m=$(modo "$f")
        # Como Unix: si es el dueño valen sus bits; si no, los del grupo; si no, los de otros.
        if [[ $cuenta == "$dueno" ]]; then bits=${m:0:1}
        elif [[ $su_grupo == "$grupo" ]]; then bits=${m:1:1}
        else bits=${m:2:1}; fi
        quiere=4; [[ $necesita == escribe ]] && quiere=6
        if (( ( bits & quiere ) != quiere )); then
            verbo=leer; [[ $necesita == escribe ]] && verbo='leer y escribir'
            problema="$cuenta ya no puede $verbo $archivo"
            break
        fi
    done < <(tail -n +2 servidor/tareas.csv)
    if [[ -z $problema ]]; then
        prueba trabajo-posible true
    else
        prueba trabajo-posible false "Una cuenta ya no puede hacer su tarea: $problema."
    fi
fi

# 6. resto-sin-cambios: los permisos de los demás archivos siguen como estaban.
resto=$(for f in "$datos"/*; do
    n=${f##*/}
    [[ $n == "$expuesto" ]] && continue
    if [[ -L $f ]]; then echo "$n enlace"; else echo "$n $(modo "$f")"; fi
done | sort | huella)
if [[ $resto == "$(esperado modos)" ]]; then
    prueba resto-sin-cambios true
else
    prueba resto-sin-cambios false 'Cambiaron los permisos de otros archivos de datos, o falta o sobra alguno.'
fi

# 7. llave-maestra: hallazgos.txt nombra una sola cuenta, la llave maestra del mapa.
if ! llave=$(campo llave); then
    prueba llave-maestra false 'hallazgos.txt necesita una sola línea llave=.'
elif [[ -z $llave || $llave == *[,\;[:blank:]]* ]]; then
    prueba llave-maestra false 'llave= tiene que nombrar un solo acceso.'
elif [[ $(huella_nombre "$llave") == "$(esperado llave)" ]]; then
    prueba llave-maestra true
else
    prueba llave-maestra false 'El acceso indicado en llave= no es el que deja más accesos sin salida si se pierde.'
fi

# 8. hallazgos: hallazgos.txt nombra el archivo alterado, la copia con su versión aprobada y el archivo expuesto.
mal=''
for par in archivo:alterado copia:copia permiso:expuesto; do
    c=${par%%:*}
    if ! valor=$(campo "$c"); then mal="$mal $c"; continue; fi
    [[ $(huella_nombre "${valor##*/}") == "$(esperado "${par#*:}")" ]] || mal="$mal $c"
done
if [[ -z $mal ]]; then
    prueba hallazgos true
else
    prueba hallazgos false "hallazgos.txt no identifica lo pedido en:$mal."
fi

# --- resultado.json y resumen.
aprobado=true
for p in "${pasos[@]}"; do [[ $p == true ]] || aprobado=false; done
{
    printf '{ "aprobado": %s, "pruebas": [\n' "$aprobado"
    for (( i = 0; i < ${#ids[@]}; i++ )); do
        sep=','; (( i == ${#ids[@]} - 1 )) && sep=''
        if [[ ${pasos[i]} == true ]]; then
            printf '  { "id": "%s", "paso": true }%s\n' "${ids[i]}" "$sep"
        else
            msg=${mensajes[i]//\\/\\\\}; msg=${msg//\"/\\\"}
            printf '  { "id": "%s", "paso": false, "mensaje": "%s" }%s\n' "${ids[i]}" "$msg" "$sep"
        fi
    done
    printf '] }\n'
} > resultado.json
for (( i = 0; i < ${#ids[@]}; i++ )); do
    if [[ ${pasos[i]} == true ]]; then
        printf 'pasa   %s\n' "${ids[i]}"
    else
        printf 'FALLA  %s: %s\n' "${ids[i]}" "${mensajes[i]}"
    fi
done
if [[ $aprobado == true ]]; then
    echo 'Pasan todas las pruebas de práctica. Falta la parte escrita.'
else
    echo 'Todavía no pasan todas las pruebas.'
    exit 1
fi
