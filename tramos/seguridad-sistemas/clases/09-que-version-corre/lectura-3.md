# Si lo que corre ya es lo nuevo

## Un nombre y un archivo

Un **proceso** es un programa en ejecución. Cuando arranca, el sistema abre su archivo y se queda con él. No vuelve a buscarlo por el nombre.

En Linux, el nombre y el archivo son cosas distintas. El nombre es una entrada de la carpeta que lleva al archivo. Al actualizar, el archivo nuevo ocupa el nombre del anterior:

| Momento | `/usr/bin/ejemplo` lleva a | El proceso que ya corría usa |
| --- | --- | --- |
| Antes | El archivo viejo | El archivo viejo |
| Después de actualizar | El archivo nuevo | **El archivo viejo**, ya sin nombre |
| Después de reiniciar el proceso | El archivo nuevo | El archivo nuevo |

El archivo viejo no desaparece mientras un proceso lo tenga abierto. Por eso el programa sigue andando sin enterarse, y con el fallo adentro. En la fila del medio, el paquete dice «versión nueva», y es cierto. Lo que corre es la vieja.

## Dónde se ve

`/proc` es una carpeta que arma el kernel, el núcleo del sistema, con datos de cada proceso. Cada uno tiene la suya, con su número (**PID**). Dos archivos sirven acá:

- `/proc/PID/exe` lleva al programa que ese proceso está usando.
- `/proc/PID/maps` lista los archivos que tiene en su memoria. Ahí aparecen también las **bibliotecas**: código compartido que usan muchos programas, como `libc` o la de cifrado.

Si el archivo ya no tiene nombre, el kernel agrega `(deleted)` al final. Quiere decir «borrado», y acá es la pista:

```text
/proc/4120/exe -> '/usr/bin/ejemplo (deleted)'
```

Para ver los procesos de otra cuenta hace falta `sudo`.

## Las bibliotecas también

Un servidor web no trae su propio código de cifrado: usa el de una biblioteca, que es otro paquete. Si se arregla la biblioteca, el programa del servidor no cambió. Su `exe` va a estar bien y su `maps` va a decir `(deleted)`.

Por eso hay que mirar los dos. En la práctica vas a ver uno en orden y el otro no.

## Qué se hace

**Reiniciar el proceso.** En un servicio, `sudo systemctl restart nombre`: se corta un momento y arranca con los archivos de ahora. `reload` le pide al servicio que lea de nuevo su configuración, y no asegura que cambie de programa.

- `needrestart`, que se instala aparte, busca servicios que siguen con bibliotecas viejas. `sudo needrestart -r l` solo los lista, sin reiniciar nada.
- El **kernel** no se cambia mientras anda, en una instalación común: el nuevo se usa después de reiniciar la máquina.
- Un programa que arranca y termina, como `ls`, no necesita nada: la próxima vez ya abre el archivo nuevo.

Estos comandos salen de sus páginas de manual: [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html) y [needrestart(1)](https://manpages.debian.org/trixie/needrestart/needrestart.1.en.html). No los corrimos para esta clase. Lo que sí se probó, en Debian 13, es reemplazar un programa y una biblioteca, mirar `/proc` y arrancar de nuevo el proceso.

Después de reiniciar se vuelve a mirar. «Reinicié» es lo que hiciste; la salida de `/proc` es lo que pasó.

## Lo que esto no dice

- **Que no veas `(deleted)` no prueba que esté todo al día.** Dice que el proceso usa el archivo que tiene ese nombre ahora. Si ese archivo es una versión con el fallo, la respuesta a la segunda pregunta sigue siendo «no».
- **Un programa en Python o en otro lenguaje interpretado engaña:** su `exe` lleva al intérprete, no al `.py`. Que el intérprete esté al día no dice con qué versión del `.py` arrancó.

## Decidí vos

Caso ficticio. Es lunes. Tadeo actualizó la biblioteca de cifrado el viernes. El paquete figura en la versión que trae el arreglo. El servidor web arrancó hace dos meses, y su `/proc/PID/exe` lleva a `/usr/sbin/nginx`, sin nada más. Tadeo escribe en el parte: «servidor web, cubierto». ¿Qué le falta mirar y qué le puede dar? Pensalo antes del chequeo.

## Para llevarte

- Son tres preguntas: de dónde viene, si trae el arreglo y si es lo que corre. Cada una lleva su evidencia.
- La firma está en la lista; los hashes llevan de la lista al paquete. Eso dice de dónde viene, no que esté libre de fallos.
- El número del proyecto original no alcanza. Se compara la versión del paquete fuente con la fila de tu Debian, y compara `dpkg`.
- Un archivo nuevo en el disco no cambia lo que ya está corriendo. Se mira en `/proc`, el programa y las bibliotecas, y se reinicia.

> **Fuente:** qué muestran `exe` y `maps` y cuándo dicen `(deleted)`, de [proc_pid_exe(5)](https://manpages.debian.org/trixie/manpages/proc_pid_exe.5.en.html) y [proc_pid_maps(5)](https://manpages.debian.org/trixie/manpages/proc_pid_maps.5.en.html). Que un archivo sin nombre sigue existiendo mientras un proceso lo tenga abierto, de [unlink(2)](https://manpages.debian.org/trixie/manpages-dev/unlink.2.en.html). Que después de actualizar puede hacer falta reiniciar un servicio, de las [preguntas frecuentes de seguridad de Debian](https://www.debian.org/security/faq.es.html). Las opciones de `needrestart`, de [su página de manual](https://manpages.debian.org/trixie/needrestart/needrestart.1.en.html). Todas solo se enlazan; el texto y los casos son propios.
