# Solución de referencia: una regla para Teo

Compará criterios, no palabras. Las salidas están al final de la práctica; en tu máquina pueden cambiar las fechas, los números y la lista de la parte 5.

## 1. Leer y preparar

- **R40:** que la cuenta de destino sea, siempre que se pueda, una sin privilegios. **R42:** nada de negaciones. **R43:** los argumentos escritos de forma estricta, sin comodines mientras se pueda, y `""` si no lleva ninguno. **R44:** los archivos se editan con `sudoedit`.
- En R39, `noexec` impide que el programa autorizado arranque otros programas, con límites que la propia guía aclara. `env_reset` limpia las variables del entorno de quien llama, para que no cambien cómo se comporta el programa.
- Teo puede **leer** `avisos.txt`, con el `r` de «los demás», y no puede escribirlo. Tampoco puede cambiar `turnos.py`: es de root, y su carpeta también. Eso importa: si pudiera, reiniciar el servicio sería ejecutar lo que él quiera con la cuenta `turnos`.

## 2. La regla y la predicción

```text
teo ALL=(root) /usr/bin/systemctl restart turnos.service
teo ALL=(turnos) sudoedit /srv/turnos/avisos.txt
```

Valen otras formas: las dos en una línea separadas por una coma, sin `(root)` en la primera, o con un alias. Sin la ruta, `visudo` contesta que esperaba una ruta completa y no la acepta.

| N.º | Con la regla de referencia | Por qué |
| --- | --- | --- |
| 1 | Sale | Coincide con la primera línea |
| 2 | Sale | Coincide con la segunda, con la cuenta `turnos` |
| 3 | No | `stop` no es `restart` |
| 4 | No | Es otro servicio |
| 5 | No | Sobra un argumento: tienen que coincidir todos |
| 6 | No | `turnos` no es el texto `turnos.service` |
| 7 | No | Es otro archivo |
| 8 | No | Es el mismo archivo, pero como root, y la regla dice `turnos` |
| 9 | No | La regla permite `sudoedit`, no `cat` |
| 10 | No | Ninguna línea lo nombra |

El 6 es el único en el que la tarea no se opone: pide lo mismo que el 1. Si agregaste la forma corta a tu regla, sale, y está bien. Si solo pusiste la forma corta, el 1 no sale.

## 3. Los dos lados

- **`sudo -l -U teo`** muestra las dos líneas y nada más. Antes puede mostrar opciones (`Defaults`), que son las de la máquina.
- **El editor corre como `teo`**, y el archivo que tiene abierto no es `avisos.txt` sino una copia en `/var/tmp`. El resultado lo escribe sudo con la cuenta `turnos`, y el archivo sigue siendo de `turnos`.
- **La página no cambia hasta reiniciar**, porque el servicio lee el archivo solo al arrancar. Después del pedido 1 cambian el número de proceso y el aviso.
- **Los rechazados** contestan que Teo no puede ejecutar ese comando, y nombran el comando y la cuenta. No es lo mismo que una contraseña equivocada, que da otro mensaje.
- **Sin sudo,** el `echo` da `Permission denied`: Teo sigue sin poder escribir ese archivo. La regla no le cambió los permisos a su cuenta; le presta otra para una acción.
- **En el grupo `sudo`,** los diez pedidos salen. Lo muestra `sudo -l -U teo`, con la línea `(ALL : ALL) ALL`. La regla exacta sigue ahí y no limita nada.
- **Qué no demuestra:** que no haya otros pedidos que salgan. Se probaron diez. `sudo -l` ayuda, porque muestra todas las reglas que le tocan.

## 4. Las cuatro reglas

| | Qué más entrega | Pregunta | Una corrección |
| --- | --- | --- | --- |
| A | La lectura, como root, de cualquier archivo: el `*` coincide también con espacios y barras, y `tail` acepta varios archivos | Qué más coincide | `rocio ALL=(balanza) /usr/bin/tail -n 50 /var/log/balanza/balanza.log` |
| B | Todo: la negación nombra dos rutas y `ALL` alcanza cualquier otro programa | Qué más coincide | `irupe ALL=(root) /usr/bin/systemctl poweroff, /usr/bin/systemctl reboot` |
| C | Todo lo que `nano` sabe hacer, como root: abrir y guardar otros archivos, por ejemplo | Qué más sabe hacer | `lautaro ALL=(root) sudoedit /etc/balanza/equivalencias.conf` |
| D | Lo que Teo quiera, como root: el script es suyo y lo puede cambiar. Además, acepta cualquier argumento | Quién puede cambiarlo | `teo ALL=(balanza) /usr/local/sbin/limpiar-fotos.sh ""`, con el script y la carpeta de root |

- En la **D**, arreglar solo la regla no alcanza: hay que mover el script a un lugar donde Teo no escriba, leerlo antes de moverlo y revisar sus permisos. La cuenta de destino es `balanza`, porque las fotos son suyas.
- En la **C**, `(root)` está bien, porque el archivo es de root. Es el «siempre que se pueda» de R40.
- En la **B**, si contestaste que `ALL` deja usar programas que abren otros, también es la segunda pregunta. Las dos sirven.
- **Dos pruebas para la A,** por ejemplo: leer `balanza.log` tiene que salir; agregar otro archivo al final, no.
- **Sin sudo:** la A, con un permiso de lectura para un grupo donde esté Rocío. La D también podría: una tarea programada de la cuenta `balanza` borra las fotos viejas sin que nadie la pida.

## 5. Los programas setuid

- Tu lista va a ser más larga que la de la salida E, que es de un contenedor con pocos paquetes. `passwd`, `chsh`, `chfn`, `gpasswd` y `newgrp` cambian datos de cuentas; `su` y `sudo` cambian de cuenta; `mount` y `umount` montan dispositivos. `ssh-keysign` y `ssh-agent` vienen con el cliente de SSH. Los que son setgid de `shadow` (`chage`, `expiry` y `unix_chkpwd`) solo necesitan leer las contraseñas guardadas, y por eso piden menos que root.
- **El de `/usr/local/bin` es `turnos-ayuda`, y ningún paquete lo trae.** Lo puso `vivero.sh`. Si encontraste otros sin paquete, vale la misma pregunta. Sin saberlo, habría que anotar cómo estaba (dueño, fecha, permisos), sacarle la `s` y averiguar quién lo puso, antes de borrarlo o de volver a confiar.
- **Después de `chmod u-s`** el archivo sigue ahí y se puede ejecutar, con la cuenta de quien lo llama. Ya no aparece en la búsqueda.
- **`dpkg -V` sin salida** dice que el contenido coincide con lo que quedó anotado. En la salida E solo aparecen archivos de documentación y traducciones que faltan, no el programa. No dice que el programa no tenga errores, ni sirve contra quien pudo cambiar las dos cosas.
- **Sacárselo a otro:** comprobaría quién lo usa y qué deja de andar, lo probaría en una copia de la máquina y volvería a mirar después de cada actualización del paquete.
- **La limpieza:** `visudo -c` contesta `parsed OK` y no nombra `turnos-teo`; `getent passwd teo` no muestra nada.

## 6. El planetario

1. **Sí.** La regla es exacta y lo que entrega no está en la regla. El servicio corre como root, porque la unidad no tiene `User=`, y ejecuta un archivo de la carpeta de Lucio. Él lo puede cambiar, y con el reinicio elige cuándo se ejecuta. Es la tercera pregunta: quién puede cambiar lo que se va a ejecutar.
2. Que el servicio corra con una cuenta propia y sin privilegios: `User=proyector` en la unidad. La regla puede quedar igual. Lucio sigue eligiendo qué hace ese programa, que es su trabajo, pero ya no como root. Esa cuenta tiene que poder leer el programa: si la carpeta personal de Lucio está cerrada, como en Debian 13, conviene mover el programa a `/srv/proyector`, que sea de Lucio, y cambiar `ExecStart`. También vale `User=lucio`, si alcanza para mover el proyector: el servicio ya no le presta nada. Otra opción es que el programa viva en una carpeta de root y que alguien revise cada cambio: protege más y le saca a Lucio una parte de su tarea.
3. Sacarle la `s` y darle a Renata una regla: `renata ALL=(root) /opt/cupula/girar ""`, o con sus argumentos exactos si los lleva. Antes: qué necesita de root, si alcanza con una cuenta que pueda usar el motor, quién escribió el programa, y si alguien más puede cambiar ese archivo o su carpeta. Así como está, lo ejecuta cualquier cuenta del equipo.
4. Tiene que salir: Lucio reinicia, el proyector anda y el proceso corre como `proyector`, con `ps -o user,args`. No tiene que salir: ese programa no puede leer un archivo que solo lee root. Vale otra, si prueba el cambio y no lo que ya estaba bien.
5. Por ejemplo: que `iniciar.py` sea de root y su carpeta también; que Lucio ya administre el equipo entero; o que `girar` lo llame otro programa. Vale cualquiera que diga qué respuesta cambia.
