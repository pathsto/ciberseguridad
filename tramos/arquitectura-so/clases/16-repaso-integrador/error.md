# El parte del camping

Caso ficticio. Bruno cuida el servidor de un camping: una máquina virtual con Debian que publica las tarifas y el mapa. Ayer hubo varios problemas, y dejó este parte para quien lo reemplaza. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta**, con la línea de las salidas, y **la prueba mínima** que lo mostraría: qué correrías y qué esperás que dé. Para las correctas, escribí qué la sostiene. No hace falta una máquina virtual: alcanza con las salidas y, si querés, con probar algo parecido en una carpeta temporal.

**Salidas preparadas** para el caso; no salieron de una máquina:

```text
$ sed -n 6p avisar.sh
echo "$1" > /srv/camping/avisos.txt || exit 1
$ ./avisar.sh "pileta cerrada"; echo "salida: $?"
./avisar.sh: line 6: /srv/camping/avisos.txt: Permission denied
salida: 1

$ df -h / /mnt/externo
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1       7.8G  7.8G     0 100% /
/dev/sdb1        30G  4.1G   25G  15% /mnt/externo
$ sudo mv /var/log/mapa-viejo.log /mnt/externo/
$ df -h /
Filesystem      Size  Used Avail Use% Mounted on
/dev/sda1       7.8G  4.7G  3.1G  61% /

$ ls -l /srv/camping/tarifas.txt
-rw-r----- 1 root www-data 212 Nov 10 09:00 /srv/camping/tarifas.txt
$ ps -C nginx -o user,pid,cmd
USER         PID CMD
root         801 nginx: master process /usr/sbin/nginx
www-data     802 nginx: worker process
$ sudo cmp tarifas.txt /srv/camping/tarifas.txt; echo "salida: $?"
salida: 0

$ ps -L -C reservas -o pid,lwp,nlwp,cmd
    PID     LWP NLWP CMD
    640     640    2 /usr/local/bin/reservas
    640     655    2 /usr/local/bin/reservas

$ uname -r; docker exec mapa uname -r
6.12.48+deb13-amd64
6.12.48+deb13-amd64
$ docker exec mapa ps -e
    PID TTY          TIME CMD
      1 ?        00:00:02 mapa
     14 ?        00:00:00 ps

$ systemctl is-enabled nginx
enabled
```

> **Parte del jueves**
>
> 1. `avisar.sh` no pudo escribir el aviso. El mensaje trae el número de línea, así que el script había empezado: no le falta la `x`.
> 2. Pasé el log viejo del mapa a `/mnt/externo` y se liberó lugar en `/`, porque es otro disco. Llevarlo a otra carpeta de `/` no habría servido.
> 3. `tarifas.txt` no lo puede leer cualquiera. El worker de nginx sí: corre como `www-data`, que es el grupo del archivo. Por lo mismo, también puede escribir en él.
> 4. `/srv/camping/tarifas.txt` tiene el mismo contenido que el archivo de mi carpeta: `cmp` no encontró diferencias. Si las tarifas están al día, eso ya no lo dice.
> 5. A veces dos familias reciben la misma parcela. `reservas` corre en dos procesos, y cada uno lleva su propia cuenta de las libres.
> 6. A la mañana, guardar una reserva daba `No space left on device`. Era el disco y no un permiso: `/` estaba al 100 %.
> 7. El contenedor `mapa` usa el kernel de la máquina virtual, y por eso los dos muestran la misma versión. Cambiar la imagen no la va a actualizar.
> 8. Como el kernel es el mismo, desde adentro de `mapa` se ven todos los procesos de la máquina. Quien entre ahí ve también `reservas`.
> 9. nginx está habilitado: al encender la máquina, systemd va a intentar arrancarlo. Si lo logra, lo sabremos cuando la reiniciemos.

Quien lo reemplaza va a decidir con este parte: lo que no corrijas, lo va a creer.
