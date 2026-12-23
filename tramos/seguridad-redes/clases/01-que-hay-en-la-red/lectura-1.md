# Quién puede llegar a cada servicio

## La lista de la que sale todo lo demás

Caso ficticio. Una estación de anillado de aves tiene un servidor, `fichas`, con los registros de cada pájaro. Lo cuida Vera. Cuando preguntan «¿está protegido?», la primera respuesta útil no es una regla ni un programa. Es una lista con cuatro datos por renglón:

| Equipo | Servicio | Quién lo usa | Dueño |
| --- | --- | --- | --- |
| `fichas` | la página de consultas | las cuatro personas que anillan | Vera |

Eso es un **inventario** (*inventory*). Un **servicio** es un programa que espera pedidos de otros. El **dueño** (*owner*) es quien decide si algo sigue, se cambia o se apaga; puede no ser quien lo usa.

Sin la lista no se puede proteger bien nada: nadie actualiza un equipo que no figura ni revisa un programa que no sabe que tiene. La lista empieza por preguntarle a cada equipo qué está esperando.

## Preguntarle a un equipo

En Linux se usa `ss`, que muestra los **sockets**: los puntos por los que los programas mandan y reciben. En `fichas`, Vera escribe:

```sh
sudo ss -ltunp
```

Son cinco opciones juntas:

| Opción | Qué pide |
| --- | --- |
| `-l` | Solo los sockets que escuchan, es decir, los que esperan. Sin ella, `ss` los deja afuera |
| `-t` | Los de TCP |
| `-u` | Los de UDP |
| `-n` | Los puertos en número: `22` y no `ssh` |
| `-p` | Qué programa usa cada socket |

El `sudo` está por `-p`. Con un usuario común los puertos aparecen igual, pero la columna del programa queda vacía en los que son de otro usuario. Un casillero vacío quiere decir «no me lo mostró», no «no hay programa».

## Un caso resuelto

Listado inventado, con el formato de `ss` en Debian 13. Saqué las columnas de las colas:

```text
Netid State  Local Address:Port Peer Address:Port Process
tcp   LISTEN       0.0.0.0:22        0.0.0.0:*    users:(("sshd",pid=690,fd=6))
tcp   LISTEN     127.0.0.1:5432      0.0.0.0:*    users:(("postgres",pid=845,fd=6))
tcp   LISTEN  192.168.50.10:873      0.0.0.0:*    users:(("rsync",pid=790,fd=5))
tcp   LISTEN             *:80              *:*    users:(("apache2",pid=812,fd=4))
tcp   LISTEN          [::]:22           [::]:*    users:(("sshd",pid=690,fd=7))
```

La columna que decide es `Local Address`: **en qué dirección** espera el programa. El puerto dice a qué puerta hay que golpear; la dirección, desde dónde se puede llegar a esa puerta.

- **`127.0.0.1:5432`** es la dirección que cada máquina usa para hablar consigo misma (*loopback*). Solo llegan programas del propio `fichas`. En IPv6 es `[::1]`.
- **`0.0.0.0:22`** quiere decir «cualquier dirección IPv4 que tenga esta máquina». Se alcanza desde afuera. **`[::]:22`** es lo mismo con IPv6.
- **`*:80`** es un solo socket que acepta por IPv6 y también por IPv4. Se alcanza desde afuera por las dos.
- **`192.168.50.10:873`** es la dirección de `fichas` en su red. No es «todas», pero se alcanza desde afuera igual: cualquier equipo que llegue a esa dirección puede probar.

En el inventario, entonces, hay cuatro servicios y no cinco: `sshd` escucha en dos direcciones y es el mismo. Tres se alcanzan desde la **red**. Uno, `postgres`, es **local**.

¿Y `Peer Address`? Dice con quién está hablando el socket. En uno que espera todavía no hay nadie, y aparece un asterisco como puerto. No es un permiso.

## Lo que este listado no dice

- **Si alguien lo usa.** Un programa puede esperar años sin que nadie le hable.
- **Si algo lo frena en el camino.** Un filtro en el equipo o en el router puede cortar el pedido antes. `ss` muestra que el programa espera, no que el pedido llegue.
- **Qué hay en los demás equipos.** Cada máquina cuenta lo suyo, en ese momento.

> **Fuente:** las opciones y que sin `-l` los sockets que escuchan no aparecen, de [ss(8)](https://man7.org/linux/man-pages/man8/ss.8.html), en inglés. Qué son `0.0.0.0` y `127.0.0.1`, de [ip(7)](https://man7.org/linux/man-pages/man7/ip.7.html). El manual no explica el `*` ni la columna vacía. Lo primero se lee en el [código de `ss`](https://github.com/iproute2/iproute2/blob/v6.15.0/misc/ss.c); lo segundo se comprobó en Debian 13 al preparar la clase. Solo se enlazan. El caso, el listado y las tablas son propios.
