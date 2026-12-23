# ¿Qué versión usarías hoy? (5 min)

**Pileta municipal ficticia.** El turno de la tarde recibe dos listas. Desde el cierre de ayer cambiaron los horarios y la cantidad de lugares disponibles. Antes de abrir la inscripción, necesitás saber qué cambios autorizó la dirección.

## Qué compara el comando

Un **manifiesto** es una lista de hashes (huellas del contenido) y nombres de archivo. Al ejecutar `sha256sum -c cierre.txt`, el programa toma cada nombre de ese manifiesto, calcula el hash del archivo actual y lo compara con el que figura al lado. En estas salidas mostramos solo las líneas de cada archivo.

```text
$ sha256sum -c cierre.txt
turnos.csv: FAILED
cupos.csv: FAILED
$ sha256sum -c aprobados.txt
turnos.csv: OK
```

`FAILED` indica aquí que el contenido difiere del cierre. `OK` indica que coincide con la referencia de **esa pasada**. El segundo manifiesto reúne solo las versiones aprobadas después del cierre. No hay una línea de `cupos.csv` en esa salida: el segundo control no lo comparó. Una omisión no cuenta como coincidencia.

> **Referencia para después del intento:** [sha256sum(1)](https://man7.org/linux/man-pages/man1/sha256sum.1.html), Ulrich Drepper, Scott Miller y David Madore, GNU Coreutils, opción `-c`. Ejemplo propio con archivos sintéticos.

## Qué decidió la dirección

**Misma pileta ficticia.** La dirección guarda aparte un registro completo de decisiones. Leé estas columnas como una tabla, no como un manifiesto para `-c`. Para que entre en la página, la tabla muestra solo el comienzo del hash; el cotejo usa los 64 caracteres.

| archivo | huella_nueva | estado | autorizo |
|---|---|---|---|
| turnos.csv | 480df381… | aplicado | dirección |
| cupos.csv | | rechazado | dirección |

En la primera fila, la dirección aprobó una versión concreta. En la segunda, resolvió **rechazar** el pedido. Por eso hay una autoridad en ambas filas, pero solo una tiene hash nuevo. El rechazo tampoco explica cómo llegó a cambiar la lista de cupos.

Si una versión difiere del cierre, conservá el cambio cuando coincida con la actualización aprobada. Si falta esa aprobación o el hash no coincide, dejá el cambio pendiente de consulta. Volver al cierre sin revisar las decisiones podría deshacer trabajo autorizado.

Antes del chequeo, escribí qué lista usarías para abrir la inscripción y qué dato pedirías para resolver la otra. Separá a quien decidió sobre el pedido de quien pudo haber editado el archivo.

## Para llevarte

- Distinguí el motivo posible de la oportunidad que daban los permisos.
- Quitá solo el permiso que sobra para la tarea.
- Cotejá cada versión con la referencia que le corresponde.
- Un hash permite comparar contenidos, no identificar a quien los cambió.
