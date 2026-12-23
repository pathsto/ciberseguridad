# Lo que sobra se apaga

## Tres preguntas por servicio

Con la lista de servicios hecha, cada uno pasa por tres preguntas, en este orden:

1. **¿Quién lo usa?** Se contesta con tareas, no con el nombre del programa: «la copia de cada noche», «el informe de fin de mes».
2. **Si nadie lo usa, ¿qué dice su dueño?** Que no figure en la lista de tareas puede querer decir que sobra o que la lista está incompleta.
3. **Si hace falta, ¿quién tiene que llegar?** Recién acá se piensa en una regla.

La segunda pregunta cuida de un error caro. Una lista hecha mirando una semana no muestra lo que pasa una vez por mes. Por eso las tareas se juntan preguntando por un año entero, y antes de apagar se le pregunta a quien decide.

## Por qué apagar va antes que la regla

Caso ficticio. En `fichas` apareció `*:9090`, un tablero de pruebas. Vera confirma que lo instaló para comparar programas y que no lo necesita nadie. Alguien propone: «Frenalo en el router y listo».

El router ve lo que cruza de una red a otra. Dos equipos de la **misma** subred se hablan sin pasar por él. Con esa regla, el tablero sigue esperando a `camara-1`, a `camara-2` y a cualquiera que se enchufe ahí. Además sigue siendo un programa que alguien tiene que actualizar.

Apagado, en cambio, no atiende a nadie, venga de donde venga. Y no hay una regla más que mantener.

La guía de servidores del NIST lo dice con más detalle: quitar los servicios que no hacen falta y, si no se pueden quitar, deshabilitarlos. Cada servicio es otro camino posible para quien ataca. Prefiere quitar a deshabilitar, porque lo deshabilitado se puede volver a prender por error.

¿Y si no conseguís a su dueño y te preocupa? Una regla provisoria sirve mientras tanto, con fecha para revisarla. No reemplaza la respuesta.

## Cómo se apaga, y cómo se comprueba

En un Debian con systemd, el programa que arranca y para los servicios, el del tablero ficticio se apagaría así:

```sh
sudo systemctl disable --now tablero
sudo ss -ltunp
```

`disable` evita que arranque solo la próxima vez y `--now` además lo para ahora. Para volver atrás: `sudo systemctl enable --now tablero`. Anotá ese comando **antes** de apagar.

El segundo comando es la comprobación. No alcanza con que el primero termine sin quejarse: a veces otra pieza del sistema vuelve a arrancar el servicio. Lo que se mira es que `ss`, **en ese equipo**, ya no muestre el puerto. Después de un tiempo sin reclamos, se desinstala.

## Leer un intento de conexión

Desde otro equipo se puede probar un puerto TCP con `nc`:

```sh
nc -nvz -w 3 192.168.50.10 9090
```

`-n` es no buscar nombres, `-v` contar qué pasa, `-z` conectar sin mandar datos y `-w 3` esperar hasta tres segundos. Hay tres finales:

| Dice | Qué pasó | Qué no prueba |
| --- | --- | --- |
| `succeeded!` | La conexión se abrió | Que alguien lo use |
| `Connection refused` | Llegó un rechazo: lo más común es que nadie escuche en esa dirección | Que el servicio no exista: puede esperar solo en `127.0.0.1` |
| `timed out` | No volvió nada a tiempo | Que esté apagado: un filtro que descarta se ve igual |

Se prueba solo en equipos propios o con permiso escrito.

## Decidí vos

Caso ficticio. En `fichas` quedan estos, después de hablar con Vera:

- `127.0.0.1:631`, la cola de impresión. No hay impresora.
- `192.168.50.10:873`, la copia. La usa otro equipo, una vez por mes.
- `*:9090`, el tablero. Nadie.

Antes del chequeo, escribí qué hacés con cada uno y cuál va primero. Después compará: el 9090 va primero, porque sobra y se alcanza desde la red. El 631 también sobra y va después: es local. El 873 se queda, porque tiene una tarea; lo que sigue es limitar quién llega.

## Para llevarte

- Un inventario dice equipo, servicio, quién lo usa y dueño. Lo que no está ahí no lo cuida nadie.
- La dirección en la que escucha un programa dice desde dónde se lo puede alcanzar; no dice si alguien lo usa.
- Un equipo que falta en el plano se encuentra cruzando fuentes, y se compara por MAC. Su nombre no prueba qué es.
- Lo que no hace falta se apaga, con su dueño de acuerdo y mirando `ss` después. La regla es para lo que queda.

> **Fuente:** quitar o deshabilitar lo que no hace falta, por qué y en qué orden de preferencia, del §4.2.1 de la guía [SP 800-123](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-123.pdf), de Karen Scarfone, Wayne Jansen y Miles Tracy, del NIST, dominio público, parafraseado y traducido. `disable`, `--now` y el aviso de que otra unidad puede volver a activar un servicio, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html). Las opciones de `nc`, de [nc_openbsd(1)](https://manpages.debian.org/trixie/netcat-openbsd/nc_openbsd.1.en.html). Los dos manuales, solo enlace. Los tres mensajes son los que dio `nc` en Debian 13. El caso y las tablas son propios.
