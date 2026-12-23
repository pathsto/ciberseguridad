# Un comando, varios cambios

## El servidor que nadie puede repetir

Caso ficticio. El sobrino de Marta montó el sábado un servidor en una máquina virtual para que la ferretería consulte la lista de precios desde un navegador. El lunes, Marta le pregunta qué le hizo a la máquina. «Instalé nginx y toqué la configuración», contesta. ¿Qué configuración? ¿Qué había antes? ¿Cómo se vuelve atrás? No se acuerda.

Un **servidor de base** es una instalación chica y conocida: el sistema recién instalado más una lista corta de cambios, cada uno con su motivo. Lo que la hace conocida es la lista. En esta clase la vas a llevar en un **registro**, con una entrada por cambio y seis datos en cada una:

1. **Qué y para qué**, en una línea.
2. **Cómo estaba antes**: el valor anterior, o «no existía».
3. **El comando exacto**, o el archivo y las líneas que cambiaste.
4. **Qué cambió de verdad**, según una comparación y no según tu intención.
5. **Cómo se comprueba** que funciona, y qué dio.
6. **Cómo se deshace**.

El segundo dato es el que más se olvida y el que después puede ser imposible de conseguir: una vez que cambiaste el valor, el anterior puede no estar en ninguna otra parte.

## La foto de antes

Para saber qué cambió hace falta algo con qué comparar. Estos cinco listados, guardados en archivos antes de tocar nada, son la foto. Los comandos completos están en la práctica.

| Archivo | Qué guarda | Qué no ve |
| --- | --- | --- |
| `paquetes.txt` | Cada paquete instalado, con su versión y su estado | Lo que se cambia a mano, sin instalar nada |
| `arranque.txt` | Qué unidades de systemd están habilitadas para arrancar, entre ellas los servicios | Si ahora están andando, y lo que arranca porque otra unidad lo pide |
| `puertos.txt` | En qué direcciones y puertos se aceptan conexiones TCP, como las de esta clase | Qué contesta el programa que está atrás |
| `etc-contenido.txt` | Un hash SHA-256 de cada archivo de `/etc` | Permisos, dueños y enlaces |
| `permisos.txt` | Permisos, dueño, grupo y enlaces de `/etc`, `/srv` y `/usr/local` | El contenido de los archivos |

Cuatro palabras de la tabla:

- Un **servicio** es un programa que corre de fondo, sin terminal. En Debian los arranca y los para **systemd**, el proceso 1, y se manejan con el comando `systemctl`.
- Una **unidad** es cada cosa que maneja systemd: un servicio es un tipo de unidad.
- Un **puerto** es un número con el que el kernel (el núcleo del sistema operativo) decide a qué programa le entrega una conexión. Va junto a una dirección: `127.0.0.1:8080` acepta solo conexiones hechas desde la misma máquina; `0.0.0.0:80`, las que lleguen por cualquier dirección IPv4 que tenga la máquina, y `[::]:80`, lo mismo con IPv6.
- Un **hash** (huella) es un número calculado con el contenido de un archivo. Si cambia una letra, cambia el hash.

Después de cada cambio se saca otra foto y se comparan con `diff`. Las líneas con `<` están solo en la primera y las que tienen `>`, solo en la segunda. Si las dos son iguales, `diff` no escribe nada y sale con 0; si hay diferencias, sale con 1.

## Un caso resuelto: instalar nginx

nginx es un servidor web: recibe pedidos y contesta con archivos. El sobrino, esta vez con foto, escribe un solo comando, `sudo apt install nginx`, y compara.

**Listado de ejemplo**, armado con el contenido de los paquetes `nginx` y `nginx-common` 1.26.3-3+deb13u12 de Debian 13. No es la salida de una máquina: con las actualizaciones de seguridad podés ver una versión posterior. Está recortado, sin los números de línea que escribe `diff`, y los hashes muestran solo los primeros doce caracteres.

```text
paquetes.txt
> ii  nginx 1.26.3-3+deb13u12
> ii  nginx-common 1.26.3-3+deb13u12
arranque.txt
> nginx.service
puertos.txt
> 0.0.0.0:80
> [::]:80
etc-contenido.txt
> c66fbe205bf4  /etc/nginx/nginx.conf
> ce0901350a02  /etc/nginx/sites-available/default
  (y otros 15 archivos)
permisos.txt
> lrwxrwxrwx root root /etc/nginx/sites-enabled/default /etc/nginx/sites-available/default
  (y muchas líneas más)
```

Un comando, cinco cambios:

1. **Entraron dos paquetes**, no uno. `nginx` trae el programa; `nginx-common`, la configuración y el archivo que le explica a systemd cómo arrancarlo.
2. **El servicio va a arrancar solo** cada vez que se encienda la máquina. Nadie lo pidió: lo hace el script de instalación del paquete.
3. **Hay un programa que ya acepta conexiones** en el puerto 80, por todas las direcciones de la máquina. Tampoco lo pidió nadie.
4. **Hay 17 archivos nuevos en `/etc`**.
5. **Hay un sitio de ejemplo activo**, por un enlace simbólico como los de la clase 8.

La entrada del registro queda así:

| Dato | Entrada 2 |
| --- | --- |
| Qué y para qué | Instalar nginx, para servir la lista de precios |
| Antes | Sin nginx; nada aceptaba conexiones en el puerto 80 |
| Comando | `sudo apt install nginx` |
| Qué cambió | Dos paquetes, 17 archivos en `/etc`, arranque automático, puerto 80 abierto en todas las direcciones, sitio `default` activo |
| Comprobación | `curl -i http://127.0.0.1/` contesta `200` |
| Cómo se deshace | `sudo apt purge nginx nginx-common`, y comparar con la foto de antes |

La última fila nombra los dos paquetes por una razón. `apt remove` saca el programa y deja la configuración. `apt purge` borra también la configuración, pero **de los paquetes que nombrás**, y acá la configuración es de `nginx-common`. Tampoco es una vuelta exacta: ese `purge` borra la carpeta `/etc/nginx` entera, con lo que hayas agregado vos, y deja en `/var/www/html` una página que el paquete había creado. Por eso la entrada termina en «comparar».

## Una copia no es un registro

VirtualBox puede guardar el estado completo de la máquina en una **snapshot** (instantánea) y volver a él. Sirve como red de seguridad, pero no explica qué cambió. Además, al restaurarla se pierde todo lo que se hizo después, incluidos los archivos nuevos. Si el registro vive solo adentro de la máquina virtual, se va con ellos: guardá una copia afuera.

> **Fuente:** los scripts de instalación, la diferencia entre eliminar y purgar un paquete y la lista de archivos de configuración, adaptado de §5.2, «Metainformación de un paquete», de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.package-meta-information.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es); cambios: resumen y ejemplo propio. Qué traen, qué activan y qué borran `nginx` y `nginx-common`, del contenido de [esos paquetes en Debian 13](https://packages.debian.org/trixie/nginx), leído sin instalarlos. `remove` y `purge`, de [apt-get(8)](https://manpages.debian.org/trixie/apt/apt-get.8.en.html); los códigos de `diff`, de [diff(1)](https://manpages.debian.org/trixie/diffutils/diff.1.en.html). Qué guarda y qué pierde una snapshot, de «Snapshots» en el [manual de VirtualBox](https://www.virtualbox.org/manual/topics/working-with-vms.html#ct_snapshots). Las páginas de manual y el manual de VirtualBox solo se enlazan. El caso, la tabla de fotos y el registro son propios.
