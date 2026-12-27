# Mirar también cambia (8 min)

No se puede mirar un equipo encendido sin tocarlo. El NIST lo dice así: casi cualquier acción, de una persona o del propio sistema, cambia algo de lo volátil. No es un motivo para no mirar. Es un motivo para **anotar qué agregaste vos**.

## Lo que agregás

| Qué hacés | Qué queda en el equipo | Cómo lo reconocés |
| --- | --- | --- |
| Correr un comando | Un proceso, que a veces se ve a sí mismo en la lista | El comando y la hora |
| Entrar por SSH, la conexión cifrada para usar otro equipo | Una conexión más y un ingreso en el registro | Es tu dirección y tu cuenta |
| Leer un archivo | Puede cambiar su **fecha de acceso**, la de la última lectura | Coincide con tu comando |
| Escribir comandos en una sesión | El historial, un archivo con lo que se tipeó | Son los tuyos |

La **fecha de acceso** engaña. Si leés un archivo a las 10:05, esa puede pasar a ser su última lectura, y la que había antes se pierde. Que no cambie tampoco dice que nadie leyó: en el disco, Linux trae de fábrica una opción (`relatime`) que muchas veces no la actualiza. En el `/tmp` en memoria de Debian 13 se actualiza en cada lectura.

Por eso el RFC 3227 pide no correr programas que lean todos los archivos del equipo: cambian miles de fechas de una sola vez.

## Se guarda afuera

Lo que juntás no va al equipo que estás mirando:

- escribir en su disco puede pisar algo borrado que todavía se podía recuperar;
- quien haya entrado podría leerlo o cambiarlo;
- si el equipo no vuelve a arrancar, te quedás sin nada.

De cada cosa anotás el comando, la hora y el **hash**: un número calculado con todo el contenido de un archivo, que cambia si cambia un solo byte.

Que el hash de hoy sea el que anotaste muestra que **tu copia no cambió desde entonces**. No muestra que el programa sea bueno ni malo, ni que el equipo te haya dicho la verdad.

## Lo que no vas a ver

**El equipo puede mentir.** `ps` y `ss`, los comandos que listan procesos y conexiones, son programas de ese mismo equipo. Quien lo controle podría cambiarlos, o cambiar el sistema que les contesta. El RFC pide llevar programas propios, y avisa que aun así pueden no mostrar todo. En esta práctica usamos los del equipo, porque la escena la armaste vos. En un caso real se escribe esa duda.

**No copiamos la memoria entera.** Pide herramientas especiales y archivos enormes. Sin eso se dejan de ver, por ejemplo:

- claves o textos que un programa tenía abiertos;
- cambios que el programa se hizo a sí mismo después de arrancar;
- restos de procesos que ya habían terminado.

`/proc/PID/exe` devuelve **el archivo del que arrancó** el proceso, no lo que ese proceso tiene en la memoria.

**«No está» y «no pude mirar» no son lo mismo.** Si un comando contesta que falta permiso, la frase correcta es la segunda.

## Queda en la bitácora

La **bitácora** es la lista de lo que se supo, se decidió y se hizo, con su hora. Cada cosa que juntás es una **acción**, y su evidencia es el archivo con su hash:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
7,2027-03-02T13:05:00Z,2027-03-02T13:06:00Z,nuria,accion,Guardó la lista de conexiones de la caja,Es lo que puede irse solo,"conexiones.txt, sha256 5e71c0a4…",
```

Las columnas son el número, cuándo pasó, cuándo se anotó, quién, el tipo, qué, el motivo, la evidencia y qué entrada corrige. Las horas van en UTC, la hora de referencia que es igual en todas partes; por eso terminan en `Z`. La última columna está vacía porque esta entrada no corrige otra.

## Para llevarte

- Para cada rastro, dos preguntas: dónde vive y si sobrevive a un reinicio.
- Primero lo que puede irse solo, después lo demás que se pierde al reiniciar, y al final lo que sobrevive.
- Mirar agrega procesos, conexiones y fechas: anotá las tuyas para no confundirlas después.
- Un hash igual dice que tu copia no cambió. No dice nada de lo que el equipo no mostró.

> **Fuente:** que casi toda acción altera lo volátil y que un sistema comprometido puede devolver datos falsos, de los §§5.2.1 y 5.2.1.1 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. **Solo enlace:** no cambiar las fechas de acceso de todos los archivos y no confiar en los programas del equipo, de los §§2.2 y 5 del [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), de Brezinski y Killalea; `relatime` y `strictatime`, de [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html); qué devuelve `/proc/PID/exe`, de [proc_pid_exe(5)](https://manpages.debian.org/trixie/manpages/proc_pid_exe.5.en.html). La tabla, los motivos para guardar afuera y los ejemplos son propios.
