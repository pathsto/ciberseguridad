#!/usr/bin/env bash
# Para quien mantiene la clase. Arma y arranca la máquina virtual del Dockerfile.
#   preparar   dentro de la imagen que después se convierte en el disco
#   correr     arma el disco, arranca y deja en /evidencia lo que la máquina escribió
set -euo pipefail
case $1 in
    preparar)
        # Reemplaza /etc/fstab: no lo corras en tu máquina.
        [[ ${EQUIPO_DESCARTABLE:-} == si && $(id -u) == 0 ]] || { echo 'Solo al armar la imagen del Dockerfile.' >&2; exit 1; }
        cat > /etc/systemd/system/evidencia.service <<'FIN'
[Unit]
Description=Practica de la clase
After=auditd.service ssh.service systemd-logind.service systemd-user-sessions.service
[Service]
Environment=EQUIPO_DESCARTABLE=si
ExecStart=/bin/bash /laboratorio/evidencia.sh
ExecStopPost=/usr/bin/systemctl poweroff --no-block
[Install]
WantedBy=multi-user.target
FIN
        systemctl set-default multi-user.target
        systemctl enable evidencia.service ssh.service auditd.service
        echo '/dev/vda / ext4 defaults 0 1' > /etc/fstab
        ;;
    correr)
        mkdir -p /evidencia
        echo fundicion > /raiz/etc/hostname
        printf '127.0.0.1 localhost fundicion\n' > /raiz/etc/hosts
        mke2fs -q -t ext4 -d /raiz disco.img 3G
        truncate -s 32M salida.img
        time timeout 600 qemu-system-x86_64 -accel tcg,thread=multi -cpu max -smp 2 -m 1024 \
            -nographic -no-reboot -nic none \
            -kernel /raiz/vmlinuz -initrd /raiz/initrd.img \
            -append 'root=/dev/vda rw console=ttyS0 quiet systemd.show_status=0' \
            -drive file=disco.img,format=raw,if=virtio -drive file=salida.img,format=raw,if=virtio \
            < /dev/null | tail -n 60
        tar -xf salida.img -C /evidencia
        ls -l /evidencia
        ;;
esac
