# Cuando una regla entrega más de lo que dice

## sudo mira el pedido, no lo que pasa después

`sudo` decide una sola vez, antes de arrancar el programa. Compara el pedido con las reglas y, si pasa, lo deja correr. Desde ahí el programa hace lo que sabe hacer, con la cuenta que le prestaron. Por eso una regla corta puede entregar mucho, y para revisarla conviene hacerle tres preguntas:

1. **¿Qué otros pedidos coinciden** con lo que está escrito?
2. **¿Qué más sabe hacer** el programa, una vez abierto?
3. **¿Quién puede cambiar** lo que se va a ejecutar?

## Primera pregunta, resuelta: el comodín

Un comodín (*wildcard*) es un signo que reemplaza a otros. En los argumentos de una regla, `*` coincide con cualquier texto, también con espacios y con barras. Mirá esta regla de ejemplo, para que una persona lea los pedidos de la semana:

```text
rocio ALL=(root) /usr/bin/cat /srv/pedidos/semana*
```

Quien la escribió pensaba en `semana-32.txt` y `semana-33.txt`. Pero `cat` acepta varios archivos, uno detrás de otro. El `*` también coincide con un espacio y con el nombre de un segundo archivo, que puede estar en cualquier carpeta. La regla dice «los pedidos de la semana» y entrega la lectura de todo el equipo.

¿Cómo se corrige? Escribiendo el nombre exacto. O sin `sudo`: si Rocío solo tiene que leer una carpeta, alcanza con un permiso de lectura para su grupo. La mejor regla de sudo a veces es ninguna.

## La negación no resta

Otra forma que parece prudente es dar todo y sacar lo peligroso. El signo `!` niega:

```text
rocio ALL=(root) ALL, !/usr/bin/bash
```

La negación nombra **una ruta**. El mismo programa, copiado con otro nombre, ya no coincide con ella y sí con `ALL`. Además, hay muchos otros programas que pueden abrir una shell. El manual de `sudoers` dice que restarle comandos a `ALL` en general no sirve, y ANSSI pide no usar negaciones (R42). Se arregla al revés: en lugar de una lista de lo prohibido, una lista de lo permitido.

## Segunda pregunta, para completar: el editor

Un editor de texto abre el archivo que se le pide, y después puede abrir otros, guardar con otro nombre o correr un comando. Si `sudo` lo arrancó como root, todo eso lo hace como root.

Para eso existe `sudoedit`. Trabaja en tres pasos:

1. Hace una copia temporal del archivo, a nombre de la persona.
2. Abre el editor **con la cuenta de la persona**, sobre esa copia.
3. Cuando el editor se cierra, escribe el resultado en el archivo original, con la cuenta de destino.

En una regla se escribe sin ruta, porque es una función del propio `sudo`:

```text
rocio ALL=(root) sudoedit /etc/pedidos.conf
```

**Completá vos.** Si desde ese editor Rocío intenta abrir un archivo que solo puede leer root, ¿qué pasa? ¿Con qué cuenta está corriendo el editor? Escribilo antes de seguir: en la práctica vas a ver con qué cuenta corre.

`sudoedit` se niega, además, a editar un archivo que esté en una carpeta donde la persona puede escribir. La tercera pregunta explica por qué: quien puede escribir en una carpeta puede cambiar qué archivo hay detrás de un nombre.

## Las reglas se suman

`sudo` lee todas las reglas de la máquina, y si varias coinciden con un pedido **vale la última**. Que tu archivo sea exacto no alcanza si la persona está además en el grupo `sudo`: esa otra regla ya le da todo. Por eso se mira el conjunto, con `sudo -l`, que lista lo que una cuenta puede pedir. Para mirar a otra persona, quien administra usa `sudo -l -U teo`.

La lista muestra las reglas. Para saber si hacen lo que querías, se prueban **los dos lados**, con la cuenta de la persona: un pedido que tiene que salir y varios que no.

> **Fuente:** los comodines, el orden de las reglas, los límites de `!` y los programas que abren otros, de [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html); los pasos de `sudoedit` y `-l`, de [sudo(8)](https://manpages.debian.org/trixie/sudo/sudo.8.en.html). Solo se enlazan. R42 y el motivo de `sudoedit` (R44), de §6.3.1 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción y resumen. Los ejemplos son propios.
