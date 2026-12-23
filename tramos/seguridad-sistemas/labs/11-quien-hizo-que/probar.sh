#!/usr/bin/env bash
# Para quien mantiene la clase: prueba el verificador con un usuario común, sin sudo.
# En la imagen de Debian 13 muestra además la práctica, que corrió en una máquina virtual al armarla.
set -euo pipefail
cd "$(dirname "$0")"
falla() { echo "FALLA: $*" >&2; exit 1; }
for guion in *.sh; do bash -n "$guion"; done
if [[ -f /evidencia/salida.txt ]]; then
    cat /evidencia/salida.txt
    for dice in 'VERIFICADOR: bien' 'CASO: se puede'; do
        grep -q "$dice" /evidencia/salida.txt || falla "en la máquina virtual no salió «$dice»"
    done
    ! grep -q '^MAL' /evidencia/salida.txt || falla 'algo salió mal en la máquina virtual'
fi
if [[ $(id -u) != 0 ]]; then
    ! bash caso.sh crear 2> /dev/null || falla 'caso.sh corrió sin root'
    ! bash recolectar.sh 2> /dev/null || falla 'recolectar.sh corrió sin root'
fi

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r ./*.sh revisar.py muestra "$tmp"
cd "$tmp"
! bash check.sh 2> /dev/null || falla 'pasó sin preparar'
bash preparar.sh
! bash check.sh 2> /dev/null || falla 'pasó sin registros'
rm -r trabajo
bash preparar.sh muestra
! bash preparar.sh 2> /dev/null || falla 'pisó un trabajo que ya estaba'

vacia=$(cat trabajo/linea.txt)
bien='fallido = journal 490
ingreso = journal 490
sudo = journal 519
cambio = audit 42
abrio = audit 49
falso = journal 529
sesion = 1
auid = maia
uid = root'
con() { printf '%s\n' "$bien" | sed "s/^$1 = .*/$1 = $2/" > trabajo/linea.txt; }
acepta() { bash check.sh > caso || { cat caso; falla "rechazó: $1"; }; aceptadas=$((aceptadas + 1)); }
# rechaza NOMBRE QUÉ: tiene que marcar ese renglón y ningún otro.
rechaza() {
    ! bash check.sh > caso || { cat caso; falla "aceptó: $2"; }
    [[ $(grep -c 'revisar:' caso) == 1 ]] && grep -q "^$1 *revisar:" caso || { cat caso; falla "tenía que marcar solo $1: $2"; }
    rechazadas=$((rechazadas + 1))
}
aceptadas=0 rechazadas=0
printf '%s\n' "$vacia" "$bien" > trabajo/linea.txt; acepta 'el archivo completado abajo'
cat caso
# Un mismo hecho queda en varios registros: vale cualquiera.
while read -r nombre valor; do con "$nombre" "$valor"; acepta "$nombre = $valor"; done <<'FIN'
fallido audit 22
fallido audit 23
fallido AUDIT: 23
fallido audit 1798059876.265:23
ingreso audit 24
ingreso audit 27
ingreso audit 34
ingreso audit 36
sudo audit 39
falso journal 531
auid 1000
uid 0
sesion ses=1
auid auid=maia
auid auid=1000
uid uid=root
FIN
while read -r nombre valor; do con "$nombre" "$valor"; rechaza "$nombre" "$nombre = $valor"; done <<'FIN'
fallido audit 27
fallido journal 519
ingreso audit 23
ingreso audit 31
ingreso journal 511
sudo journal 525
sudo journal 529
sudo audit 46
sudo audit 42
abrio audit 42
abrio audit 21
falso journal 519
falso audit 39
sesion 2
auid root
uid maia
auid 0
uid 1000
sesion ses=2
sesion ses=
auid uid=maia
auid auid=root
uid auid=root
uid uid=maia
FIN
con abrio '49'; rechaza abrio 'sin la fuente'; grep -q 'no lo entiendo' caso || falla 'no explicó cómo se escribe'
con sesion ''; rechaza sesion 'sin completar'
for valor in 'audit 49' 'audit 21' 'audit 9999' 'journal 519'; do
    con cambio "$valor"
    ! bash check.sh > caso || falla "aceptó cambio = $valor"
    grep -q '^cambio *revisar:' caso || falla "no marcó cambio = $valor"
    rechazadas=$((rechazadas + 1))
done
printf '%s\n' "$bien" 'hola' > trabajo/linea.txt
! bash check.sh > caso || falla 'aceptó un renglón que no entiende'
# Otra sesión de maia, sin el cambio.
printf '%s\n' "$bien" > trabajo/linea.txt
sed 's/pid=490 \(.*\) ses=1 res=1/pid=490 \1 ses=7 res=1/' muestra/audit.log > trabajo/audit.log
! bash check.sh > caso || falla 'aceptó un ingreso de otra sesión'
grep -q '^ingreso *revisar: pasó, pero en otra sesión' caso || { cat caso; falla 'no explicó la otra sesión'; }
# Sin la regla no hay cambio que citar.
grep -v 'key="aleaciones"' muestra/audit.log > trabajo/audit.log
! bash check.sh > caso || falla 'aceptó registros sin la regla'
grep -q 'no aparece: cambio, abrio' caso || { cat caso; falla 'no avisó qué falta'; }
echo "$aceptadas líneas de tiempo válidas aceptadas y $rechazadas inválidas rechazadas: bien."
