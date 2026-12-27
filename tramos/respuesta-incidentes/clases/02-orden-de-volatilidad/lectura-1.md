# Qué se lleva el apagado (8 min)

Un **rastro** es algo que quedó de lo que pasó: un archivo, una conexión abierta, un renglón de un registro. No todos duran lo mismo. Un dato es **volátil** si se pierde cuando el equipo se apaga.

El **orden de volatilidad** es la lista de lo que se junta, de lo que menos dura a lo que más dura. Sirve para decidir qué hacer antes de que alguien toque el botón de apagado.

## Dos preguntas, y no una

Para cada rastro preguntá:

1. **¿Dónde vive?** En la memoria, que se borra al cortar la corriente, o en el disco.
2. **¿Sobrevive a un reinicio?** Acá quiere decir algo preciso: después de reiniciar de la forma normal, ¿lo podés leer con comandos comunes?

Muchas veces la primera contesta la segunda:

| Rastro | Dónde vive | ¿Sobrevive? |
| --- | --- | --- |
| Qué programas están corriendo | Memoria | No |
| Con quién está conectado el equipo ahora | Memoria | No |
| Un documento guardado | Disco | Sí |

En tres casos hay que mirar mejor.

## El programa que se borró mientras corría

Cada programa que está corriendo es un **proceso**, y Linux le da un número, el **PID**. Borrar un archivo le saca el nombre de su carpeta. Pero si un proceso lo está usando, Linux guarda el contenido hasta que ese proceso termina.

Mientras tanto se lo puede leer por otro camino: `/proc/PID/exe`, con el número del proceso en lugar de `PID`. `/proc` no está en el disco: es una carpeta que Linux arma en el momento para contar qué está haciendo.

Al reiniciar, el proceso termina y ese camino desaparece. Algo del contenido puede quedar en el disco hasta que otro dato lo pise, pero buscarlo es otro trabajo y nada garantiza que aparezca.

## La carpeta `/tmp`

`/tmp` guarda archivos temporales. En una instalación nueva de Debian 13 **vive en memoria**, aunque se vea como cualquier carpeta. Un equipo que se actualizó también la pasa a memoria, desde el primer reinicio. Si alguien lo configuró de otra manera, o si `/tmp` tiene su propia partición, está en el disco.

Y estar en el disco no alcanza. Un Debian actualizado puede tener una regla que **vacía `/tmp` cada vez que arranca**. Ahí la primera respuesta es «disco» y la segunda, «no».

## Los registros

Debian 13 junta los mensajes del sistema en un registro que se llama *journal*. Con la configuración de fábrica, se guarda en disco si existe la carpeta `/var/log/journal`; si no, queda en memoria. Una instalación nueva de Debian la crea.

Hay un detalle más: los mensajes comunes pueden tardar hasta cinco minutos en pasar al disco. Un reinicio normal los guarda antes de apagar. Un corte de corriente puede llevarse los últimos.

## Un caso resuelto

**Caso ficticio.** En una librería, la computadora de la caja corre un programa que nadie instaló. La dueña quiere apagarla. Antes de que pase nada, Nuria completa esta tabla:

| Rastro | Dónde vive | ¿Sobrevive? | Por qué |
| --- | --- | --- | --- |
| El programa que corre | Memoria | No | Un reinicio termina todos los procesos |
| La lista de precios que cambió hoy | Disco | Sí | Es un archivo guardado |
| Un archivo raro en `/tmp` | Disco: lo comprobó el mes pasado | No | Esa computadora vacía `/tmp` al arrancar |
| El registro del sistema | Disco: existe `/var/log/journal` | Sí | Queda en un archivo |

Con eso ya sabe qué no puede esperar a mañana: el programa y el archivo de `/tmp`. Fijate que Nuria **no adivinó** dónde vive `/tmp`: lo había comprobado antes, cuando no había ningún apuro.

Antes del chequeo, tapá la tabla y decí las dos preguntas que se le hacen a cada rastro.

> **Fuente:** el orden de volatilidad sale del [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), de Brezinski y Killalea, **solo enlace**. También solo enlace: qué muestra `/proc/PID/exe`, en [proc_pid_exe(5)](https://manpages.debian.org/trixie/manpages/proc_pid_exe.5.en.html); `/tmp` en memoria y su limpieza, en los §§5.1.6 y 5.2.1 de las [notas de Debian 13](https://www.debian.org/releases/trixie/release-notes/issues.en.html); la regla que vacía una carpeta, letra `D`, en [tmpfiles.d(5)](https://manpages.debian.org/trixie/systemd/tmpfiles.d.5.en.html); dónde se guarda el journal y cada cuánto pasa al disco, `Storage=` y `SyncIntervalSec=`, en [journald.conf(5)](https://manpages.debian.org/trixie/systemd/journald.conf.5.en.html). La explicación, las dos preguntas y la librería son propias.
