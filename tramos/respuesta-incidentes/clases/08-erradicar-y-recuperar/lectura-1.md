# Lo que quedó, y por dónde entraron (8 min)

Alguien entró a un equipo. El equipo ya está aislado, su disco está copiado y las credenciales que se leían ahí se cambiaron. Falta **erradicar** (*eradicate*): sacar lo que dejó y cerrar el camino por el que entró. Son dos tareas distintas, y la segunda se olvida más.

## Cuatro formas de volver

Quien entra suele dejar algo para volver aunque le cierren la puerta. Eso se llama **persistencia** (*persistence*). En un Linux se la busca en lugares como estos:

| Lugar | Qué es | Qué cambia si alguien lo toca |
| --- | --- | --- |
| `~/.ssh/authorized_keys` | Las claves de SSH que acepta una cuenta, una por renglón | Un renglón más es una puerta más |
| `/etc/cron.d/` | Tareas programadas: cuándo, con qué cuenta y qué programa | Algo corre solo, cada tanto |
| `/etc/sudoers.d/` | Reglas de `sudo`: qué puede hacer una cuenta con los permisos de otra | Una cuenta común pasa a poder todo |
| Un script propio, como el de las copias | Órdenes que ya corren todos los días | Un renglón nuevo corre junto con los demás |

La última no agrega ningún archivo. Por eso cuesta más verla.

## Comparar con algo que se guardó afuera

Mirar un equipo y preguntarse «¿esto es raro?» no alcanza: un archivo ajeno puede tener un nombre muy normal. Se lo compara con una **referencia**: una copia de su configuración, de antes del incidente y guardada en otro lado.

`diff` compara dos carpetas. `-r` entra en las de adentro; `-q` dice solo qué archivos difieren; `-u` muestra los renglones, y `-N` muestra también los de un archivo que está de un solo lado.

**Caso ficticio.** En una imprenta, Ramiro compara la referencia de `mostrador` con lo que había en su disco:

```text
$ LC_ALL=C diff -rq referencia sospechoso
Only in referencia/etc/cron.d: limpiar
Files referencia/home/nadia/.ssh/authorized_keys and sospechoso/home/nadia/.ssh/authorized_keys differ
Files referencia/usr/local/bin/imprimir.sh and sospechoso/usr/local/bin/imprimir.sh differ
```

`LC_ALL=C` pide los mensajes en inglés, iguales en todos los equipos. `Only in` quiere decir que está de un solo lado, y `differ`, que son distintos. Con `-ruN` ve los renglones: `-` es lo de antes, `+` lo de ahora y sin signo, lo que sigue igual.

```text
@@ -1 +1,2 @@
 ssh-ed25519 EJEMPLO-CLAVE-3C5D nadia@casa
+ssh-ed25519 EJEMPLO-CLAVE-J8RT nadia@casa
@@ -1,2 +1,2 @@
 #!/bin/sh
-lp /srv/cola/hoy.pdf
+lp -n 2 /srv/cola/hoy.pdf
```

Después abre la lista de trabajos de la imprenta, donde se anota cada cambio que alguien pidió:

| Trabajo | Qué |
| --- | --- |
| 14 | Imprimir dos copias de la hoja del día |
| 15 | Borrar la tarea `limpiar` |

- **La tarea que falta** la explica el 15.
- **`imprimir.sh`** lo explica el 14: pide dos copias, y el renglón cambió en eso y nada más.
- **La clave nueva** no la explica nadie. Dice `nadia@casa`, pero ese texto del final es un comentario: lo escribe cualquiera. La que cuenta es la clave, y termina distinto de la de Nadia.

Un trabajo explica **un cambio, no un archivo**. Si el 14 fuera sobre `authorized_keys`, igual habría que mirar cada renglón.

## La fecha no alcanza

Buscar «lo que cambió desde el sábado» parece más rápido. Pero la fecha de contenido de un archivo se puede poner a mano, y quien entró puede atrasarla. Comparar el contenido no depende de la fecha. Si tenés las fechas del disco, mirá también la de metadatos: `touch` no la atrasa.

## Lo que la comparación no muestra

Ramiro saca la clave `J8RT`. ¿Terminó? En los registros, el primer ingreso ajeno fue con otra: una clave que un proveedor dejó de usar hace un año. **Estaba en la referencia y sigue en el equipo**, así que `diff` no la marca. La referencia dice cómo era el equipo antes, no que estuviera bien.

Entonces son dos listas:

1. **Lo que quedó:** sale de comparar.
2. **La entrada:** sale de la línea de tiempo y de la lista de credenciales expuestas.

Si se cierra solo la primera, se vuelve por la segunda.

Antes del chequeo, tapá el texto y decí por qué `diff` no mostró la clave del proveedor.

> **Fuente:** que erradicar puede incluir sacar los mecanismos de persistencia y los puntos de entrada, de RS.MI-02 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. El formato de `authorized_keys` está en [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html); `/etc/cron.d`, en [cron(8)](https://manpages.debian.org/trixie/cron/cron.8.en.html); las reglas de `sudo`, en [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html), y las opciones de `diff`, en [diff(1)](https://manpages.debian.org/trixie/diffutils/diff.1.en.html): solo enlace. La imprenta es propia. Las salidas son de `diff` sobre dos carpetas de prueba; de la segunda se recortaron los nombres de los archivos y la tarea borrada.
