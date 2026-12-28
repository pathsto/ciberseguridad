# Cada opción abre o cierra una cosa

## Una herramienta que no decide por vos

**bubblewrap** es un programa de Linux que arma un sandbox y corre otro programa adentro. Se usa sin ser administrador, y su comando es `bwrap`. Parte de un sistema de archivos vacío, y vos vas poniendo cosas con opciones:

```text
bwrap OPCIONES programa
```

Su README avisa que no es un sandbox ya hecho. El nivel de protección depende por completo de las opciones que recibe. Con `--bind / /`, que pone el disco entero adentro, el programa ve los mismos archivos que antes, aunque el comando empiece con `bwrap`.

## Las opciones de hoy

| Opción | Qué hace | Qué no hace |
| --- | --- | --- |
| `--ro-bind ORIGEN DESTINO` | Pone una carpeta adentro, en solo lectura | No impide leerla |
| `--bind ORIGEN DESTINO` | La pone y deja escribir en ella | Lo que se escribe queda afuera de verdad |
| `--clearenv` | Vacía las variables de entorno, salvo `PWD`, que dice en qué carpeta se está | No toca las claves guardadas en archivos |
| `--unshare-net` | Le da una red propia y vacía, donde solo está él | No tapa archivos ni carpetas |
| `--symlink A B` | Crea en B un enlace que lleva a A | No agrega nada que no esté |

`DESTINO` es la ruta con que se ve desde adentro. Hoy usamos la misma de los dos lados, y se lee más fácil.

**Solo lectura no es secreto.** Una clave en una carpeta con `--ro-bind` no se puede cambiar, y se puede leer y copiar. Si el programa no la necesita, la carpeta no entra.

**El orden cuenta.** Las opciones sobre archivos se aplican en el orden en que las escribís. Si una carpeta grande va después de otra que está adentro de ella, la tapa.

## La red vacía también corta lo de casa

Cuando se habla de sacar la red, se piensa en internet. Tu máquina también habla consigo misma: la dirección `127.0.0.1` lleva a los programas que escuchan ahí, como una base de datos de prueba o el panel de una impresora. Muchos no piden clave, porque suponen que quien llama es de confianza. Un programa generado que corre en esa máquina puede llamarlos. Con `--unshare-net`, su `127.0.0.1` es otro, y ahí no hay nadie.

## Un caso para completar

Sigue la cooperativa, un caso ficticio. La tarea es sumar los kilos. Todo está en `/home/rufina`:

```text
claves/    miel/kilos.csv    miel/sumar.py    resultado/
```

Este es el encierro, sin lo que hace falta para que arranque Python:

```text
--ro-bind /home/rufina/miel /home/rufina/miel
--bind /home/rufina/resultado /home/rufina/resultado
--unshare-net
```

La clave del correo está en una variable de entorno. En tu hoja, completá la razón que falta y el renglón que falta:

1. `miel` va en solo lectura, y no con `--bind`, porque ______
2. Falta el renglón ______, porque ______

Lo comparás al empezar la próxima lectura.

> **Fuentes:** qué hace cada opción y que las de archivos se aplican en orden, del [manual de bwrap](https://manpages.debian.org/trixie/bubblewrap/bwrap.1.en.html) en Debian 13. Que no es un sandbox ya hecho y que la protección depende de las opciones, de «Sandbox security», en el [README de bubblewrap](https://github.com/containers/bubblewrap/blob/main/README.md). Las dos en inglés, solo enlace: acá van resumidas con palabras propias. El caso y la tabla son propios.
