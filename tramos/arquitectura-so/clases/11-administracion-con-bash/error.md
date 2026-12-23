# La guía rápida del sobrino

Caso ficticio. El sobrino le dejó a Tomás esta guía para escribir scripts de administración en el servidor de la ferretería. Está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra en tu máquina virtual: un comando, qué esperás que dé y qué dio. Para las correctas, escribí qué la sostiene.

> **Guía rápida de scripts de Bash**
>
> 1. `bash estado.sh` corre aunque el archivo no tenga `x` para nadie: Bash lo abre para leerlo, como a cualquier texto, y para eso alcanza con la `r`.
> 2. `./estado.sh` da «Permission denied» si el archivo no tiene `x`, aunque tengas la `r`: para ejecutar un archivo, el kernel exige la `x`.
> 3. `$#` no cuenta `$0`: con `./estado.sh /srv/ferreteria` vale 1, y con `./estado.sh` solo, 0.
> 4. Para recorrer una carpeta sirve `for f in $(ls /srv/ferreteria)`: `ls` escribe un nombre por línea, y cada nombre llega entero a `f`.
> 5. `"$carpeta"/*` no incluye los nombres que empiezan con punto: para verlos hace falta `ls -a`, `find` o la opción `dotglob`.
> 6. Si el script termina con `echo "Listo"` y no llama a `exit`, sale con 0 aunque un `stat` anterior haya fallado: queda el código del último comando.
> 7. Si `[ -d "$1" ]` da falso, la carpeta no existe: el script puede escribir «no existe» con seguridad y terminar con `exit 1`.
> 8. Con los avisos escritos con `echo ... >&2`, `./estado.sh /srv/ferreteria > informe.txt` los deja en la pantalla y no en el informe.
> 9. Con `sudo`, `[ -r "$archivo" ]` contesta por la persona que escribió `sudo`, que queda guardada en `SUDO_USER`.

Tomás va a usar esta guía para el informe de mañana: lo que no corrijas, lo va a creer.
