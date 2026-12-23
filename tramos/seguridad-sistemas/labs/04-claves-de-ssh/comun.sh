# Lo que comparten los demás scripts. No se corre solo y no hace falta cambiarlo.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
aca=$PWD
trabajo=$aca/trabajo
servidor=$trabajo/servidor
umask 077 # lo que se crea lo puede leer solo tu usuario: hay claves privadas

aviso() { echo "$*" >&2; exit 1; }
# sshd está en una carpeta que un usuario común de Debian no tiene en su PATH, y exige que lo llamen con la ruta completa.
sshd=$(PATH="$PATH:/usr/sbin" command -v sshd) || aviso 'Falta el programa sshd. En Debian es el paquete openssh-server: mirá el README.'
[[ $(id -u) != 0 ]] || aviso 'Corré esto con tu usuario, sin sudo.'

creado() { [[ -f $servidor/sshd_config ]] || aviso 'Todavía no hay servidor. Corré: bash crear.sh'; }
corre() { [[ -s $servidor/sshd.pid ]] && kill -0 "$(cat "$servidor/sshd.pid")" 2> /dev/null; }
escucha() { (: < "/dev/tcp/127.0.0.1/$1") 2> /dev/null; }
puerto() { cat "$servidor/puerto.txt"; }
