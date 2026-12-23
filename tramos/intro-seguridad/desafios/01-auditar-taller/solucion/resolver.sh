#!/usr/bin/env bash
# Solución de referencia de «Auditar el servidor de un taller».
# Uso: bash resolver.sh [carpeta de la instancia]     (por omisión: ./trabajo)
#
# Resuelve cualquier instancia sin mirar .esperado: usa solo lo que tiene quien
# resuelve el desafío. Cada paso explica por qué se hace. Intentá el desafío
# antes de leer esto; el razonamiento completo está en explicacion.md.
set -euo pipefail
export LC_ALL=C
cd "${1:-trabajo}/servidor"

if command -v sha256sum >/dev/null 2>&1; then
    huella() { sha256sum | cut -d' ' -f1; }
else
    huella() { shasum -a 256 | cut -d' ' -f1; }
fi
modo() { local m; m=$(stat -c %a "$1" 2>/dev/null || stat -f %Lp "$1"); m=000$m; echo "${m: -3}"; }

# ---------------------------------------------------------------------------
# Objetivo 1. Encontrar el cambio no autorizado y restaurar la versión aprobada.
# ---------------------------------------------------------------------------
# aprobados.sha256 guarda el hash de cada archivo en el cierre. Un archivo cuyo
# hash actual no coincide cambió después del cierre, pero eso no alcanza para
# llamarlo «no autorizado»: el registro de cambios anota los cambios aplicados
# con autorización y el hash que dejaron. El cambio no autorizado es el que
# difiere de lo aprobado y además no coincide con ningún hash autorizado.
#
# Un pedido «rechazado» del registro no autoriza nada: si el archivo cambió igual,
# es justamente el cambio sin autorización.
autorizadas=$(awk -F, 'NR > 1 && $5 == "aplicado" { print $4 }' registro-de-cambios.csv)
alterado=''
while read -r aprobada ruta; do
    actual=$(huella < "$ruta")
    [[ $actual == "$aprobada" ]] && continue          # sigue como en el cierre
    grep -qx "$actual" <<< "$autorizadas" && continue  # cambió con autorización
    alterado=$ruta
done < aprobados.sha256
[[ -n $alterado ]] || { echo 'No encontré un cambio sin autorización.' >&2; exit 1; }
aprobada=$(awk -v r="$alterado" '$2 == r { print $1 }' aprobados.sha256)

# La versión aprobada sale de una copia. No sirve elegir por fecha: la más nueva
# puede no abrir y la más vieja puede tener una versión anterior. Se prueba cada
# copia y se usa la que tiene el archivo con el hash aprobado.
copia=''
for c in copias/*.tar.gz; do
    contenido_huella=$(tar -xOzf "$c" "$alterado" 2>/dev/null | huella) || continue
    if [[ $contenido_huella == "$aprobada" ]]; then copia=${c##*/}; break; fi
done
[[ -n $copia ]] || { echo 'Ninguna copia tiene la versión aprobada.' >&2; exit 1; }

# Se escribe sobre el archivo existente con una redirección: el contenido vuelve a
# ser el aprobado y el archivo conserva su dueño y sus permisos. Extraer la copia
# entera encima de datos/ también desharía los cambios autorizados.
tar -xOzf "copias/$copia" "$alterado" > "$alterado"

# ---------------------------------------------------------------------------
# Objetivo 2. Reducir el permiso excesivo sin cortar el trabajo de nadie.
# ---------------------------------------------------------------------------
# Un archivo interno (publico=no en duenos.csv) no debería dar permisos a «otros»:
# cualquier cuenta que no es su dueña ni está en su grupo. El que tiene permisos
# para otros es el expuesto.
expuesto=''
while IFS=, read -r ruta _ _ publico; do
    [[ $publico == no ]] || continue
    m=$(modo "$ruta")
    if (( ( 8#$m & 7 ) != 0 )); then expuesto=$ruta; fi
done < <(tail -n +2 duenos.csv)
[[ -n $expuesto ]] || { echo 'No encontré un archivo interno expuesto.' >&2; exit 1; }

# Se quitan solo los permisos de otros. Los del dueño y del grupo se dejan: según
# tareas.csv, alguien del grupo necesita leerlo (o escribirlo) para trabajar.
# chmod 600 cerraría la exposición, pero dejaría sin trabajo a esa cuenta.
chmod o-rwx "$expuesto"

# ---------------------------------------------------------------------------
# Objetivo 3. Identificar la llave maestra del mapa de recuperación.
# ---------------------------------------------------------------------------
# Cada fila de recuperacion.csv es una vía para recuperar un acceso y lista todo
# lo que esa vía necesita a la vez («y»). Las filas de un mismo acceso son
# alternativas («o»). Los accesos con via «-» no dependen de otro.
#
# Para cada acceso X se supone que se pierde y se propaga: un acceso queda sin
# salida cuando todas sus vías necesitan algo que ya se perdió. Se repite hasta
# que no cambie nada, porque perder uno puede dejar sin salida a otro que a su vez
# era la única vía de un tercero. La llave maestra es la que deja más accesos sin
# salida. Contar cuántas veces aparece un nombre no alcanza: una flecha con una
# alternativa independiente no deja a nadie sin salida.
llave=$(awk -F, '
    NR == 1 { next }
    { nodo[$1] = 1 }
    $2 != "-" { n = ++vias; via_de[n] = $1; via_req[n] = $3 }
    END {
        mejor = -1
        for (x in nodo) {
            split("", perdido); perdido[x] = 1
            do {
                cambio = 0
                for (y in nodo) {
                    if (y in perdido) continue
                    tiene = 0; salida = 0
                    for (v = 1; v <= vias; v++) {
                        if (via_de[v] != y) continue
                        tiene = 1; ok = 1
                        k = split(via_req[v], req, / y /)
                        for (i = 1; i <= k; i++) if (req[i] in perdido) ok = 0
                        if (ok) salida = 1
                    }
                    if (tiene && !salida) { perdido[y] = 1; cambio = 1 }
                }
            } while (cambio)
            total = -1; for (p in perdido) total++
            if (total > mejor) { mejor = total; llave = x }
        }
        print llave
    }' recuperacion.csv)

# ---------------------------------------------------------------------------
# Respuestas: lo que pide la consigna, con los nombres tal como aparecen.
# ---------------------------------------------------------------------------
printf 'archivo=%s\ncopia=%s\npermiso=%s\nllave=%s\n' \
    "${alterado##*/}" "$copia" "${expuesto##*/}" "$llave" > ../respuestas/hallazgos.txt
cat ../respuestas/hallazgos.txt
