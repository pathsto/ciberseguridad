# Los registros completan (8 min)

Las fechas dicen que algo cambió. Un **registro** dice qué pasó, renglón por renglón, y conserva lo anterior. Tres sirven casi siempre en un Linux:

| Registro | Qué cuenta |
| --- | --- |
| Ingresos, `auth.log` | Qué cuenta entró, desde qué dirección y cuándo salió |
| Paquetes, `dpkg.log` | Qué programa se instaló o actualizó |
| Tareas programadas, `cron.log` | Qué tarea se cambió y cuál se lanzó |

`cron` es el programa que lanza tareas a una hora fija. No todos los equipos guardan estos archivos: algunos Debian tienen los ingresos y las tareas en otro formato, que se lee con `journalctl`.

## Antes de juntar, un solo huso

Cada fuente escribe la hora a su manera:

```text
auth.log     2027-05-11T14:28:50-03:00
dpkg.log     2027-05-11 14:32:00
archivo      2027-05-11T17:31:10Z
```

- **La primera dice su huso.** `-03:00` es tres horas detrás de UTC. Para pasarla a UTC se suman tres: 17:28:50Z.
- **La segunda no lo dice.** `dpkg.log` escribe la hora local del equipo, y hay que averiguar cuál era.
- **La tercera ya está en UTC.**

Si las ponés en orden sin convertir, el archivo queda tres horas después que las otras dos. En realidad pasó en el medio.

**¿Cómo se averigua el huso?** Con dos pistas que se confirman:

1. El equipo lo tiene configurado. En Linux, `/etc/localtime` suele ser un enlace a un archivo con el nombre de una zona, como `America/Lima`.
2. Un mismo hecho aparece en dos fuentes. Si `dpkg.log` dice 14:32:00 y los archivos de ese paquete cambiaron a las 17:32:00Z, la diferencia es de tres horas.

En UTC no hay huso que adivinar ni cambio de hora de verano. Por eso la línea de tiempo va toda en UTC.

## Lo que no tiene hora

Bash, el programa que lee los comandos en la terminal, guarda lo que se escribió en `.bash_history`. De fábrica **no guarda la hora** de cada renglón, y escribe el archivo al cerrar la sesión. Se sabe:

- que el comando figura ahí;
- en qué orden quedaron los de una misma sesión.

No se sabe cuándo se escribió cada uno, ni qué renglones son de una sesión y cuáles de otra. La fecha del archivo dice cuándo se guardó el historial, no cuándo se escribió un comando.

A veces otra fuente ayuda. Si el historial dice `chmod +x informe.sh` y la fecha de metadatos de `informe.sh` es 18:04:10Z, **pudo** ser ese comando. Se anota como deducción.

## Lo que cada registro no dice

- **Ingresos:** dice qué cuenta entró, no qué persona. Si la cuenta es compartida, menos todavía.
- **Tareas:** dice que se lanzó, no qué hizo ni si salió bien.
- **Paquetes:** dice qué se instaló, no si era bueno ni quién lo pidió.

Y todos están en el mismo equipo: quien llegue a controlarlo entero puede borrar o cambiar renglones. Que dos fuentes distintas coincidan vale más que una sola.

## Para completar

Seguimos en la heladería, tres horas detrás de UTC:

| Fuente | Lo que dice | En UTC |
| --- | --- | --- |
| Ingresos | `2027-05-11T14:28:50-03:00`, entra `ventas` | 2027-05-11T17:28:50Z |
| Fecha de contenido | `2027-05-11T17:31:10Z`, `precios.txt` | 2027-05-11T17:31:10Z |
| Paquetes | `2027-05-11 14:32:00`, se actualiza `impresora` | … |

Completá la última hora en tu hoja. La respuesta está al final de la solución de la práctica.

> **Fuente:** qué registros mirar y que suelen permitir reconstruir una cronología, del §14.7.5 de [El manual del Administrador de Debian](https://debian-handbook.info/browse/es-ES/stable/sect.dealing-with-compromised-machine.html), de Raphaël Hertzog y Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/deed.es). Cambios: paráfrasis y ejemplos propios. **Solo enlace:** cuándo escribe Bash el historial, y que solo guarda la hora si se le pide con `HISTTIMEFORMAT`, de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html); la forma de cada renglón de `dpkg.log`, sin huso, de [dpkg(1)](https://manpages.debian.org/trixie/dpkg/dpkg.1.en.html), y que esa hora es la local, del [código de dpkg](https://github.com/guillemj/dpkg/blob/1.22.21/lib/dpkg/log.c), en la versión de Debian 13.
