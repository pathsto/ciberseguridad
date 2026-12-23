# El código dice que falló; el mensaje, dónde

## Un número para cada final

Cuando un programa termina, le devuelve al que lo llamó un número: su **código de salida** o estado de salida (*exit status*). Por convención, 0 quiere decir que terminó bien y cualquier otro, que algo salió mal. En Bash queda en `$?`, y dura poco: el comando siguiente lo reemplaza por el suyo.

Un número alcanza para saber **si** seguir. Para saber **dónde** falló hay que juntar dos cosas: quién lo devolvió y qué dijo antes. Con los scripts del servidor, los casos son estos:

| Código | Quién lo pone | Qué quiere decir |
| --- | --- | --- |
| 0 | El script | Llegó al final. Vale lo que **ese** script comprueba, no más |
| 1 | El script | Falta un requisito o falló un paso. Cuál, lo dice el mensaje |
| 2 | El script | Lo llamaron mal: no llegó a mirar nada |
| 126 | Bash | Encontró el archivo y no lo pudo ejecutar |
| 127 | Bash | No encontró ningún comando con ese nombre |

El 1 y el 2 los eligió quien escribió los scripts. El 126 y el 127 son de Bash. Cuando lo que no pudo ejecutar o no encontró es el script que llamaste, **no corrió ninguna línea** suya: ni comprobó ni cambió nada. Si el mensaje dice `line` y un número, el script sí había empezado, y lo que falló es algo que llamó desde ahí.

Ese es un tropiezo típico de una máquina nueva: según cómo se copien, los scripts llegan sin el permiso `x`. La salida, de una prueba propia:

```text
$ ./2-sitio.sh /tmp/otra 8080; echo "salida: $?"
bash: ./2-sitio.sh: Permission denied
salida: 126
```

`Permission denied` habla del script, no de `/etc/nginx`. Se arregla con `chmod u+x`, y es un paso más para la hoja.

## Los códigos se tapan entre sí

Hay tres lugares donde el número que ves no es el que buscabas:

1. **Adentro de un script.** Si falta el programa `nginx`, `nginx -t` da 127, pero la línea dice `nginx -t || exit 1`: el script sale con 1. La causa queda en el mensaje, `nginx: command not found`.
2. **Con `sudo` adelante.** `sudo` devuelve el código del programa que corrió. Pero si no lo pudo ejecutar, o si la contraseña está mal, sale con 1. Ahí un 1 no prueba que el script haya empezado: buscá una línea que sea suya. Si al script le falta la `x`, con `sudo` no vas a ver un 126, sino `sudo: ./2-sitio.sh: command not found` y un 1, aunque el archivo esté. Miralo con `ls -l`.
3. **Entre varios comandos.** `a; b; c; echo $?` muestra el código de `c` y nada más, y corre `b` aunque `a` haya fallado. Con `a && b && c`, cada uno corre solo si el anterior salió con 0: la cadena se corta en el primero que falla y `$?` es el de ese.

Por eso conviene correr los scripts de a uno, cada uno con su `echo "salida: $?"` pegado, y anotar los dos datos: el código y el último mensaje.

## Para completar: el 1 sin red

Caso ficticio. En la segunda máquina, el cable de red virtual quedó desconectado. El sobrino corre el 1. **Listado de ejemplo**, armado con el código fuente de apt 3.0.4, la versión de Debian 13; no es la salida de una máquina:

```text
$ sudo ./1-paquetes.sh; echo "salida: $?"
(recortado)
W: Some index files failed to download. They have been ignored, or old ones used instead.
(recortado)
E: Unable to fetch some archives, maybe run apt-get update or try with --fix-missing?
salida: 1
```

El script tiene dos pasos, cada uno con su corte:

```bash
apt-get update || exit 1
apt-get install -y --no-upgrade nginx curl || exit 1
```

La `W` es un aviso (*warning*) y la `E`, un error. Un problema pasajero de red en `update` deja un aviso, y el comando sale con 0. `install` sale con 100, y el `|| exit 1` lo convierte en 1.

El sobrino concluye: «Falló la instalación, así que nginx no está en los repositorios». Completá: el paso que cortó es …, la causa ya se veía en …, y lo que hay que arreglar es … . El chequeo lo pregunta.

En la primera máquina este paso salía siempre con 0, porque los paquetes ya estaban. Ese 0 no decía nada de la red.

> **Fuente:** qué es el código de salida, qué devuelve `exit`, y cómo funcionan `&&` y `||`, adaptado de [Bash Shell Scripting/Exit Status](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Exit_Status), de los autores de Wikilibros, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y ejemplos propios. El 126 y el 127, de «EXIT STATUS» en [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html); los códigos de `sudo`, de «EXIT VALUE» en [sudo(8)](https://manpages.debian.org/trixie/sudo/sudo.8.en.html), y su mensaje cuando falta la `x`, que no se corrió, de [goodpath.c](https://github.com/sudo-project/sudo/blob/v1.9.16p2/plugins/sudoers/goodpath.c) y [sudoers.c](https://github.com/sudo-project/sudo/blob/v1.9.16p2/plugins/sudoers/sudoers.c), de la versión de Debian 13; el 100 y `--error-on=any`, que hace que `update` falle también con problemas pasajeros, de [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html); los dos mensajes, de [update.cc](https://sources.debian.org/src/apt/3.0.4/apt-pkg/update.cc/) y [private-install.cc](https://sources.debian.org/src/apt/3.0.4/apt-private/private-install.cc/). Todo eso solo se enlaza. El caso y la tabla son propios.
