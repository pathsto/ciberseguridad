#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta en una carpeta temporal.
# Tiene las respuestas: no lo abras antes de terminar.
set -euo pipefail
# Uso: probar.sh [lecturas|practica|validas|invalidas]. Sin nada más, corre las cuatro partes a la vez, cada una en su carpeta.
parte=${1:-}
lab=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
if [[ -z "$parte" ]]; then
    partes=(lecturas practica validas invalidas)
    procesos=()
    for p in "${partes[@]}"; do bash "$lab/probar.sh" "$p" > "$tmp/$p.txt" 2>&1 & procesos+=($!); done
    estado=0
    for i in "${!partes[@]}"; do
        wait "${procesos[$i]}" || estado=1
        echo "######## ${partes[$i]}"; cat "$tmp/${partes[$i]}.txt"
    done
    (( estado == 0 )) || { echo 'FALLA: mirá la parte que no terminó con «Parte probada».' >&2; exit 1; }
    echo 'Laboratorio probado.'
    exit 0
fi
falla() { echo "FALLA: $*" >&2; exit 1; }
bien() { echo "bien  $*"; }
# da ESPERADO REAL NOMBRE
da() { [[ "$2" == "$1" ]] || falla "$3. Esperaba:"$'\n'"$1"$'\n'"y dio:"$'\n'"$2"; bien "$3"; }

export LC_ALL=C.UTF-8 GIT_PAGER=cat PYTHONDONTWRITEBYTECODE=1
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE
cp -R "$lab"/*.sh "$lab"/*.py "$lab"/paginas "$tmp"/
cd "$tmp"
git --version
python3 --version

# Los commits de esta prueba llevan fecha fija, para que sus números no cambien en cada corrida.
dia() { export GIT_AUTHOR_DATE="2026-03-$1T10:00:00 +0000" GIT_COMMITTER_DATE="2026-03-$1T10:00:00 +0000"; }
# m ORDEN...: muestra la orden y lo que contesta, como en una terminal.
m() {
    local parte texto='$'
    for parte in "$@"; do [[ "$parte" == *' '* ]] && parte="\"$parte\""; texto+=" $parte"; done
    echo "$texto"
    "$@" 2>&1
}
# editar ARCHIVO VIEJO NUEVO: reemplaza un texto que aparece una sola vez.
editar() {
    python3 -I - "$@" <<'PY'
import sys
nombre, viejo, nuevo = sys.argv[1:]
texto = open(nombre, encoding="utf-8").read()
assert texto.count(viejo) == 1, (nombre, viejo)
open(nombre, "w", encoding="utf-8", newline="\n").write(texto.replace(viejo, nuevo))
PY
}
revisa() { bash "$tmp/check.sh" "$1"; }

volver() { rm -rf trabajo/arreglos; cp -R buena trabajo/arreglos; cd trabajo/arreglos; }
nueva() { rm -rf trabajo; cp -R limpio trabajo; cd "trabajo/$1"; }
acepta() { cd "$tmp"; revisa "$1" > salida.txt || { cat salida.txt; falla "check.sh rechazó: $2"; }; bien "acepta: $2"; }
# rechaza PRÁCTICA TEXTO CASO: check.sh tiene que fallar y decir TEXTO.
rechaza() {
    cd "$tmp"
    if revisa "$1" > salida.txt 2>&1; then falla "check.sh aceptó: $3"; fi
    grep -qF -- "$2" salida.txt || { cat salida.txt; falla "«$3» no dijo: $2"; }
    bien "rechaza: $3"
}

echo '== 1. Preparar'
if bash check.sh >/dev/null 2>&1; then falla 'check.sh aceptó una carpeta que no existe'; fi
bash preparar.sh
if bash preparar.sh 2>/dev/null; then falla 'preparar.sh pisó una carpeta empezada'; fi
if revisa arreglos >/dev/null; then falla 'check.sh aceptó arreglos sin hacer'; fi
if revisa ludoteca >/dev/null; then falla 'check.sh aceptó ludoteca sin hacer'; fi
da 'Persona de práctica' "$(git -C trabajo/arreglos config --local user.name)" 'la identidad inventada está solo en el repositorio'
for r in arreglos ludoteca huerta; do git -C trabajo/$r fsck --strict >/dev/null 2>&1 || falla "git fsck en $r"; done
bien 'git fsck no encuentra problemas'
cp -R trabajo limpio
sabado=$(git -C trabajo/ludoteca log --format=%h --grep='sábado')

if [[ $parte == lecturas ]]; then
echo '== 2. Las lecturas, con la huerta'
git clone --quiet trabajo/huerta lectura 2>/dev/null
final=$(git -C trabajo/huerta rev-parse main)
cd lectura
git config user.name 'Persona de práctica'; git config user.email practica@example.org; git config commit.gpgsign false; git remote remove origin
c() { git -C "$tmp/trabajo/huerta" log --format=%H --fixed-strings --grep="$1" | tail -1; }
uno=$(c 'Anotar turnos'); tres=$(c 'carretilla donada')
git reset --quiet --hard "$uno"
git restore --source="$tres" .
echo '-- lectura 1'
m git status
m git diff
m git diff turnos.txt
m git add turnos.txt
m git status
m git diff --staged
dia 10; m git commit -m 'Corregir quién riega los miércoles'
m git add herramientas.txt
m git diff --staged
dia 11; m git commit -m 'Sumar la carretilla donada'
m git log --oneline
da "$tres" "$(git rev-parse HEAD)" 'los commits de la lectura 1 son los de trabajo/huerta'
echo '-- lectura 2'
editar turnos.txt 'a las 18' 'a las 19'; editar turnos.txt 'Elsa y Fabián' 'Elsa, Fabián e Irene'
m git diff
echo '$ git add -p turnos.txt    (respuestas: y, n)'
printf 'y\nn\n' | git add -p turnos.txt
echo
m git diff --staged
m git diff
dia 12; m git commit -m 'Pasar el riego a las 19 por el calor'
m git add turnos.txt
dia 13; m git commit -m 'Sumar a Irene como suplente'
m git switch -c compost
echo '1 compostera' >> herramientas.txt
m git add herramientas.txt
dia 16; m git commit -m 'Sumar la compostera nueva'
m git switch main
da 0 "$(grep -c compostera herramientas.txt || true)" 'en main todavía no está la compostera'
m git merge compost
m git log --oneline
echo '-- lectura 3'
calor=$(git log --format=%h --grep='por el calor')
m git show "$calor"
m git revert --no-commit "$calor"
m git diff --staged
dia 20; m git commit -m 'Volver el riego a las 18: terminó el calor'
grep -q 'Elsa, Fabián e Irene' turnos.txt || falla 'el revert se llevó a Irene'
m git log --oneline
echo telefonos.txt > .gitignore
m git add .gitignore
dia 23; m git commit -m 'Ignorar la lista de teléfonos'
da "$final" "$(git rev-parse HEAD)" 'la historia de las lecturas es la de trabajo/huerta'
echo 'Carmen: interno 13' >> telefonos.txt
m git status
m git rm --cached telefonos.txt
m git status
dia 24; m git commit -m 'Dejar de registrar la lista de teléfonos'
m git status
[[ -f telefonos.txt ]] || falla 'telefonos.txt se borró del disco'
m git show "${uno:0:7}:telefonos.txt"
cd "$tmp"

echo '== 3. Las notas del error plantado'
n() { rm -rf nota; cp -R trabajo/huerta nota; cd nota; }
n; da '1 1' "$(git show --format= --numstat "$calor" | cut -f1,2 | tr '\t' ' ')" 'nota 1: ese commit cambia una línea'
m git diff "$calor"~1 "$calor"; cd ..
n; m git branch -d compost; git log --oneline | grep 'compostera' >/dev/null || falla 'nota 2'; bien 'nota 2: sin la rama, el commit sigue'; cd ..
n; grep -q Irene turnos.txt && bien 'nota 3: Irene sigue'; cd ..
n; dia 25; vuelta=$(git log --format=%h --grep='terminó el calor'); m git revert --no-edit "$vuelta"; grep -q 'a las 19' turnos.txt || falla 'nota 4'; da 9 "$(git rev-list --count HEAD)" 'nota 4: deshacer lo deshecho suma otro commit'; cd ..
n; echo x > telefonos-2.txt; m git status --short; da '?? telefonos-2.txt' "$(git status --short)" 'nota 5: el patrón nombra un solo archivo'; cd ..
n; echo 'uno' >> herramientas.txt; git add herramientas.txt; echo 'dos' >> herramientas.txt; m git status --short; m git diff --staged; git commit --quiet -m prueba; da 'uno' "$(git show HEAD:herramientas.txt | tail -1)" 'nota 6: entra lo preparado y no lo que siguió'; cd ..
n; echo x >> telefonos.txt; m git status --short; da ' M telefonos.txt' "$(git status --short)" 'nota 7: un archivo registrado se sigue mirando'; cd ..
n; echo x >> turnos.txt; git add turnos.txt; da '' "$(git diff)" 'nota 8: preparado todo, git diff no muestra nada'
m git restore --staged turnos.txt; da x "$(tail -1 turnos.txt)" 'nota 9: la línea sigue en el archivo'; da ' M turnos.txt' "$(git status --short)" 'nota 9: y ya no está preparada'; cd ..

fi

if [[ $parte == practica ]]; then
echo '== 4. La práctica, partes 2 a 5'
cd trabajo/arreglos
m git log --oneline
m git status
echo '$ git add -p nuevo.html    (respuestas: n, y)'
printf 'n\ny\n' | git add -p nuevo.html
echo
m git diff --staged
dia 24; m git commit -m 'Corregir la etiqueta Sector: al tocarla se activaba Título'
m git add estilos.css lista.html nuevo.html
m git diff --staged
dia 25; m git commit -m 'Cambiar el color a bordó, como el cartel de la entrada'
echo contactos.csv > .gitignore
m git status
m git add .gitignore
m git diff --staged
dia 26; m git commit -m 'Ignorar los contactos: son para uso de la oficina'
m git status
m git switch -c sector-terraza
editar nuevo.html $'<option>Patio</option>\n' $'<option>Patio</option>\n        <option>Terraza</option>\n'
m git add nuevo.html
m git diff --staged
dia 27; m git commit -m 'Sumar el sector Terraza: tiene dos arreglos sin cargar'
m git switch main
da 0 "$(grep -c Terraza nuevo.html || true)" 'en main todavía no está Terraza'
m git merge sector-terraza
bordo=$(git log --format=%h --grep='bordó')
m git revert --no-commit "$bordo"
m git diff --staged
dia 28; m git commit -m 'Volver al azul: el bordó se usa en los avisos urgentes'
m git log --oneline
da 1 "$(grep -c '<label for="sector">' nuevo.html)" 'la corrección sigue'
da 1 "$(grep -c Terraza nuevo.html)" 'y Terraza también'
echo acceso-deposito.txt >> .gitignore
echo 'Código nuevo (inventado): 5530' >> acceso-deposito.txt
m git status
m git rm --cached acceso-deposito.txt
m git status
m git add .gitignore
dia 29; m git commit -m 'Dejar de registrar el código del depósito'
m git status
m git log --oneline -- acceso-deposito.txt
m git show "$(git log --diff-filter=A --format=%h -- acceso-deposito.txt):acceso-deposito.txt"
m git log --oneline
cd "$tmp"
revisa arreglos
cp -R trabajo/arreglos buena

echo '== 5. La ludoteca'
cd trabajo/ludoteca
m git show "$sabado"
m git revert --no-commit "$sabado"
editar cartelera.txt 'en 7 días' 'en 14 días'
m git add cartelera.txt
m git diff --staged
dia 30; m git commit -m 'Volver el sábado al horario de 10 a 13'
m git log --oneline
cd "$tmp"
revisa ludoteca
bash check.sh >/dev/null || falla 'check.sh sin argumentos'

echo '== 5 bis. La misma práctica con algo mal, que tiene que rechazar'
volver; git reset -q --hard HEAD~2
rechaza arreglos 'falta un commit posterior que devuelva el color' 'el color sin deshacer'
volver; editar lista.html 'Cerrado' 'Nuevo'; git commit -qam x
rechaza arreglos 'cambió algo que ningún pedido nombra' 'un cambio que nadie pidió'
volver; echo '<!-- x -->' >> nuevo.html
rechaza arreglos 'hay cambios sin guardar: nuevo.html' 'un cambio sin guardar'
volver; git switch -q sector-terraza
rechaza arreglos 'Estás en la rama «sector-terraza»' 'otra rama'
volver; rm acceso-deposito.txt
rechaza arreglos 'acceso-deposito.txt tiene que seguir en tu carpeta' 'el archivo borrado del disco'
volver; git config --local --unset-all core.excludesFile || true; printf 'contactos.csv\n' > ../ignorar-usuario; git config --local core.excludesFile "$PWD/../ignorar-usuario"; printf 'acceso-deposito.txt\n' > .gitignore; git commit -qam x
rechaza arreglos 'contactos.csv tiene que seguir en tu carpeta' 'los contactos ignorados solo por la configuración del usuario'
fi

if [[ $parte == validas ]]; then
echo '== 6. Otras respuestas válidas'
# Los contactos primero, el color antes que la corrección, unión con su propio commit y revert con el mensaje de Git.
nueva arreglos
printf '# listas de la oficina\n*.csv\n' > .gitignore; git add .gitignore; git commit -qm a
git add estilos.css lista.html; printf 'y\nn\n' | git add -p nuevo.html >/dev/null; git commit -qm b; color=$(git rev-parse HEAD)
git commit -qam c
git switch -qc otra; editar nuevo.html $'<option>Escalera</option>\n' $'<option value="terraza">Terraza</option>\n  <option>Escalera</option>\n'; git commit -qam d
git switch -q main; git merge -q --no-ff --no-edit otra; git branch -qd otra
git revert --no-edit "$color" >/dev/null
printf '/acceso-deposito.txt\n' >> .gitignore; git add .gitignore; git commit -qm e
git rm -q --cached acceso-deposito.txt; git commit -qm f
acepta arreglos 'otro orden, unión con commit propio, rama borrada, revert con --no-edit y dos commits para el depósito'
nueva ludoteca; editar cartelera.txt 'de 10 a 18' 'de 10 a 13'; git commit -qam 'a mano'
acepta ludoteca 'el cambio inverso escrito a mano'
nueva ludoteca; git revert --no-edit "$sabado" >/dev/null; editar cartelera.txt 'en 7 días' 'en 14 días'; git commit -qam 'devolver el plazo'
acepta ludoteca 'el revert entero y otro commit que devuelve el plazo'
fi

if [[ $parte == invalidas ]]; then
echo '== 7. Lo que tiene que rechazar'
nueva ludoteca; git revert --no-edit "$sabado" >/dev/null
rechaza ludoteca 'la cartelera no quedó como se pidió' 'el revert solo, que también cambia el plazo'
nueva ludoteca; editar cartelera.txt 'de 10 a 18' 'de 10 a 13'
rechaza ludoteca 'hay cambios sin guardar: cartelera.txt' 'el archivo bien y sin commit'
nueva ludoteca; git reset -q --hard HEAD~3; editar cartelera.txt 'timbre 2' 'timbre 3'; editar cartelera.txt '7 días' '14 días'; editar cartelera.txt $'ajedrez\n' $'ajedrez\nJueves: juegos de cartas\n'; git commit -qam x
rechaza ludoteca 'no están en la historia de main' 'la historia reescrita'
nueva arreglos; git commit -qam 'todo junto'
rechaza arreglos 'todo junto» junta más de un motivo: el color, la corrección' 'dos motivos en un commit'
nueva arreglos; git add .; git commit -qm x; git rm -q --cached contactos.csv; echo contactos.csv > .gitignore; git add .gitignore; git commit -qm y
rechaza arreglos 'contactos.csv está en algún commit' 'los contactos sacados después de guardarlos'
nueva arreglos; git add estilos.css; git commit -qm x; git add lista.html; git commit -qm y
rechaza arreglos 'no hay un commit que cambie el color en los tres archivos' 'el color en dos commits'
nueva arreglos; echo contactos.csv > .gitignore
rechaza arreglos 'estar en un .gitignore guardado en un commit' 'un .gitignore sin guardar'
nueva arreglos; editar nuevo.html $'<option>Patio</option>\n' $'<option>Patio</option>\n<option>Terraza</option>\n'; git stash -q; git stash apply -q
rechaza arreglos 'no encuentro una rama unida a main' 'sin rama'
echo '== 8. Si algo falla'
nueva arreglos; git add .; git commit -qm 'todo'; dia 24
m git reset --soft HEAD~1
m git restore --staged .
da '4' "$(git status --short | wc -l | tr -d ' ')" 'los cuatro cambios vuelven a estar sin guardar'
da '' "$(git log --all --format=%h -- contactos.csv)" 'y contactos.csv no está en ningún commit de la historia'
git add .; git commit -qm todo; git revert --no-commit HEAD; m git revert --abort; da '' "$(git status --short)" 'git revert --abort deja todo como antes'
echo '   Cerrar el editor sin tocar el mensaje (GIT_EDITOR=true hace lo mismo que salir con :q!)'
cd "$tmp"
nueva ludoteca
echo x >> cartelera.txt; git add cartelera.txt
if GIT_EDITOR=true git commit >/dev/null 2>&1; then falla 'un commit común con el mensaje vacío se guardó'; fi
bien 'un git commit común se cancela'
git reset -q --hard; antes=$(git rev-parse HEAD)
git revert --no-commit "$sabado"; GIT_EDITOR=true git commit >/dev/null
da "$antes" "$(git rev-parse HEAD~1)" 'después de un git revert, el commit se guarda igual'
git reset --soft HEAD~1
da "$antes M  cartelera.txt" "$(git rev-parse HEAD) $(git status --short)" 'git reset --soft lo saca y deja el cambio preparado'
git commit -qm 'con mi motivo'; da 'con mi motivo' "$(git log -1 --format=%s)" 'y se guarda con el motivo propio'
git revert --no-commit "$(git log --format=%h --grep=timbre)"; echo x >> cartelera.txt
if git revert --abort > ../abort.txt 2>&1; then falla 'git revert --abort no avisó del archivo editado'; fi
grep 'not uptodate' ../abort.txt
git add cartelera.txt; git revert --abort
da 'con mi motivo ' "$(git log -1 --format=%s) $(git status --short)" 'con git add antes, --abort deja todo como estaba'
fi
echo 'Parte probada.'
