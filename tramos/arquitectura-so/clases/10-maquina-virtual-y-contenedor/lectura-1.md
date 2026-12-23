# Mismo kernel, otros archivos

## El programa de etiquetas

Caso ficticio. El sobrino de Marta encontró un programa para imprimir las etiquetas de precios de la ferretería. Se distribuye como **imagen de contenedor** (*container image*): un paquete con el programa y todos los archivos que necesita para correr. Antes de llevarlo a la máquina virtual de la ferretería, lo prueba en su computadora, que tiene Ubuntu 26.04 y Docker.

`docker run` crea un **contenedor** (*container*) a partir de una imagen y corre adentro el comando que se le pasa; `--rm` lo borra cuando el comando termina y `--network none` lo deja sin red, que estas pruebas no necesitan. El sobrino le hace las mismas dos preguntas a su computadora y a dos contenedores, uno hecho con la imagen de Alpine Linux y otro con la de Debian 13 (`trixie` es el nombre de Debian 13). Las salidas de esta clase son de pruebas propias, con Docker 29.1:

```text
$ uname -r
7.0.0-48-generic
$ head -2 /etc/os-release
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
$ docker run --rm --network none alpine:3.22 sh -c 'uname -r; head -2 /etc/os-release'
7.0.0-48-generic
NAME="Alpine Linux"
ID=alpine
$ docker run --rm --network none debian:trixie sh -c 'uname -r; head -2 /etc/os-release'
7.0.0-48-generic
PRETTY_NAME="Debian GNU/Linux 13 (trixie)"
NAME="Debian GNU/Linux"
```

Los tres dicen un nombre distinto, y los tres muestran el mismo kernel. ¿Qué sistema operativo usa cada contenedor?

## Dos preguntas distintas

Las dos líneas no le preguntan lo mismo a la misma cosa:

- `uname -r` hace la llamada al sistema `uname`, que le pide al kernel que está corriendo su nombre y su versión. Como viste en la clase 7, una llamada al sistema la atiende el kernel. En la computadora corre uno solo, el de Ubuntu, y es el que contesta, también cuando la llamada sale de un contenedor.
- `/etc/os-release` es un archivo, con el nombre y la versión de la distribución. Cada contenedor ve los archivos de su imagen: el de Alpine lee el `/etc/os-release` de Alpine, y el de Debian, el de Debian.

Por eso «qué sistema operativo usa» tiene dos respuestas. Los programas, las bibliotecas y los archivos de configuración, la **parte del sistema que corre en modo usuario**, salen de la imagen. El kernel es el de la máquina donde corre el contenedor. Debian 13 trae kernels de la serie 6.12; el contenedor de Debian muestra `7.0.0-48-generic`, que no es uno de ellos: es el de Ubuntu.

Una máquina virtual es otra cosa. En la clase 3 viste que arranca un sistema operativo completo, con su propio kernel, sobre el hardware que simula el hipervisor: `uname -r` adentro muestra el kernel del guest (la máquina virtual), no el del host (la computadora real). Un contenedor no arranca nada: es un proceso de la máquina, con sus archivos y su vista aparte. Por eso arranca en alrededor de un segundo.

| Dónde corre el programa | Qué kernel atiende sus llamadas | De dónde sale `/etc/os-release` | Qué arranca al empezar |
| --- | --- | --- | --- |
| En la computadora con Ubuntu | El de Ubuntu (7.0) | De Ubuntu | Nada: es un proceso más |
| En un contenedor de Alpine | El de Ubuntu (7.0) | De la imagen de Alpine | Nada: es un proceso más |
| En un contenedor de Debian 13 | El de Ubuntu (7.0) | De la imagen de Debian | Nada: es un proceso más |
| En una máquina virtual con Debian 13 | El de Debian, de la serie 6.12, que arrancó la máquina virtual | Del disco de la máquina virtual | Un sistema completo, con su kernel |

## Un caso resuelto: la misma tarea en cuatro lugares

Caso ficticio. En la ferretería, la computadora de Marta tiene Windows 11. Ahí corre VirtualBox, y en VirtualBox, la máquina virtual con Debian 13 de la clase 3. El sobrino quiere instalar Docker en esa máquina virtual y correr el programa de etiquetas en un contenedor hecho con la imagen de Alpine. ¿Qué kernel atiende cada programa?

```mermaid
flowchart TB
  accTitle: Qué kernel usa cada capa en la computadora de la ferretería
  accDescr: De abajo hacia arriba: el hardware de la computadora; Windows 11 con su kernel, donde corren los programas de Windows y VirtualBox; la máquina virtual, que arranca Debian 13 con su propio kernel Linux; Docker dentro de la máquina virtual, y el contenedor de etiquetas, que trae los archivos de Alpine y usa el kernel de Debian de la máquina virtual.
  C["Contenedor de etiquetas: archivos de Alpine, sin kernel propio"] --> D["Debian 13 en la máquina virtual: su kernel Linux, con Docker"]
  D --> V["VirtualBox: el hipervisor"]
  W["Programas de Windows"] --> N["Windows 11: su kernel"]
  V --> N
  N --> H["Hardware de la computadora"]
```

1. **Los programas de Windows** hacen sus llamadas al kernel de Windows.
2. **La máquina virtual** arrancó su propio kernel, el de Debian. Los programas de Debian le hacen las llamadas a ese kernel, que corre sobre el hardware que simula VirtualBox.
3. **El contenedor** corre dentro de la máquina virtual: es un proceso más de Debian, y sus llamadas las atiende el kernel de Debian, aunque su `/etc/os-release` diga Alpine. No puede usar el kernel de Windows: un contenedor de Linux hace llamadas al sistema de Linux, y necesita un kernel Linux.
4. **Si el sobrino corriera la misma imagen en su casa**, con Docker Desktop en Windows o en macOS, pasaría lo mismo por otro camino: Docker Desktop corre los contenedores de Linux dentro de una pequeña máquina virtual con Linux que administra él, porque el kernel de Windows o de macOS no es Linux. El kernel que contesta es el de esa máquina virtual.

La misma tarea, imprimir etiquetas, corre con los mismos archivos de Alpine en todos lados: lo que cambia de un lugar a otro es qué kernel la atiende.

> **Fuente:** que una máquina virtual arranca un sistema operativo completo con su kernel, que los contenedores de una máquina comparten su kernel y arrancan en alrededor de un segundo, y que Docker Desktop corre los contenedores de Linux en una máquina virtual con Linux, de la sección «Containers versus virtual machines» de [What is a container?](https://docs.docker.com/learn/content/what-is-a-container/), de Docker, que solo se enlaza (Apache 2.0, que no es una de las licencias que este repo permite adaptar). Que un contenedor corre la parte en modo usuario de un sistema operativo y una máquina virtual un sistema completo con su kernel, adaptado de las filas «Operating system» y «Guest compatibility» de [Containers vs. virtual machines](https://learn.microsoft.com/en-us/virtualization/windowscontainers/about/containers-vs-vm), de Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es); cambios: traducción, resumen y ejemplo propio. Que Debian 13 trae los kernels de la serie 6.12, de §2.2.10, «Desktops and well known packages», de las [notas de publicación de Debian 13](https://www.debian.org/releases/trixie/release-notes/whats-new.en.html), que solo se enlazan (GPL 2). Que `uname` devuelve el nombre y la versión del kernel que corre, de [uname(2)](https://man7.org/linux/man-pages/man2/uname.2.html), y que `/etc/os-release` identifica el sistema operativo, de [os-release(5)](https://man7.org/linux/man-pages/man5/os-release.5.html); las páginas de manual solo se enlazan. El caso, el diagrama, la tabla y las salidas (de pruebas propias) son propios.
