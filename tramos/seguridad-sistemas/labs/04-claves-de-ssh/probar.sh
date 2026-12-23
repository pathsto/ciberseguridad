#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Usa la carpeta trabajo/, porque sshd rechaza claves guardadas en /tmp. La borra al salir. No necesita sudo.
source "$(dirname "$0")/comun.sh"
[[ ! -e $servidor ]] || aviso 'Ya hay algo en trabajo/: no lo toco.'
propia=; [[ -d $trabajo ]] || propia=si
tmp=$(mktemp -d)
limpiar() {
    if corre; then kill "$(cat "$servidor/sshd.pid")" || true; fi
    [[ -z ${abierta:-} ]] || kill "$abierta" 2> /dev/null || true
    [[ ! -d $trabajo ]] || find "$trabajo" -mindepth 1 -delete
    [[ -z $propia ]] || rm -rf "$trabajo"
    rm -rf "$tmp"
}
trap limpiar EXIT
falla() {
    echo "FALLA: $*" >&2
    if [[ -f $servidor/registro.txt ]]; then tail -n 60 "$servidor/registro.txt" >&2; fi
    exit 1
}
# mostrar CÓDIGO TEXTO COMANDO...: el comando termina con ese código (x: cualquiera menos 0) y dice ese texto.
mostrar() {
    local codigo=$1 texto=$2 dio=0
    shift 2
    echo "\$ $*"
    timeout 30 "$@" > "$tmp/salida" 2>&1 < /dev/null || dio=$?
    tr -d '\r' < "$tmp/salida"
    echo "[código de salida: $dio]"
    if [[ $codigo == x ]]; then [[ $dio != 0 ]] || falla 'tenía que fallar'; else [[ $dio == "$codigo" ]] || falla "se esperaba $codigo"; fi
    grep -qE -- "$texto" "$tmp/salida" || falla "no dijo: $texto"
}
no_dice() { ! grep -qE -- "$1" "$tmp/salida" || falla "no tenía que decir: $1"; }
S=trabajo/servidor
con=(ssh -F trabajo/cliente.conf)

# Lo que escribiría la persona: responde a cada pregunta de ssh y la anota.
cat > "$tmp/responder" <<'R'
#!/usr/bin/env bash
echo "$1" >> "$PREGUNTAS"
case $1 in *fingerprint*) echo "$HUELLA" ;; *passphrase*) echo "$FRASE" ;; *) echo nada ;; esac
R
chmod +x "$tmp/responder"
export SSH_ASKPASS=$tmp/responder SSH_ASKPASS_REQUIRE=force PREGUNTAS=$tmp/preguntas FRASE='siete garzas cruzan la compuerta' HUELLA=no
preguntas() { echo '-- lo que preguntó ssh:'; cat "$PREGUNTAS"; : > "$PREGUNTAS"; }

echo '== parte 1'
ssh -V
bash crear.sh
cat $S/sshd_config
echo '-- 10-instalacion.conf'
cat $S/sshd_config.d/10-instalacion.conf
echo '-- authorized_keys'
cat $S/authorized_keys
if bash crear.sh; then falla 'crear.sh pisó lo que había'; fi
mostrar 0 '384 SHA256:.*ECDSA' ssh-keygen -lf $S/clave_host.pub
ssh-keygen -q -t ecdsa -b 384 -N "$FRASE" -C renata -f trabajo/renata
cat trabajo/renata.pub >> $S/authorized_keys
ls -l trabajo
[[ $(stat -c %a trabajo/renata) == 600 ]] || falla 'la clave privada se puede leer'
: > "$PREGUNTAS"
echo '-- con otra huella, no sigue'
HUELLA=SHA256:0000000000000000000000000000000000000000000 timeout 5 "${con[@]}" -i trabajo/renata esclusa true > "$tmp/salida" 2>&1 && falla 'aceptó otra huella'
cat "$tmp/salida"; sort -u "$PREGUNTAS"; : > "$PREGUNTAS"
[[ ! -s trabajo/known_hosts ]] || falla 'guardó el servidor sin confirmarlo'
echo '-- con la huella del servidor'
HUELLA=$(ssh-keygen -lf $S/clave_host.pub | cut -d' ' -f2)
export HUELLA
mostrar 0 'adentro' "${con[@]}" -i trabajo/renata esclusa 'echo adentro; echo $SSH_CONNECTION'
preguntas
echo "afuera de la sesión: [${SSH_CONNECTION:-}]"
mostrar 0 'kex: algorithm: (mlkem768x25519-sha256|sntrup761x25519-sha512)' "${con[@]}" -v -i trabajo/renata esclusa true
grep -E 'kex: |Server host key' "$tmp/salida"
grep -q 'host key algorithm: ecdsa-sha2-nistp384' "$tmp/salida" || falla 'la clave del servidor no es P-384'
preguntas
echo '-- firmas que conoce este ssh'
ssh -Q key-sig | tr '\n' ' '; echo
grep 'Accepted' $S/registro.txt

echo '== parte 3'
ssh-keygen -q -t ecdsa -b 384 -N '' -C cartel -f trabajo/cartel
cartel=("${con[@]}" -i trabajo/cartel)
cp $S/authorized_keys "$tmp/base"
clave=$(cat trabajo/cartel.pub)
# renglon OPCIONES: deja al cartel con esas opciones.
renglon() { { cat "$tmp/base"; echo "${1:+$1 }$clave"; } > $S/authorized_keys; }
solo=("${con[@]}" -o BatchMode=yes -i trabajo/cartel esclusa)
paso=(-W "127.0.0.1:$(puerto)" esclusa)
renglon ''
echo '-- sin límites'
mostrar 0 'hola' "${cartel[@]}" esclusa 'echo hola'
mostrar 0 'SSH-2.0-OpenSSH' "${cartel[@]}" "${paso[@]}"
mandato="command=\"bash $aca/nivel.sh\""
renglon "$mandato"
echo '-- con command'
tail -n 1 $S/authorized_keys
mostrar 0 'Nivel del canal' "${cartel[@]}" esclusa
mostrar 0 'Nivel del canal' "${cartel[@]}" esclusa 'echo hola'
no_dice hola
mostrar 0 'SSH-2.0-OpenSSH' "${cartel[@]}" "${paso[@]}"
mostrar 0 'Nivel del canal' "${cartel[@]}" -tt esclusa
no_dice 'PTY allocation'
renglon restrict
echo '-- con restrict solo'
mostrar 0 'hola' "${cartel[@]}" esclusa 'echo hola'
mostrar x 'administratively prohibited' "${cartel[@]}" "${paso[@]}"
renglon "restrict,$mandato"
echo '-- con las dos'
mostrar 0 'Nivel del canal' "${cartel[@]}" esclusa 'echo hola'
no_dice hola
mostrar x 'administratively prohibited' "${cartel[@]}" "${paso[@]}"
mostrar 255 'PTY allocation request failed' "${cartel[@]}" -tt esclusa
no_dice 'Nivel del canal'
echo '-- lo mismo desde una terminal: script crea una'
mostrar 255 'PTY allocation request failed' script -qec "${cartel[*]} -t esclusa" /dev/null
no_dice 'Nivel del canal'
mostrar 0 'PTY allocation request failed' script -qec "${cartel[*]} esclusa" /dev/null
grep -q 'Nivel del canal' "$tmp/salida" || falla 'sin -t tenía que mostrar el nivel'
echo '-- vencida ayer'
renglon "restrict,$mandato,expiry-time=\"$(date -d yesterday +%Y%m%d)\""
mostrar 255 'Permission denied' "${solo[@]}"
grep expired $S/registro.txt | tail -n 1 | grep . || falla 'el registro no dice que venció'
echo '-- vence dentro de 30 días'
dentro=$(date -d '+30 days' +%Y%m%d)
renglon "restrict,$mandato,expiry-time=\"$dentro\""
mostrar 0 'Nivel del canal' "${cartel[@]}" esclusa
echo '-- la fecha se cumple con la sesión abierta'
renglon "restrict,command=\"bash -c 'for i in 1 2 3 4 5 6 7 8 9 10; do echo sigo; sleep 1; done'\",expiry-time=\"$(date -d '+5 seconds' +%Y%m%d%H%M%S)\""
"${cartel[@]}" esclusa > "$tmp/larga" 2>&1 < /dev/null &
larga=$!
sleep 7
mostrar 255 'Permission denied' "${solo[@]}"
wait "$larga" || falla 'la sesión se cortó al vencer la clave'
[[ $(grep -c sigo "$tmp/larga") == 10 ]] || falla 'la sesión no terminó'
echo 'La sesión que estaba abierta terminó sola, con sus 10 renglones.'
echo '-- con una opción mal escrita'
renglon "restric,$mandato"
mostrar 255 'Permission denied' "${solo[@]}"
grep 'bad key options' $S/registro.txt | tail -n 1 | grep . || falla 'el registro no dice que la opción está mal'
renglon "restrict,$mandato,expiry-time=\"$dentro\""

echo '== parte 4'
sola=("${con[@]}" -o PreferredAuthentications=password -o PubkeyAuthentication=no -o NumberOfPasswordPrompts=1 esclusa)
valen() { "$sshd" -T -f "$aca/$S/sshd_config" | grep -E '^(pubkey|password|kbdinteractive)authentication '; }
# Anota y sigue, para ver todas las fallas del verificador en una sola corrida.
malas=0
mal() { echo "FALLA: $*" >&2; malas=$((malas + 1)); }
revisar() {
    local dio=0
    echo "-- check.sh: $2"
    bash check.sh > "$tmp/salida" 2>&1 || dio=$?
    cat "$tmp/salida"
    if [[ $1 == 0 ]]; then [[ $dio == 0 ]] && grep -q '^Todo coincide: 8 puntos$' "$tmp/salida" || mal "$2: tenía que pasar"
    else [[ $dio == 1 && $(grep -c '^REVISAR' "$tmp/salida") == "$1" ]] || mal "$2: se esperaban $1 puntos"; fi
}
: > "$PREGUNTAS"
mostrar 255 'Permission denied \(publickey,password,keyboard-interactive\)' "${sola[@]}"
preguntas
valen
revisar 2 'antes de cerrar la contraseña y de retirar la tablet'
echo '-- la sesión abierta'
"${con[@]}" -i trabajo/renata esclusa 'while sleep 1; do date +%s > '"$aca"'/trabajo/viva.txt; done' > /dev/null 2>&1 &
abierta=$!
sleep 3
[[ -s trabajo/viva.txt ]] || falla 'no abrió la sesión'
viva() { local antes; antes=$(cat trabajo/viva.txt); sleep 3; [[ $(cat trabajo/viva.txt) != "$antes" ]] || falla "la sesión abierta se cortó: $1"; echo "La sesión abierta sigue: $1"; }
bash vuelta.sh 0.1
if bash vuelta.sh 5; then falla 'preparó dos vueltas atrás'; fi
sed -i 's/^PasswordAuthentication yes/PasswordAuthentication no/' $S/sshd_config
bash servidor.sh recargar
valen
[[ $(valen) == *'passwordauthentication yes'* ]] || falla 'el otro archivo tenía que ganar'
revisar 3 'cambió un solo archivo, y la vuelta atrás está pendiente'
viva 'después de recargar'
for _ in {1..80}; do [[ -d $S/copia ]] || break; sleep 0.25; done
sleep 1
grep -q '^PasswordAuthentication yes' $S/sshd_config || falla 'no volvió sola'
cat $S/vuelta.txt
bash vuelta.sh 5
sed -i 's/^PasswordAuthentication yes/PasswordAuthentication no/' $S/sshd_config $S/sshd_config.d/10-instalacion.conf
echo '-- sshd -T antes de recargar: lee los archivos, y el servidor todavía usa lo anterior'
[[ $(valen) == *'passwordauthentication no'* ]] || falla 'sshd -T no leyó los archivos'
mostrar 255 'Permission denied \(publickey,password,keyboard-interactive\)' "${sola[@]}"
bash servidor.sh recargar
valen
: > "$PREGUNTAS"
echo '-- sin contraseña, y queda la otra puerta'
mostrar 255 'Permission denied \(publickey,keyboard-interactive\)' "${sola[@]}"
revisar 3 'queda keyboard-interactive'
echo 'KbdInteractiveAuthentication no' >> $S/sshd_config
bash servidor.sh recargar
valen
mostrar 255 'Permission denied \(publickey\)' "${sola[@]}"
[[ ! -s $PREGUNTAS ]] || falla 'preguntó algo'
mostrar 0 'adentro' "${con[@]}" -i trabajo/renata esclusa 'echo adentro'
bash vuelta.sh cancelar
if bash vuelta.sh cancelar; then falla 'canceló dos veces'; fi
echo '-- con un error de escritura, no recarga'
echo 'PasswordAuthentication nop' >> $S/sshd_config
mostrar 1 'no cambié nada' bash servidor.sh recargar
sed -i '$d' $S/sshd_config
viva 'después del error'

echo '== parte 5'
cat trabajo/perdida.txt
mostrar 0 'tablet-mantenimiento' ssh-keygen -lf $S/authorized_keys
perdida=$(tail -n 1 trabajo/perdida.txt)
for t in a b; do if ssh-keygen -lf trabajo/tablet-$t.pub | grep -qF "$perdida"; then mala=$t; else buena=$t; fi; done
mostrar 0 adentro "${con[@]}" -i trabajo/tablet-$mala esclusa 'echo adentro'
kill "$abierta"
"${con[@]}" -tt -i trabajo/tablet-$mala esclusa "tty > '$aca/trabajo/tty.txt'; while sleep 1; do date +%s > '$aca/trabajo/viva.txt'; done" > /dev/null 2>&1 &
abierta=$!
sleep 3
grep -vF "$(cut -d' ' -f2 trabajo/tablet-$mala.pub)" $S/authorized_keys > "$tmp/sin"
cp $S/authorized_keys "$tmp/todas"
cat "$tmp/sin" > $S/authorized_keys
mostrar 255 'Permission denied' "${con[@]}" -i trabajo/tablet-$mala esclusa 'echo adentro'
mostrar 0 adentro "${con[@]}" -i trabajo/tablet-$buena esclusa 'echo adentro'
viva 'con la clave ya retirada'
echo '-- los procesos'
cat trabajo/tty.txt
ps -u "$(id -u)" -o pid,args | grep '[s]shd'
echo '-- qué anotó el registro'
grep -E 'Accepted|Failed' $S/registro.txt | tail -n 4
grep -F "$perdida" $S/registro.txt | grep -E '^(Accepted publickey|Failed)' | tail -n 2
sesion=$(grep -F "$perdida" $S/registro.txt | grep Accepted | tail -n 1 | grep -oE 'port [0-9]+' | cut -d' ' -f2)
echo "puerto del cliente: $sesion"
if grep -F 'echo adentro' $S/registro.txt; then falla 'el registro muestra los comandos: hay que cambiar la solución'; fi
terminal=$(sed 's|^/dev/||' trabajo/tty.txt)
kill "$(ps -u "$(id -u)" -o pid,args | grep '[s]shd' | grep -F "@$terminal" | awk '{ print $1 }')"
for _ in {1..20}; do kill -0 "$abierta" 2> /dev/null || break; sleep 0.25; done
if kill -0 "$abierta" 2> /dev/null; then falla 'la sesión siguió después de cerrarla en el servidor'; fi
abierta=
echo 'La sesión se cerró desde el servidor.'
revisar 0 'resuelto'
cp $S/authorized_keys "$tmp/bueno"
bash servidor.sh detener
sleep 1
if bash check.sh; then falla 'pasó con el servidor apagado'; fi
bash servidor.sh iniciar
revisar 0 'después de apagar y prender'

echo '== otras respuestas que valen'
cambiar() { sed "s|^restrict.*ecdsa|$1 ecdsa|" "$tmp/bueno" > $S/authorized_keys; cmp -s "$tmp/bueno" $S/authorized_keys && falla 'no cambió nada'; return 0; }
cambiar "expiry-time=\"${dentro}2359Z\",$mandato,RESTRICT"
revisar 0 'otro orden, mayúsculas y hora'
cambiar "no-pty,no-port-forwarding,no-agent-forwarding,no-X11-forwarding,no-user-rc,from=\"127.0.0.1\",$mandato,expiry-time=\"$dentro\""
revisar 0 'los límites de a uno'
cambiar "restrict,command=\"echo 'Nivel del canal: 2,14 m. La esclusa funciona.' \&\& : \\\\\"a,pty,b\\\\\"\",expiry-time=\"$dentro\""
tail -n 1 $S/authorized_keys
revisar 0 'comillas adentro del comando'
cp "$tmp/bueno" $S/authorized_keys
cp $S/sshd_config "$tmp/config"
sed -i 's/^PasswordAuthentication no/PasswordAuthentication yes/; /^Kbd/d' $S/sshd_config
echo 'AuthenticationMethods publickey' >> $S/sshd_config
bash servidor.sh recargar
revisar 0 'AuthenticationMethods'
cp "$tmp/config" $S/sshd_config
rm $S/sshd_config.d/10-instalacion.conf
bash servidor.sh recargar
revisar 0 'sin el archivo viejo'

echo '== respuestas que no valen'
cambiar "$mandato,expiry-time=\"$dentro\""
revisar 1 'falta restrict'
cambiar "restrict,expiry-time=\"$dentro\""
revisar 1 'falta command'
cambiar "restrict,pty,$mandato,expiry-time=\"$dentro\""
revisar 1 'devuelve la terminal'
cambiar "restrict,port-forwarding,$mandato,expiry-time=\"$dentro\""
revisar 1 'devuelve los reenvíos'
cambiar "restrict,agent-forwarding,$mandato,expiry-time=\"$dentro\""
revisar 1 'devuelve el agente'
cambiar "no-pty,no-port-forwarding,$mandato,expiry-time=\"$dentro\""
revisar 1 'le faltan límites'
cambiar "restrict,$mandato"
revisar 1 'sin fecha'
cambiar "restrict,$mandato,expiry-time=\"$(date -d '+400 days' +%Y%m%d)\""
revisar 1 'fecha lejana'
cambiar "restrict,$mandato,expiry-time=\"20200101\""
revisar 3 'fecha pasada'
{ echo "$clave"; cat "$tmp/bueno"; } > $S/authorized_keys
revisar 3 'el cartel también está sin límites, en otro renglón'
grep -v cartel "$tmp/bueno" > $S/authorized_keys
revisar 3 'el cartel no está'
grep -v tablet "$tmp/bueno" > $S/authorized_keys
revisar 1 'retiró las dos tablets'
cp "$tmp/todas" $S/authorized_keys
revisar 1 'no retiró ninguna'
grep -v renata "$tmp/bueno" > $S/authorized_keys
revisar 1 'falta renata'
cp "$tmp/bueno" $S/authorized_keys
mv trabajo/renata "$tmp/r"; mv trabajo/renata.pub "$tmp/r.pub"
ssh-keygen -q -t ecdsa -b 384 -N '' -C renata -f trabajo/renata
cat trabajo/renata.pub >> $S/authorized_keys
revisar 1 'renata sin frase'
rm trabajo/renata trabajo/renata.pub
ssh-keygen -q -N "$FRASE" -C renata -f trabajo/renata
mostrar 0 ED25519 ssh-keygen -lf trabajo/renata.pub
cat trabajo/renata.pub >> $S/authorized_keys
revisar 1 'renata con el tipo que ssh-keygen elige solo'
[[ $malas == 0 ]] || falla "el verificador respondió mal $malas veces"
echo '== todo bien'
