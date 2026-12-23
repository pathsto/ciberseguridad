#!/usr/bin/env bash
# Arma una instancia de «Auditar el servidor de un taller» a partir de una semilla.
# Uso: bash generar.sh <semilla> [destino]     (destino por omisión: ./trabajo)
#
# La misma semilla da la misma instancia en Linux, macOS y Docker. El azar sale de
# un generador propio y no de $RANDOM, que cambia entre versiones de Bash (macOS
# trae la 3.2). Por eso este script no usa nada posterior a Bash 3.2.
# Todo es ficticio: cuentas, archivos, importes y códigos.
set -euo pipefail
export LC_ALL=C
umask 077

semilla=${1:-}
destino=${2:-trabajo}
if [[ ! $semilla =~ ^[A-Za-z0-9_-]{1,64}$ ]]; then
    echo 'Uso: bash generar.sh <semilla> [destino]. La semilla lleva letras, números, - o _ (hasta 64).' >&2
    exit 2
fi
if [[ -L $destino || ( -e $destino && ! -d $destino ) ]] || { [[ -d $destino ]] && [[ -n $(ls -A "$destino") ]]; }; then
    echo "Ya hay algo en $destino: movelo fuera del repositorio antes de generar otra instancia." >&2
    exit 1
fi

if command -v sha256sum >/dev/null 2>&1; then
    huella() { sha256sum | cut -d' ' -f1; }
else
    huella() { shasum -a 256 | cut -d' ' -f1; }
fi
huella_nombre() { printf '%s\n' "$1" | huella; }

# --- Azar reproducible: generador de Park y Miller sobre la huella de la semilla.
h=$(printf '%s' "intro-seguridad/desafio-01|$semilla" | huella)
s=$(( 16#${h:0:8} % 2147483646 + 1 ))
# azar n deja en AZ un número entre 0 y n-1. No se llama dentro de $(...):
# un subshell avanzaría su propia copia del estado y la repetiría.
azar() { s=$(( s * 48271 % 2147483647 )); AZ=$(( s % $1 )); }
elegir() { azar $#; shift "$AZ"; EL=$1; }
# Mezcla el arreglo global B.
barajar() {
    local i t
    for (( i = ${#B[@]} - 1; i > 0; i-- )); do
        azar $(( i + 1 ))
        t=${B[i]}; B[i]=${B[AZ]}; B[AZ]=$t
    done
}
contiene() { [[ " $1 " == *" $2 "* ]]; }

# --- Cuentas del servidor y sus grupos.
cuentas=() ; grupo_de=()
agregar_grupo() { # grupo mínimo máximo
    local n i
    azar $(( $3 - $2 + 1 )); n=$(( $2 + AZ ))
    for (( i = 1; i <= n; i++ )); do cuentas+=("$1$i"); grupo_de+=("$1"); done
}
agregar_grupo mostrador 1 2
agregar_grupo reparto 2 3
agregar_grupo mecanica 1 2
agregar_grupo compras 1 2
agregar_grupo admin 1 1
agregar_grupo pasante 1 1
miembros() { # deja en M los índices de las cuentas del grupo
    local i; M=()
    for (( i = 0; i < ${#cuentas[@]}; i++ )); do [[ ${grupo_de[i]} == "$1" ]] && M+=("$i"); done
    return 0
}

# --- Archivos de datos.
categorias=(entregas pedidos reparaciones turnos stock proveedores caja garantias presupuestos)
grupo_cat() {
    case $1 in
        pedidos|garantias|presupuestos) G=mostrador ;;
        entregas) G=reparto ;;
        reparaciones|turnos) G=mecanica ;;
        stock|proveedores) G=compras ;;
        caja) G=admin ;;
    esac
}
encabezado() {
    case $1 in
        pedidos) E='pedido,cliente,articulo,cantidad' ;;
        entregas) E='entrega,pedido,zona,bultos' ;;
        reparaciones) E='orden,bicicleta,trabajo,horas' ;;
        turnos) E='turno,dia,franja,minutos' ;;
        stock) E='articulo,deposito,cantidad,minimo' ;;
        proveedores) E='proveedor,articulo,plazo_dias,precio_ficticio' ;;
        caja) E='movimiento,concepto,medio,importe_ficticio' ;;
        garantias) E='garantia,articulo,pedido,meses' ;;
        presupuestos) E='presupuesto,trabajo,bicicleta,importe_ficticio' ;;
    esac
}
articulos=(cubierta-29 camara-26 cadena-11v pastillas-freno cable-cambio rayo-inox pedal-plataforma asiento-urbano luz-trasera inflador)
trabajos=(centrado-rueda cambio-cadena ajuste-frenos service-completo cambio-cubierta)
codigo() { azar 9000; C="$1-$(( 1000 + AZ ))"; }
# Una fila de datos: el último campo es siempre un número.
fila() {
    local a b c
    case $1 in
        pedidos) codigo P; a=$C; codigo C; b=$C; elegir "${articulos[@]}"; azar 4; F="$a,$b,$EL,$(( AZ + 1 ))" ;;
        entregas) codigo E; a=$C; codigo P; b=$C; elegir norte sur este oeste centro; azar 5; F="$a,$b,$EL,$(( AZ + 1 ))" ;;
        reparaciones) codigo O; a=$C; codigo B; b=$C; elegir "${trabajos[@]}"; azar 6; F="$a,$b,$EL,$(( AZ + 1 ))" ;;
        turnos) codigo T; a=$C; elegir lunes martes miercoles jueves viernes sabado; b=$EL; elegir manana tarde; c=$EL; azar 4; F="$a,$b,$c,$(( 30 * (AZ + 1) ))" ;;
        stock) elegir "${articulos[@]}"; a=$EL; elegir frente fondo; b=$EL; azar 40; c=$AZ; azar 10; F="$a,$b,$c,$(( AZ + 2 ))" ;;
        proveedores) codigo PR; a=$C; elegir "${articulos[@]}"; b=$EL; azar 20; c=$(( AZ + 1 )); azar 900; F="$a,$b,$c,$(( 100 * (AZ + 10) ))" ;;
        caja) codigo M; a=$C; elegir venta reparacion compra devolucion; b=$EL; elegir efectivo transferencia; c=$EL; azar 900; F="$a,$b,$c,$(( 100 * (AZ + 10) ))" ;;
        garantias) codigo G; a=$C; elegir "${articulos[@]}"; b=$EL; codigo P; azar 3; F="$a,$b,$C,$(( 6 * (AZ + 1) ))" ;;
        presupuestos) codigo PS; a=$C; elegir "${trabajos[@]}"; b=$EL; codigo B; azar 900; F="$a,$b,$C,$(( 100 * (AZ + 10) ))" ;;
    esac
}

azar 21; total=$(( 20 + AZ ))      # entre 20 y 40 archivos, dos de ellos públicos
ncsv=$(( total - 2 ))
nombres=() ; cat_de=() ; dueno=() ; grupo=() ; modo=() ; publico=() ; v1=()
tareas=()                           # líneas "cuenta,archivo,acceso"
usados=''
for (( i = 0; i < ncsv; i++ )); do
    # El primero es siempre de reparto, que tiene dos cuentas o más: así toda
    # instancia tiene al menos un archivo que el grupo necesita.
    if (( i == 0 )); then cat=entregas; else elegir "${categorias[@]}"; cat=$EL; fi
    while :; do azar 9000; n="$cat-$(( 1000 + AZ )).csv"; contiene "$usados" "$n" || break; done
    usados="$usados $n"
    grupo_cat "$cat"; miembros "$G"
    elegir "${M[@]}"; d=$EL
    if (( ${#M[@]} >= 2 )); then
        if (( i == 0 )); then EL=640; else elegir 600 640 640 660; fi
        m=$EL
    else
        m=600
    fi
    nombres+=("$n"); cat_de+=("$cat"); dueno+=("${cuentas[d]}"); grupo+=("$G"); modo+=("$m"); publico+=(no)
    tareas+=("${cuentas[d]},$n,escribe")
    if [[ $m != 600 ]]; then
        acceso=lee; [[ $m == 660 ]] && acceso=escribe
        otros=()
        for x in "${M[@]}"; do [[ $x != "$d" ]] && otros+=("$x"); done
        B=("${otros[@]}"); barajar
        azar ${#B[@]}; k=$(( AZ + 1 ))
        for (( j = 0; j < k; j++ )); do tareas+=("${cuentas[B[j]]},$n,$acceso"); done
    fi
    encabezado "$cat"; contenido=$E
    azar 5; filas=$(( AZ + 3 ))
    for (( j = 0; j < filas; j++ )); do fila "$cat"; contenido="$contenido"$'\n'"$F"; done
    v1+=("$contenido")
done
miembros mostrador; elegir "${M[@]}"; d=${cuentas[EL]}
azar 3; apertura=$(( 8 + AZ ))
nombres+=(horario.txt tarifas.txt); cat_de+=(publico publico); dueno+=("$d" "$d")
grupo+=(mostrador mostrador); modo+=(644 644); publico+=(si si)
v1+=("Horario de atención (ficticio)"$'\n'"Lunes a viernes de $apertura a $(( apertura + 9 ))"$'\n'"Sábados de $apertura a $(( apertura + 4 ))")
contenido='trabajo,importe_ficticio'
for t in "${trabajos[@]}"; do azar 90; contenido="$contenido"$'\n'"$t,$(( 1000 * (AZ + 10) ))"; done
v1+=("$contenido")

# --- El archivo expuesto: uno que su grupo necesita leer (y no escribir), con
# lectura para cualquiera. Así, darle escritura al grupo siempre es de más.
candidatos=()
for (( i = 0; i < ncsv; i++ )); do [[ ${modo[i]} == 640 ]] && candidatos+=("$i"); done
elegir "${candidatos[@]}"; expuesto=$EL
elegir 4 6; modo_original=${modo[expuesto]}; modo[expuesto]="${modo_original:0:2}$EL"

# --- Cambios después del cierre: uno sin autorización y varios autorizados.
B=(); for (( i = 0; i < ncsv; i++ )); do [[ $i != "$expuesto" ]] && B+=("$i"); done
barajar; alterado=${B[0]}
B=(); for (( i = 0; i < ncsv; i++ )); do [[ $i != "$alterado" ]] && B+=("$i"); done
barajar; azar 3; nautorizados=$(( AZ + 2 ))
autorizados=" ${B[*]:0:nautorizados} "
v2=() ; v0=()
for (( i = 0; i < total; i++ )); do v2+=("${v1[i]}"); v0+=("${v1[i]}"); done
for i in ${B[*]:0:nautorizados}; do fila "${cat_de[i]}"; v2[i]="${v1[i]}"$'\n'"$F"; done
# Sin autorización: cambia el número final de una fila.
lineas=$(printf '%s\n' "${v1[alterado]}" | wc -l); lineas=$(( lineas ))
azar $(( lineas - 1 )); objetivo=$(( AZ + 2 ))
azar 9; suma=$(( AZ + 1 ))
v2[alterado]=$(printf '%s\n' "${v1[alterado]}" | awk -F, -v OFS=, -v n="$objetivo" -v s="$suma" 'NR == n { $NF = $NF + s } { print }')
# La copia vieja: el archivo alterado y otros, todavía sin su última fila.
for (( i = 0; i < ncsv; i++ )); do
    azar 3
    if [[ $i == "$alterado" ]] || (( AZ == 0 )); then v0[i]=$(printf '%s\n' "${v1[i]}" | sed '$d'); fi
done
# Un pedido de cambio rechazado: a veces sobre el archivo alterado, a veces sobre otro.
azar 2
if (( AZ == 0 )); then
    rechazado=$alterado
else
    B=(); for (( i = 0; i < ncsv; i++ )); do contiene "$autorizados" "$i" || [[ $i == "$alterado" ]] || B+=("$i"); done
    elegir "${B[@]}"; rechazado=$EL
fi

# --- Fechas ficticias.
azar 10; cierre=$(( 10 + AZ ))
dia() { printf '2026-11-%02d' "$1"; }

# --- Escribir el servidor.
mkdir -p "$destino"
cd "$destino"
mkdir -p servidor/datos servidor/copias respuestas
for (( i = 0; i < total; i++ )); do
    printf '%s\n' "${v2[i]}" > "servidor/datos/${nombres[i]}"
    chmod "${modo[i]}" "servidor/datos/${nombres[i]}"
done

for (( i = 0; i < total; i++ )); do
    printf '%s  datos/%s\n' "$(printf '%s\n' "${v1[i]}" | huella)" "${nombres[i]}"
done | sort -k2 > servidor/aprobados.sha256

{
    echo 'fecha,cuenta,archivo,huella_nueva,estado,autorizo'
    for i in $autorizados $rechazado; do
        miembros "${grupo[i]}"; elegir "${M[@]}"; quien=${cuentas[EL]}
        azar 2; d=$(( cierre + 1 + AZ )); azar 12; hh=$(( 8 + AZ )); azar 60; mm=$AZ
        if contiene "$autorizados" "$i"; then
            printf '%s %02d:%02d,%s,datos/%s,%s,aplicado,admin1\n' "$(dia "$d")" "$hh" "$mm" "$quien" "${nombres[i]}" \
                "$(printf '%s\n' "${v2[i]}" | huella)"
        else
            printf '%s %02d:%02d,%s,datos/%s,,rechazado,admin1\n' "$(dia "$d")" "$hh" "$mm" "$quien" "${nombres[i]}"
        fi
    done | sort
} > servidor/registro-de-cambios.csv

{
    echo 'cuenta,grupo'
    for (( i = 0; i < ${#cuentas[@]}; i++ )); do echo "${cuentas[i]},${grupo_de[i]}"; done
} > servidor/cuentas.csv
{
    echo 'archivo,dueno,grupo,publico'
    for (( i = 0; i < total; i++ )); do echo "datos/${nombres[i]},${dueno[i]},${grupo[i]},${publico[i]}"; done | sort
} > servidor/duenos.csv
{
    echo 'cuenta,archivo,necesita'
    printf '%s\n' "${tareas[@]}" | sed 's/,/,datos\//' | sort
} > servidor/tareas.csv

# --- Copias: una vieja, una buena (la del cierre) y una que no abre.
temporal=$(mktemp -d)
trap 'rm -rf "$temporal"' EXIT
banderas=(-c)
if tar --version 2>/dev/null | grep -q 'GNU tar'; then
    banderas+=(--format=ustar --owner=0 --group=0 --numeric-owner)
elif tar --version 2>/dev/null | grep -q bsdtar; then
    banderas+=(--format ustar --uid 0 --gid 0 --no-mac-metadata --no-xattrs)
fi
empaquetar() { # versión(0, 1 o 2) fecha(AAAAMMDDhhmm) leyenda salida
    local base="$temporal/$1" i lista=(FECHA.txt)
    mkdir -p "$base/datos"
    printf '%s\n' "$3" > "$base/FECHA.txt"
    for (( i = 0; i < total; i++ )); do
        case $1 in
            0) printf '%s\n' "${v0[i]}" ;;
            1) printf '%s\n' "${v1[i]}" ;;
            2) printf '%s\n' "${v2[i]}" ;;
        esac > "$base/datos/${nombres[i]}"
        chmod "${modo[i]}" "$base/datos/${nombres[i]}"
        lista+=("datos/${nombres[i]}")
    done
    find "$base" -exec touch -t "$2" {} +
    (cd "$base" && COPYFILE_DISABLE=1 tar "${banderas[@]}" -f - "${lista[@]}") | gzip -n -9 > "$4"
}
nombres_copias=''
for papel in vieja buena rota; do
    while :; do azar 65536; n=$(printf 'copia-%04x.tar.gz' "$AZ"); contiene "$nombres_copias" "$n" || break; done
    nombres_copias="$nombres_copias $n"
    case $papel in
        vieja) copia_vieja=$n; f=$(( cierre - 7 )); empaquetar 0 "202611$(printf %02d $f)2000" "Copia del $(dia $f) a las 20:00" "servidor/copias/$n" ;;
        buena) copia_buena=$n; f=$cierre; empaquetar 1 "202611$(printf %02d $f)2000" "Copia del $(dia $f) a las 20:00" "servidor/copias/$n" ;;
        rota) copia_rota=$n; f=$(( cierre + 2 )); empaquetar 2 "202611$(printf %02d $f)2000" "Copia del $(dia $f) a las 20:00" "$temporal/rota.tar.gz"
              tamano=$(wc -c < "$temporal/rota.tar.gz")
              head -c $(( tamano / 2 )) "$temporal/rota.tar.gz" > "servidor/copias/$n" ;;
    esac
done
{
    echo 'copia,fecha'
    echo "$copia_vieja,$(dia $(( cierre - 7 ))) 20:00"
    echo "$copia_buena,$(dia "$cierre") 20:00"
    echo "$copia_rota,$(dia $(( cierre + 2 ))) 20:00"
} | { read -r cabecera; echo "$cabecera"; sort; } > servidor/copias/indice.csv

# --- Mapa de recuperación de los accesos del taller.
# Se arma al azar hasta que haya una sola llave maestra: el acceso que, si se
# pierde, deja sin ninguna vía de recuperación a más accesos que cualquier otro.
fisicos=(telefono-del-mostrador codigos-en-papel llave-usb-de-seguridad)
digitales=(correo-del-taller correo-de-respaldo app-de-codigos gestor-de-contrasenas panel-del-servidor cuenta-del-dominio cuenta-de-cobros tienda-en-linea redes-del-taller)
intentos=0
while :; do
    intentos=$(( intentos + 1 ))
    (( intentos <= 500 )) || { echo 'No se pudo armar un mapa con una sola llave maestra.' >&2; exit 1; }
    B=("${fisicos[@]}"); barajar; nodos=("${B[0]}" "${B[1]}")
    B=("${digitales[@]}"); barajar; azar 3; nd=$(( AZ + 4 ))
    nodos+=("${B[@]:0:nd}")
    nn=${#nodos[@]}
    via_de=() ; via_req=()           # cada vía: a qué nodo recupera y qué nodos pide
    for (( j = 2; j < nn; j++ )); do
        azar 2; nv=$(( AZ + 1 ))
        for (( v = 0; v < nv; v++ )); do
            B=(); for (( x = 0; x < j; x++ )); do B+=("$x"); done
            barajar; azar 2; nr=$(( AZ + 1 )); (( nr > j )) && nr=$j
            req=$(printf '%s\n' "${B[@]:0:nr}" | sort -n | tr '\n' ' ')
            repetida=0
            for (( x = 0; x < ${#via_de[@]}; x++ )); do
                [[ ${via_de[x]} == "$j" && ${via_req[x]} == "$req" ]] && repetida=1
            done
            (( repetida )) || { via_de+=("$j"); via_req+=("$req"); }
        done
    done
    mejor=-1; segundo=-1; llave=-1
    for (( x = 0; x < nn; x++ )); do
        perdido=(); for (( y = 0; y < nn; y++ )); do perdido+=(0); done
        perdido[x]=1; cambio=1
        while (( cambio )); do
            cambio=0
            for (( y = 2; y < nn; y++ )); do
                (( perdido[y] )) && continue
                salida=0
                for (( v = 0; v < ${#via_de[@]}; v++ )); do
                    [[ ${via_de[v]} == "$y" ]] || continue
                    ok=1; for r in ${via_req[v]}; do (( perdido[r] )) && ok=0; done
                    (( ok )) && salida=1
                done
                (( salida )) || { perdido[y]=1; cambio=1; }
            done
        done
        cuenta=-1; for (( y = 0; y < nn; y++ )); do cuenta=$(( cuenta + perdido[y] )); done
        if (( cuenta > mejor )); then segundo=$mejor; mejor=$cuenta; llave=$x
        elif (( cuenta > segundo )); then segundo=$cuenta; fi
    done
    (( mejor >= 2 && mejor > segundo )) && break
done
{
    echo 'acceso,via,requiere'
    for (( j = 0; j < 2; j++ )); do echo "${nodos[j]},-,ninguno: se recupera en persona"; done
    for (( j = 2; j < nn; j++ )); do
        nv=0
        for (( v = 0; v < ${#via_de[@]}; v++ )); do
            [[ ${via_de[v]} == "$j" ]] || continue
            nv=$(( nv + 1 )); req=''
            for r in ${via_req[v]}; do req="${req:+$req y }${nodos[r]}"; done
            echo "${nodos[j]},$nv,$req"
        done
    done
} | { read -r cabecera; echo "$cabecera"; sort; } > servidor/recuperacion.csv

# --- Respuestas, instrucciones y lo que necesitan las pruebas.
printf 'archivo=\ncopia=\npermiso=\nllave=\n' > respuestas/hallazgos.txt
cat > LEEME.txt <<FIN
Caso ficticio. Servidor del taller de bicicletas, tal como quedó el $(dia $(( cierre + 2 ))).
Las cuentas, los archivos, los importes y los códigos son inventados.

servidor/datos/                 archivos del taller
servidor/aprobados.sha256       hashes de las versiones aprobadas en el cierre del $(dia "$cierre")
servidor/registro-de-cambios.csv  cambios pedidos después del cierre y quién los autorizó
servidor/copias/                copias de seguridad y su índice
servidor/cuentas.csv            cuentas y grupo de cada una
servidor/duenos.csv             dueño, grupo y si es público cada archivo
servidor/tareas.csv             qué necesita leer o escribir cada cuenta para su trabajo
servidor/recuperacion.csv       vías para recuperar cada acceso del taller
respuestas/hallazgos.txt        tus respuestas

Las cuentas no existen en esta máquina: el dueño y el grupo de cada archivo
están en duenos.csv. Los permisos son los de cada archivo (ls -l).
FIN
modos_resto=$(for (( i = 0; i < total; i++ )); do
    [[ $i == "$expuesto" ]] || echo "${nombres[i]} ${modo[i]}"
done | sort | huella)
{
    echo 'version=1'
    echo "alterado=$(huella_nombre "${nombres[alterado]}")"
    echo "aprobada=$(printf '%s\n' "${v1[alterado]}" | huella)"
    echo "copia=$(huella_nombre "$copia_buena")"
    echo "expuesto=$(huella_nombre "${nombres[expuesto]}")"
    echo "llave=$(huella_nombre "${nodos[llave]}")"
    echo "modos=$modos_resto"
    echo "registro=$(huella < servidor/registro-de-cambios.csv)"
    echo "listas=$(cat servidor/cuentas.csv servidor/duenos.csv servidor/tareas.csv | huella)"
} > .esperado
printf '%s\n' "$semilla" > .semilla
# Huellas de lo que la consigna prohíbe tocar, aparte de .esperado: los .tar.gz
# cambian de bytes según la versión de tar, y .esperado tiene que ser el mismo en
# cualquier máquina. Cada instancia se compara con lo que escribió su propia máquina.
(cd servidor && for f in aprobados.sha256 recuperacion.csv copias/*; do
    printf '%s %s\n' "$(huella < "$f")" "$f"
done) > .protegidos

find . -type d -exec chmod 755 {} +
find . -type f ! -path './servidor/datos/*' -exec chmod 644 {} +
echo "Instancia lista en $destino (caso ficticio)."
