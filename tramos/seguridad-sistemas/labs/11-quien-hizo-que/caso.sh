#!/usr/bin/env bash
# Arma y borra el caso de la clase en una máquina virtual tuya. Leelo antes de correrlo.
#   sudo bash caso.sh crear     dos cuentas, un archivo y una regla de sudo
#   sudo bash caso.sh borrar    saca todo eso y la regla de auditoría «aleaciones»
set -euo pipefail
export LC_ALL=C.UTF-8 PATH="$PATH:/usr/sbin:/sbin"
carpeta=/srv/fundicion
planilla=$carpeta/aleaciones.txt
regla=/etc/sudoers.d/fundicion
marca=/var/lib/fundicion-laboratorio   # qué cuentas creó este programa, con su número

[[ $(id -u) == 0 ]] || { echo 'Hace falta root: sudo bash caso.sh crear' >&2; exit 1; }

crear() {
    local cosa clave
    for cosa in auditctl ausearch sshd visudo; do
        command -v "$cosa" > /dev/null || { echo "Falta $cosa. Instalá: apt install auditd openssh-server sudo" >&2; exit 1; }
    done
    for cosa in maia bruno; do
        if getent passwd "$cosa" > /dev/null; then
            echo "Ya existe una cuenta «$cosa» en esta máquina. No toco nada: usá otra máquina virtual." >&2
            exit 1
        fi
    done
    for cosa in "$carpeta" "$regla" "$marca"; do
        if [[ -e $cosa ]]; then echo "Ya existe $cosa. No toco nada." >&2; exit 1; fi
    done
    useradd --create-home --shell /bin/bash maia
    useradd --create-home --shell /bin/bash bruno   # sin contraseña: no puede entrar
    printf 'maia %s\nbruno %s\n' "$(id -u maia)" "$(id -u bruno)" > "$marca"
    clave=$(python3 -c 'import secrets; print("-".join("".join(secrets.choice("abcdefghjkmnpqrstuvwxyz23456789") for _ in range(4)) for _ in range(3)))')
    echo "maia:$clave" | chpasswd
    install -d -m 755 "$carpeta"
    printf '%s\n' 'campana chica: molde 4, fundida en mayo' 'campana mediana: molde 7, fundida en junio' > "$planilla"
    # Un solo permiso: agregar renglones a la planilla. tee -a agrega al final lo que recibe.
    echo "maia ALL=(root) /usr/bin/tee -a $planilla" > "$regla"
    chmod 440 "$regla"
    visudo -cqf "$regla"
    echo "Listo. Contraseña de maia: $clave"
    echo 'Anotala: no se guarda en ningún archivo.'
}

borrar() {
    local cuenta numero
    [[ -f $marca ]] || { echo "No está $marca: este programa no creó nada acá." >&2; exit 1; }
    auditctl -D -k aleaciones > /dev/null || true
    rm -f "$regla"
    while read -r cuenta numero; do
        [[ $(id -u "$cuenta" 2> /dev/null) == "$numero" ]] || continue
        loginctl terminate-user "$cuenta" 2> /dev/null || true
        for _ in 1 2 3 4 5 6 7 8 9 10; do pgrep -u "$numero" > /dev/null || break; sleep 0.5; done
        userdel --remove "$cuenta" 2> /dev/null || echo "No pude borrar $cuenta: cerrá su sesión y corré borrar otra vez." >&2
    done < "$marca"
    if id maia > /dev/null 2>&1 || id bruno > /dev/null 2>&1; then exit 1; fi
    rm -rf "$carpeta" "$marca"
    echo 'Listo: no quedan las cuentas, la planilla ni las reglas. Los registros quedan.'
}

case ${1:-} in
    crear) crear ;;
    borrar) borrar ;;
    *) echo 'Uso: sudo bash caso.sh crear, o sudo bash caso.sh borrar' >&2; exit 2 ;;
esac
