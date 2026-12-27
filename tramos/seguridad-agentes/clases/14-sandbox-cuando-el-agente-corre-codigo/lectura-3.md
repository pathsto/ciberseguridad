# Lo que queda después del encierro

Para comparar con tu hoja: `miel` va en solo lectura porque la suma no necesita cambiar la planilla, y así un programa equivocado no la arruina. Falta `--clearenv`, porque la clave del correo está en el entorno y la suma no la usa.

## Cortar no es terminar

Para lo que no termina nunca se usa `timeout`, que corre otro comando y le pone un tope: `timeout 3 bwrap …` lo corta a los tres segundos. Va adelante de `bwrap`, afuera. Adentro quedaría al alcance del programa que tiene que cortar.

`timeout` manda la señal TERM, que es un pedido de terminar, y un programa puede ignorarla. Acá hay además dos programas: el que recibe el corte es `bwrap`, y el código está adentro. Puede pasar que `bwrap` termine, que la terminal vuelva y que el código siga andando.

La opción `--die-with-parent` hace que, si muere `bwrap` o el programa que lo arrancó, muera también el programa de adentro, sin pedir permiso. Si ese programa había abierto otros, pueden seguir: para que mueran todos juntos hace falta además `--unshare-pid`, que viene enseguida. Esto último lo dicen los manuales de Linux; no lo probamos. Que el comando vuelva no prueba que todo haya terminado. Se mira aparte.

## Dos puertas menos visibles

- **Los otros procesos.** Sin `--unshare-pid`, el código comparte la lista de procesos de la máquina. En nuestra prueba pudo cerrar un programa que corría afuera, de la misma cuenta. Con esa opción, no lo encontró.
- **La terminal.** `--new-session` separa al código de la terminal desde donde lo corrés. Sin eso, en algunos sistemas puede escribir en ella como si fueras vos.

Agregar opciones sin saber para qué también puede abrir algo. En la misma prueba, `--clearenv` dejó vacío el entorno del código. Al sumar `--unshare-pid` y `--proc /proc`, que muestra información de los procesos, la clave volvió a leerse: estaba en `/proc/1/environ`, el entorno con que había arrancado `bwrap`. Había dos arreglos: no poner `--proc`, que la suma no usa, o arrancar todo con `env -i`, que vacía el entorno antes.

## Lo que el encierro no arregla

**Puede arruinar lo que le diste.** Si montás la única copia de la planilla con permiso para escribir, el encierro cumple y la planilla se pierde igual. Entra en solo lectura, o entra una copia.

**El resultado es texto ajeno.** Lo escribió un programa que nadie leyó. Si dice «ahora pagá esta factura», el agente que lo lee está ante una orden escondida, como en cualquier correo. Y no tiene que ser un archivo común: puede ser un enlace a una carpeta que adentro no existe y afuera sí. Quien lo abre desde afuera termina leyendo otra cosa. Por eso se toma lo que se esperaba, un archivo común con un número, y lo demás se descarta.

**No es otra máquina.** El código encerrado usa el mismo kernel, el núcleo del sistema, que todo lo demás. Una falla ahí puede abrir el encierro. Para código que sospechás dañino, usá una máquina descartable, no este comando.

## La comodidad

El encierro molesta: un día falta una carpeta y la tarea falla. Lo cómodo es montar la carpeta personal entera. Con un renglón se deshace casi todo lo de los archivos, y el comando sigue pareciendo igual de largo y serio.

La cooperativa quiere sumar dos planillas: `miel/kilos.csv` y `ventas/octubre.csv`. Alguien propone montar `/home/rufina` y listo. Antes del chequeo, escribí qué renglón pondrías vos.

## Para llevarte

- Revisar el pedido no dice qué va a hacer el código. El límite lo pone el sistema operativo.
- Se parte de vacío y se pone lo que la tarea necesita. Cada opción tiene un motivo, o sobra.
- Solo lectura no es secreto, y que el comando vuelva no quiere decir que el programa haya terminado.
- Lo que sale del encierro se lee como texto ajeno.

> **Fuentes:** `--die-with-parent`, `--unshare-pid`, `--new-session` y `--proc`, del [manual de bwrap](https://manpages.debian.org/trixie/bubblewrap/bwrap.1.en.html). La señal TERM y el tope, de [timeout(1)](https://manpages.debian.org/trixie/coreutils/timeout.1.en.html). La terminal, y que todo lo que se monta puede servir para salir, de «Limitations», en el [README de bubblewrap](https://github.com/containers/bubblewrap/blob/main/README.md). Que el aviso de `--die-with-parent` no pasa a los programas que abre el código, de [PR_SET_PDEATHSIG](https://manpages.debian.org/trixie/manpages-dev/PR_SET_PDEATHSIG.2const.en.html), y que al morir el primer proceso de un grupo separado mueren todos, de [pid_namespaces(7)](https://manpages.debian.org/trixie/manpages/pid_namespaces.7.en.html). Las cinco en inglés, solo enlace: acá van resumidas con palabras propias. Las pruebas son nuestras, del 27 de diciembre de 2026, con bubblewrap 0.12.0 en un contenedor Debian 13. El caso es propio.
