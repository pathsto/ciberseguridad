# La guía para la revisión de todos los meses

Caso ficticio. Calesitas Tornavira va a repetir la revisión todos los meses, con el `mirar.py` que terminaste. Malvina le pidió a un asistente una guía para quien la haga. La guía está escrita para esta clase. Es ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: un comando del laboratorio y qué esperás que dé. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Guía para la revisión del mes**
>
> 1. Las filas de `decidido.json` salen de `decisiones.md`, no de lo que haya ese día en el equipo.
> 2. Si se corre sin `sudo` y no aparece ningún `DISTINTO` en claves, las claves están como se decidió.
> 3. Si la copia nocturna pasó de las 2:30 a las 3:10, no se rompió ninguna decisión.
> 4. Que `sudo` tenga un número de versión más alto que el mes pasado no obliga a cambiar la línea de base.
> 5. Si se borra un agregado que ponía `User=root` y se corre `daemon-reload`, el informe da todo igual, y `agenda` ya no corre como root.
> 6. Un servicio que trae un paquete de Debian, y que alguien enciende, no aparece en el informe.
> 7. `copia-agenda.timer` puede figurar `enabled` y `active` aunque la copia de anoche haya quedado vacía.
> 8. Un informe con cero diferencias y cero áreas sin comprobar muestra que en el mes no cambió nada.
> 9. Conviene comparar `mirar.py`, `equipo.py` y `decidido.json` con una copia guardada en otro equipo antes de usarlos, porque quien haya tenido permiso de root pudo cambiar cualquiera de los tres.

Quien haga la revisión va a seguir la guía al pie de la letra: lo que no corrijas, lo va a hacer.
