# Una resolución de referencia

Esta resolución se armó con la documentación, el código fuente de nginx y el contenido de los paquetes de Debian 13. **No se corrió en una máquina virtual.** Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Un lugar para cada cosa

| Cosa | Lugar | Por qué |
| --- | --- | --- |
| Configuración de nginx | `/etc/nginx` | Configuración de esta máquina |
| Lista de precios | `/srv/ferreteria/precios` | Datos que el servidor entrega |
| Script propio | `/usr/local/bin` | Lo instalás vos, fuera de los paquetes |
| Log de los pedidos | `/var/log/nginx` | Cambia solo mientras el servicio anda |
| Programa nginx | `/usr/sbin` | Lo trae el paquete |
| Tu nota | Tu carpeta en `/home`, con copia fuera de la máquina | Es tuya, no del servidor |

El libro explica que todo cuelga de un solo árbol y que `mount` agrega otro sistema de archivos en una carpeta de ese árbol. **No** dice qué va en `/etc` o en `/srv`: no confirma ninguna de las seis respuestas. Eso es una convención, y la cuenta el manual de Debian. Decir que el libro lo confirma es el error más común acá.

En la salida de `mount` de §39.17, `/srv` no figura como punto de montaje: está en el mismo sistema de archivos que `/`, en `/dev/sda1`. En una instalación de Debian con todo en una partición, `findmnt -T /srv` también muestra el montaje de `/`.

## 2. El punto de partida

**La entrada 0.** El historial de `apt` muestra qué paquetes se pidieron y cuándo; `getent`, las cuentas; `ls`, los scripts instalados. Lo que no aparece en ninguna salida son los cambios hechos a mano sobre archivos y carpetas: un `chmod`, un `chown`, una línea editada en `/etc`. Si no los anotaste, la respuesta honesta es «no lo puedo reconstruir», y es un buen resultado: te dice desde qué momento es confiable tu registro.

**El método.** Dos fotos seguidas sin cambios tienen que dar iguales: `diff` no escribe nada y sale con 0. Si aparece una diferencia, algo cambia solo o el comando no ordena igual las dos veces. Sin esta prueba, más adelante le atribuirías esa diferencia a tu cambio.

**Una cosa de cada foto**, para la vía sin máquina virtual. Hay otras respuestas válidas:

| Foto | Muestra | No muestra |
| --- | --- | --- |
| `paquetes.txt` | Instalar `curl` | Una línea editada en `nginx.conf` |
| `arranque.txt` | `systemctl disable nginx` | `systemctl stop nginx` |
| `puertos.txt` | Un servicio que empieza a escuchar | Que un sitio publique otra carpeta por el mismo puerto |
| `etc-contenido.txt` | Una línea editada en `nginx.conf` | Un `chmod` a ese archivo |
| `permisos.txt` | Un `chmod` en `/srv` | Una línea cambiada en `lista.txt` |

## 3. Tres cambios, tres entradas

| Cambio | paquetes | arranque | puertos | etc-contenido | permisos |
| --- | --- | --- | --- | --- | --- |
| curl | Entra `curl` con sus bibliotecas | Igual | Igual | Cambia `ld.so.cache`; puede entrar `/etc/ldap/ldap.conf` | Puede entrar `/etc/ldap` |
| nginx | Entran `nginx` y `nginx-common` | Entra `nginx.service` | Entran `0.0.0.0:80` y `[::]:80` | Entran 17 archivos | Entran esos archivos, sus carpetas y enlaces |
| El sitio | Igual | Igual | Salen los dos del 80, entra `127.0.0.1:8080` | Entra `sites-available/ferreteria` | Entran el archivo y su enlace, sale el enlace `default` |

- **curl** parecía «solo un programa» y tocó `/etc`. Cuáles bibliotecas entran depende de lo que ya tenías: si en tu máquina son menos que en el listado, no es un error.
- **nginx:** el proceso principal es el que tiene como padre (`PPID`) el 1, y corre como root. Los workers corren como `www-data`; puede haber uno por CPU.
- **Antes del reload**, el 8080 no acepta conexiones y el 80 sigue contestando, aunque los archivos ya digan otra cosa. Después del reload se invierte. Ese par de pruebas es el que muestra la diferencia entre escrito y cargado.
- **El sitio de ejemplo** desaparece en `permisos.txt`, porque lo que se borró es un enlace. `etc-contenido.txt` no lo ve. `puertos.txt` muestra la consecuencia.

**Los cuatro pedidos.** `/lista.txt` da 200. `/nada.txt` y `/sueldos.txt` dan 404: nginx los busca adentro de `precios`, y ahí no están. `/` da 403, y tampoco es por permisos: el log dice `directory index of ... is forbidden`, porque se pidió una carpeta sin página de inicio. Ninguno de los tres que fallan se debe a permisos; en ese caso el log diría `(13: Permission denied)`.

**Las entradas 1 a 3:**

| Dato | 1. curl | 2. nginx | 3. Sitio |
| --- | --- | --- | --- |
| Para qué | Probar el servidor desde la terminal | Servir la lista de precios | Publicar `precios` solo para la misma máquina |
| Antes | No estaba | Sin nginx; el 80 cerrado | Sitio `default` en el 80; el 8080 libre |
| Comando | `sudo apt install curl` | `sudo apt install nginx` | El archivo de cuatro líneas, `ln -s`, `rm` del enlace `default`, `nginx -t`, `reload` |
| Qué cambió | La fila de la tabla | La fila de la tabla | La fila de la tabla |
| Comprobación | `curl --version` | `curl -i http://127.0.0.1/` da 200 | El 8080 da 200 y el 80 no conecta |
| Se deshace con | `sudo apt purge curl` y `sudo apt autopurge`, mirando antes la lista de lo que va a sacar | `sudo apt purge nginx nginx-common` | Volver a crear el enlace `default`, borrar el de `ferreteria`, `nginx -t`, `reload` y borrar el archivo |

El orden inverso importa: si deshacés primero la 2, `/etc/nginx` se borra con tu sitio adentro. Y después de cada vuelta atrás se compara: `/var/www/html` queda aunque purgues los dos paquetes.

## 4. Que vuelva solo

| Momento | is-active | is-enabled | Pedido al 8080 |
| --- | --- | --- | --- |
| 1. Ahora | active | enabled | 200 |
| 2. Después de `disable` | active | disabled | 200 |
| 3. Después de reiniciar | inactive | disabled | No conecta |
| 4. Después de `start` | active | disabled | 200 |
| 5. Después de `enable` y reiniciar | active | enabled | 200 |

En el listado E, (x) es de los momentos 1 y 5, (y) del 3 y (z) del 2 y el 4.

Los momentos 2 y 4 dan lo mismo aunque en el medio la máquina se haya reiniciado. Para distinguirlos hay que mirar desde cuándo anda: `systemctl status nginx` muestra la hora en que arrancó, y `uptime`, cuánto hace que se encendió la máquina.

**El archivo roto.** `nginx -t` falla y dice el archivo y la línea. Marca la de la llave, no la de `root`, porque recién ahí nginx se da cuenta de que faltaba el punto y coma. El `reload` falla y el pedido sigue dando 200, con la configuración anterior. Si la máquina se reiniciara, nginx no arrancaría: `nginx.service` corre primero un `nginx -t`, y la configuración anterior ya no existe en ningún lado. El servicio diría `enabled` y `failed` a la vez.

La foto final tiene que dar igual que `3-sitio`, salvo quizás una línea de `permisos.txt`: el enlace `/etc/systemd/system/multi-user.target.wants/nginx.service`. Según el código de los paquetes, la instalación lo crea hacia `/lib/systemd/system/nginx.service` y `systemctl enable`, hacia `/usr/lib/systemd/system/nginx.service`. En Debian 13 `/lib` es un enlace a `/usr/lib`, así que los dos llevan al mismo archivo. Anotalo: es un cambio real del texto del enlace, sin efecto en el arranque. Cualquier otra diferencia hay que explicarla.

## 5. El registro de Iván

**Entrada por entrada.**

- **10:05, instalar nginx.** La sostienen `paquetes.txt` y los archivos de `/etc`. Está incompleta: no anota que el paquete habilita el arranque y abre el puerto 80. Y su vuelta atrás está mal: `purge nginx` no saca `nginx-common`, que es el dueño de `/etc/nginx`.
- **10:20, el sitio.** La evidencia la sostiene: el archivo, el enlace y `127.0.0.1:8081` en `puertos.txt`; el puerto 80 no figura, así que el sitio `default` ya no está cargado.
- **10:40, el puerto.** Está escrito, no cargado. El archivo dice 8082, pero a las 11:00 el que acepta conexiones es el 8081. `nginx -t` comprobó que el archivo se entiende, no que esté en uso. Faltó el `reload`.
- **10:55, el arranque.** El dato es cierto y la conclusión no. **Tendría que haber una diferencia y no la hay.** Instalar nginx agrega `nginx.service` a `arranque.txt`. Si no está, el servicio no quedó habilitado: lo más probable es que alguien haya corrido `disable` después de instalar. «Sin diferencias» era la señal de alarma.

**Lo que cambió y el registro no dice.**

- `nginx.service` no está habilitado.
- `turnos` tiene permisos 666: cualquier cuenta puede reescribir la configuración que nginx va a leer, como root, en el próximo `reload` o arranque. Un archivo creado con `sudo nano` queda normalmente en 644, como los demás.
- `fichas.txt` pasó de 640 a 644: ahora la lee cualquier cuenta de la máquina. No se publica por la web, porque el sitio busca en `publico`, pero ya no la protege nada más que eso.

**Si se corta la luz.** nginx no arranca, y no contesta ni en el 8081 ni en el 8082. Si solo se lo habilitara, sin tocar otra cosa, contestaría en el 8082.

**Hasta el plan, en orden.**

1. `cat /etc/nginx/sites-available/turnos`: con 666, alguien pudo haberlo cambiado. Acá dice lo que tiene que decir.
2. `sudo chmod 644 /etc/nginx/sites-available/turnos`. Antes: 666. Se comprueba con `ls -l`.
3. `sudo nginx -t` y `sudo systemctl reload nginx`. Se comprueba con dos pedidos: `curl -i http://127.0.0.1:8082/horarios.txt` da 200 y el del 8081 no conecta.
4. `sudo systemctl enable nginx`. Antes: no habilitado. Se comprueba con `is-enabled` y, si Nora está de acuerdo, reiniciando.
5. `fichas.txt`: antes de volver a 640, preguntarle a Nora si el cambio fue a propósito. Si no, `sudo chmod 640 /srv/turnos/fichas.txt`.

Cada paso lleva su entrada, con el valor de antes. Las entradas viejas **no se reescriben**: se agrega una que las corrige y dice por qué. También sirve hacer el paso 4 antes que el 3. Lo que no sirve es habilitarlo y darlo por terminado sin el `reload`: hasta el próximo reinicio seguiría contestando el 8081.

**Lo que no se puede saber.** Quién hizo los tres cambios sin anotar, a qué hora entre las 10:00 y las 11:00, y si fueron a propósito. Tampoco si alguien leyó `fichas.txt` mientras estuvo abierta, ni si cambió el contenido de algo en `/srv`: ninguna de las cinco fotos lo mira.

> **Fuente:** qué traen y qué activan los paquetes, del contenido de [nginx y nginx-common en Debian 13](https://packages.debian.org/trixie/nginx) y de [nginx.service](https://sources.debian.org/src/nginx/1.26.3-3+deb13u12/debian/nginx-common.nginx.service/); los mensajes y los códigos, del [código fuente de nginx 1.26.3](https://github.com/nginx/nginx/tree/release-1.26.3/src); `enable`, `disable` y `reload`, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html); hacia dónde apunta el enlace del arranque, del código de `deb-systemd-helper`, del paquete [init-system-helpers](https://packages.debian.org/trixie/init-system-helpers) 1.69~deb13u1, y del [código fuente de systemd 257](https://github.com/systemd/systemd/blob/v257/src/shared/install.c); el árbol y `mount`, de los §39.1 y §39.17 de [Operating Systems: Three Easy Pieces](https://pages.cs.wisc.edu/~remzi/OSTEP/file-intro.pdf). Todo eso solo se enlaza. El propósito de cada carpeta, de §B.2 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.filesystem-hierarchy.html), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). El razonamiento es propio.
