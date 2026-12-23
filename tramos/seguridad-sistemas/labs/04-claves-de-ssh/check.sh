#!/usr/bin/env bash
# Prueba cómo quedó tu servidor de práctica. No dice cómo corregirlo: dice qué revisar. No cambia nada.
# Uso: bash check.sh
source "$(dirname "$0")/comun.sh"
creado
corre || aviso 'El servidor está apagado. Corré: bash servidor.sh iniciar'
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
claves=$servidor/authorized_keys
printf '[127.0.0.1]:%s %s\n' "$(puerto)" "$(cat "$servidor/clave_host.pub")" > "$tmp/conocidos"

fallas=0 total=0
bien() { total=$((total + 1)); echo "bien     $1"; }
revisar() { total=$((total + 1)); fallas=$((fallas + 1)); echo "REVISAR  $1. $2"; }

# entrar CLAVE OPCIONES...: un cliente que no pregunta nada y que no usa tu configuración.
entrar() {
    local clave=$1
    shift
    timeout 15 ssh -F /dev/null -p "$(puerto)" -i "$clave" -o IdentitiesOnly=yes -o IdentityAgent=none -o BatchMode=yes \
        -o UserKnownHostsFile="$tmp/conocidos" -o GlobalKnownHostsFile=/dev/null "$@" < /dev/null 2> "$tmp/error"
}
huella() { ssh-keygen -lf "$1" 2> /dev/null | cut -d' ' -f2; }
autorizada() { [[ -n $1 ]] && ssh-keygen -lf "$claves" 2> /dev/null | grep -qF " $1 "; }

# 1. ¿Qué métodos ofrece el servidor a quien todavía no mostró nada?
entrar /dev/null -o PreferredAuthentications=none 127.0.0.1 true > /dev/null || true
metodos=$(tr -d '\r' < "$tmp/error" | sed -n 's/.*Permission denied (\(.*\))\.$/\1/p')
if [[ $metodos == publickey ]]; then bien 'solo se entra con clave'
else revisar 'solo se entra con clave' "El servidor ofrece: ${metodos:-nada que se entienda}"; fi

# 2. La clave de la persona. Tiene frase, así que acá no se puede usar: se miran los archivos.
n='la clave de renata'
if [[ ! -f $trabajo/renata || ! -f $trabajo/renata.pub ]]; then revisar "$n" 'No está en trabajo/renata'
elif [[ $(ssh-keygen -lf "$trabajo/renata.pub") != "384 "*"(ECDSA)" ]]; then revisar "$n" 'No es ECDSA P-384'
elif ssh-keygen -y -P '' -f "$trabajo/renata" > /dev/null 2>&1; then revisar "$n" 'No tiene frase'
elif ! autorizada "$(huella "$trabajo/renata.pub")"; then revisar "$n" 'No está en authorized_keys'
else bien "$n"; fi

# 3. Las tablets.
perdida=$(tail -n 1 "$trabajo/perdida.txt")
for t in a b; do
    if [[ $(huella "$trabajo/tablet-$t.pub") == "$perdida" ]]; then mala=$trabajo/tablet-$t; else buena=$trabajo/tablet-$t; fi
done
if entrar "$mala" 127.0.0.1 true; then revisar 'la tablet perdida no entra' 'Entró'
else bien 'la tablet perdida no entra'; fi
if [[ $(entrar "$buena" 127.0.0.1 echo adentro) == adentro ]]; then bien 'la otra tablet sigue entrando'
else revisar 'la otra tablet sigue entrando' 'No entró, o no pudo correr un comando'; fi

# 4. El cartel.
if [[ ! -f $trabajo/cartel ]]; then
    revisar 'el cartel' 'No está la clave en trabajo/cartel'
else
    marca=marca-$RANDOM$RANDOM
    dijo=$(entrar "$trabajo/cartel" 127.0.0.1 "echo $marca") || true
    if [[ $dijo == *"$marca"* ]]; then revisar 'el cartel solo consulta el nivel' 'Corrió otro comando'
    elif [[ $dijo != "$(bash nivel.sh)" ]]; then revisar 'el cartel solo consulta el nivel' 'No recibió el nivel'
    else bien 'el cartel solo consulta el nivel'; fi

    # Con -tt se pide una terminal, y con -W, pasar por el servidor hacia otro puerto.
    # Lo que no se ve desde afuera (agente, X11 y ~/.ssh/rc) se mira en el renglón, sin lo que va entre comillas.
    suya=$(huella "$trabajo/cartel.pub")
    renglon=
    while IFS= read -r r; do
        if [[ -n $r && $r != '#'* && $(ssh-keygen -lf - 2> /dev/null <<< "$r") == *" $suya "* ]]; then renglon=$r; break; fi
    done < "$claves"
    opciones=,$(sed -E 's/\\"//g; s/"[^"]*"//g; s/(^|[[:space:]])ecdsa-.*//' <<< "$renglon" | tr '[:upper:]' '[:lower:]'),
    entrar "$trabajo/cartel" -tt 127.0.0.1 > /dev/null || true
    cp "$tmp/error" "$tmp/terminal"
    entrar "$trabajo/cartel" -W "127.0.0.1:$(puerto)" 127.0.0.1 > /dev/null || true
    sueltas=
    if [[ $opciones == *,restrict,* ]]; then
        for o in agent-forwarding x11-forwarding user-rc; do [[ $opciones != *,"$o",* ]] || sueltas="$sueltas $o"; done
    else
        for o in agent-forwarding x11-forwarding user-rc; do [[ $opciones == *,"no-$o",* ]] || sueltas="$sueltas $o"; done
    fi
    n='el cartel no tiene terminal ni reenvíos'
    if ! grep -q 'PTY allocation request failed' "$tmp/terminal"; then revisar "$n" 'Consiguió una terminal'
    elif ! grep -q 'administratively prohibited' "$tmp/error"; then revisar "$n" 'Pudo pasar hacia otro puerto'
    elif [[ -n $sueltas ]]; then revisar "$n" "Le queda permitido:$sueltas"
    else bien "$n"; fi

    # Si hay más de una fecha, sshd usa la que vence antes.
    n='el cartel vence dentro de 31 días como mucho'
    vence=
    while IFS= read -r f; do
        [[ $f =~ ^([0-9]{8})([0-9]{4})?([0-9]{2})?(Z?)$ ]] || continue
        hora=${BASH_REMATCH[2]:-0000}
        s=$(date ${BASH_REMATCH[4]:+-u} -d "${BASH_REMATCH[1]} ${hora:0:2}:${hora:2}:${BASH_REMATCH[3]:-00}" +%s 2> /dev/null) || continue
        if [[ -z $vence ]] || ((s < vence)); then vence=$s; fi
    done < <(grep -oiE 'expiry-time="[^"]*"' <<< "$renglon" | cut -d'"' -f2)
    ahora=$(date +%s)
    if [[ -z $vence ]]; then revisar "$n" 'No encuentro la fecha en su renglón'
    elif ((vence <= ahora)); then revisar "$n" 'La fecha ya pasó'
    elif ((vence > ahora + 31 * 86400)); then revisar "$n" 'La fecha es más lejana'
    else bien "$n"; fi
fi

# 5. Una vuelta atrás olvidada desharía el cambio dentro de un rato.
if [[ -s $servidor/copia/pid ]] && kill -0 "$(cat "$servidor/copia/pid")" 2> /dev/null; then
    revisar 'no queda una vuelta atrás pendiente' 'La configuración anterior va a volver sola'
else bien 'no queda una vuelta atrás pendiente'; fi

if [[ $fallas != 0 ]]; then
    echo "Puntos para revisar: $fallas de $total"
    exit 1
fi
echo "Todo coincide: $total puntos"
