#!/usr/bin/env bash
# Para quien mantiene la clase: corre con Docker de verdad los comandos que muestra la clase y falla si un límite no se
# comporta como dice. Lo arranca probar.sh solo en una máquina descartable de GitHub. No lo corras en la tuya: le da a un
# contenedor el socket de Docker y el modo privilegiado. Sigue después de una falla y al final sale con 1 si hubo alguna.
set -uo pipefail
cd "$(dirname "$0")"
[[ ${GITHUB_ACTIONS:-} == true && ${RUNNER_ENVIRONMENT:-} == github-hosted ]] || { echo 'Solo en una máquina de GitHub.' >&2; exit 1; }
export LC_ALL=C.UTF-8 TZ=UTC
tmp=$(mktemp -d)
servidor=
trap '[[ -z $servidor ]] || kill "$servidor"; docker rm -f desde-adentro catalogo-web > /dev/null 2>&1; docker network rm red-sitio > /dev/null 2>&1; rm -rf "$tmp"' EXIT

fallas=0
titulo() { printf '\n=== %s\n' "$*"; }
falla() { echo "FALLA: $*"; fallas=$((fallas + 1)); }
# ver ORDEN: la muestra, la corre tal cual y guarda la salida. Corre solo textos fijos de este archivo.
ver() { echo "\$ $1"; salida=$(bash -c "$1" 2>&1); codigo=$?; echo "$salida"; [[ $codigo == 0 ]] || echo "(código de salida: $codigo)"; }
dice() { grep -Eq -- "$1" <<< "$salida" || falla "esperaba «$1»"; }
no_dice() { ! grep -Eq -- "$1" <<< "$salida" || falla "no esperaba «$1»"; }

titulo 'Dónde y cuándo'
date '+%Y-%m-%d %H:%M UTC'
echo "corrida ${GITHUB_RUN_ID:-?} de ${GITHUB_REPOSITORY:-?}"
grep PRETTY_NAME /etc/os-release
ver 'uname -r'
ver "docker version --format 'cliente {{.Client.Version}}, servidor {{.Server.Version}}'"
ver "docker info --format '{{.SecurityOptions}}'"
docker pull -q alpine:3.22 > /dev/null || falla 'no se bajó alpine'
docker pull -q docker:29-cli > /dev/null || falla 'no se bajó docker:29-cli'
docker image inspect --format '{{index .RepoDigests 0}}' alpine:3.22 docker:29-cli

estado="grep -E 'CapEff|NoNewPrivs|Seccomp:' /proc/self/status"
titulo '1. Qué poderes tiene el proceso'
ver "docker run --rm --network none alpine:3.22 sh -c \"id -u; $estado\""
dice '^0$'; dice 'CapEff:.*00000000a80425fb'; dice 'NoNewPrivs:.*0'; dice 'Seccomp:.*2'
ver "docker run --rm --network none --user 10001:10001 --cap-drop ALL --security-opt no-new-privileges alpine:3.22 sh -c \"id -u; $estado\""
dice '^10001$'; dice 'CapEff:.*0000000000000000'; dice 'NoNewPrivs:.*1'; dice 'Seccomp:.*2'
ver "docker run --rm --network none --privileged alpine:3.22 sh -c \"id -u; $estado\""
dice '^0$'; no_dice 'CapEff:.*00000000a80425fb'; dice 'Seccomp:.*0$'
ver "docker run --rm --network none --user 10001:10001 --cap-drop ALL --security-opt no-new-privileges --security-opt seccomp=unconfined alpine:3.22 sh -c \"id -u; $estado\""
dice '^10001$'; dice 'Seccomp:.*0$'

titulo '2. Los dispositivos'
ver "docker run --rm --network none alpine:3.22 sh -c 'ls /dev | wc -l'"; comun=$salida
ver "docker run --rm --network none --privileged alpine:3.22 sh -c 'ls /dev | wc -l'"
[[ $salida -gt $comun ]] || falla 'privilegiado no ve más dispositivos'

titulo '3. El socket en solo lectura'
sock='-v /var/run/docker.sock:/var/run/docker.sock:ro'
ver "docker run --rm --network none $sock docker:29-cli chmod 600 /var/run/docker.sock"
dice 'Read-only file system'
ver "docker run --rm --network none $sock docker:29-cli docker create --name desde-adentro alpine:3.22"
dice '^[0-9a-f]{64}$'
ver "docker ps -a --filter name=desde-adentro --format '{{.Names}}: {{.Status}}'"
dice '^desde-adentro: Created$'
ver 'docker rm desde-adentro'

titulo '4. La red'
echo 'panel interno' > "$tmp/index.html"
python3 -m http.server 8099 --bind 127.0.0.1 --directory "$tmp" > /dev/null 2>&1 &
servidor=$!
for _ in 1 2 3 4 5 6 7 8 9 10; do curl -sf http://127.0.0.1:8099/ > /dev/null && break; sleep 1; done
ver 'curl -s http://127.0.0.1:8099/'; dice '^panel interno$'
ver 'docker run --rm alpine:3.22 wget -qO- -T 3 http://127.0.0.1:8099/'; dice 'refused'
ver 'docker run --rm --network host alpine:3.22 wget -qO- -T 3 http://127.0.0.1:8099/'; dice '^panel interno$'
kill "$servidor"; servidor=

titulo '5. Una capability'
orden="alpine:3.22 sh -c 'ip link set lo mtu 1400 && cat /sys/class/net/lo/mtu'"
ver "docker run --rm --network none $orden"; dice 'not permitted'
ver "docker run --rm --network none --cap-add NET_ADMIN $orden"; dice '^1400$'
ver "docker run --rm --network none --cap-add NET_ADMIN --user 10001:10001 $orden"; dice 'not permitted'

titulo '6. El tope de memoria'
ver 'docker run --rm --network none alpine:3.22 cat /sys/fs/cgroup/memory.max'; dice '^max$'
ver 'docker run --rm --network none --memory 384m alpine:3.22 cat /sys/fs/cgroup/memory.max'; dice '^402653184$'

titulo '7. El sitio con lo justo'
mkdir "$tmp/publicado"; echo '{"libros": 3}' > "$tmp/publicado/libros.json"; chmod 755 "$tmp" "$tmp/publicado"
justo="--user 10001:10001 --cap-drop ALL --security-opt no-new-privileges --read-only --tmpfs /tmp:size=64m --memory 384m --pids-limit 60"
echo "(publicado es una carpeta de prueba)"
echo "\$ docker run --rm --network none -v /srv/calafate/publicado:/datos:ro $justo alpine:3.22 sh -c '...'"
salida=$(docker run --rm --network none -v "$tmp/publicado:/datos:ro" $justo alpine:3.22 sh -c '
    for orden in "cat /datos/libros.json" "touch /datos/nuevo" "touch /nuevo" "touch /tmp/nuevo"; do
        echo "> $orden"; $orden && echo "(anduvo)"
    done; true' 2>&1)
echo "$salida"
dice '"libros": 3'; dice '/datos/nuevo: Read-only file system'; dice '^touch: /nuevo: Read-only file system'
[[ $(grep -c anduvo <<< "$salida") == 2 ]] || falla 'tenían que andar dos'

titulo '8. Lo que guarda docker inspect'
docker network create --internal red-sitio > /dev/null
ver "docker create --name catalogo-web --network red-sitio -v /srv/calafate/publicado:/datos:ro $justo alpine:3.22"
docker inspect catalogo-web > "$tmp/inspect.json"
python3 -B - "$tmp/inspect.json" solucion/catalogo.json << 'FIN' || falla 'el formato de la clase no es el de docker inspect'
import json, sys
uno = json.load(open(sys.argv[1]))[0]
nuestra = json.load(open(sys.argv[2]))
real = {"Name": uno["Name"].lstrip("/"), "User": uno["Config"]["User"]}
real.update({campo: uno["HostConfig"].get(campo) for campo in nuestra if campo not in real})
print("$ docker inspect catalogo-web   (solo los campos de la clase)")
print(json.dumps(real, indent=2))
distintos = [campo for campo in nuestra if (real[campo] or None) != (nuestra[campo] or None)]
print("campos distintos:", ", ".join(distintos) or "ninguno")
sys.exit(1 if distintos else 0)
FIN
ver "docker create --name desde-adentro alpine:3.22"
ver "docker inspect --format 'User=[{{.Config.User}}] Memory={{.HostConfig.Memory}} PidsLimit={{.HostConfig.PidsLimit}} NetworkMode={{.HostConfig.NetworkMode}} CapDrop={{.HostConfig.CapDrop}} SecurityOpt={{.HostConfig.SecurityOpt}}' desde-adentro"
dice '^User=\[\] Memory=0 '

printf '\n'
if [[ $fallas != 0 ]]; then echo "Con Docker: $fallas fallas."; exit 1; fi
echo 'Con Docker: todo bien.'
