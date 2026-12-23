# Lo que sobra y lo que no queda probado (10 min)

## Buscar lo que no tiene pareja

Muchas hipótesis tienen la misma forma: «hizo algo **fuera de** lo que le tocaba». Hay una lista de lo que tocaba (turnos, tareas, destinos conocidos) y otra de lo que pasó. Interesan las filas de la segunda que no encajan en la primera.

En SQL se hace con un `LEFT JOIN`, que conserva todas las filas de la primera tabla. Las que no encontraron pareja quedan con `NULL` en las columnas de la otra, y con eso se eligen:

```sql
SELECT m.id, m.hora
FROM movimientos AS m
LEFT JOIN turnos AS t
  ON t.cuenta = m.actor AND m.hora >= t.desde AND m.hora < t.hasta
WHERE m.actor = 'nadia' AND t.cuenta IS NULL;
```

En el club, trae solo `control.log:77`.

- **Lo que hace que encajen va en el `ON`**, completo: la cuenta **y** la hora. Si falta una condición, algo ajeno encaja por casualidad y no sale.
- **`>=` y `<`:** en este tramo, «desde» entra y «hasta» no. Un turno hasta las 24:00 no incluye las 00:00:00 del día siguiente. Las horas están escritas todas igual y en UTC, así que se comparan como texto.
- **`LIKE`** compara con un patrón, donde `%` vale por cualquier texto. `'socios/118' LIKE 'socios/%'` es verdadero.

## Qué dice una fila

La fila `control.log:77` prueba que la cuenta `nadia` movió el telescopio el sábado a la 01:30, fuera de sus turnos. No prueba:

- **quién fue.** Dice una cuenta. Pudo ser Nadia, alguien que sabe su clave o un programa que la tiene guardada;
- **para qué**, ni si hizo daño;
- **que sea la única.** Vale para esa semana y ese registro.

La sospecha era «alguien usa mi cuenta». Lo que apareció es **compatible** con eso, y todavía hay que preguntarle a Nadia. Una hipótesis sirve igual: convirtió «creo que» en una hora y una fila por las que preguntar.

Con un **agente de IA** pasa lo mismo. Si su cuenta tocó algo que no estaba en la tarea, pudo ser el agente que se fue de la tarea, un texto que leyó y le dio una orden, u otra persona con su permiso. La fila de la base muestra la cuenta, y para separar las tres hace falta más.

## Cambiar la hipótesis después de mirar

Se puede, y a veces se debe: los datos muestran algo que no habías pensado. Lo que no se puede es hacer como si lo hubieras dicho antes. Se guarda la primera versión, se escribe la nueva y se anota qué la cambió. Si no, siempre vas a haber tenido razón.

## Una búsqueda no es una regla

El centro de ciberseguridad británico, el NCSC, distingue dos trabajos. Una **regla de detección** corre sola y avisa cuando ve algo que ya se sabía describir. En la **búsqueda de amenazas** (*threat hunting*), una persona que conoce las técnicas revisa los datos para encontrar lo que las defensas dejaron pasar. Lo de hoy es lo segundo. Si una hipótesis vale la pena, después se puede convertir en regla.

## Para decidir sin ayuda

**Caso ficticio.** Una escuela de música sospecha que alguien descarga partituras con la cuenta del profesor Quiroga, que está de viaje. El servidor anota las descargas, con cuenta y hora, y no anota las aperturas en pantalla. Hay registro desde el 1 al 10 de junio, sin huecos, y el viaje es del 5 al 15.

En tu hoja escribí la hipótesis con sus cuatro piezas, qué se vería si no fuera cierta y qué parte de la sospecha no se va a poder contestar con ese registro. Vas a comparar en el chequeo.

## Para llevarte

- Primero se escribe qué se vería si la sospecha fuera cierta y qué se vería si no. Después se busca.
- Cero filas es una respuesta solo si la fuente anota esa acción, estuvo completa y la consulta sabe encontrarla.
- Todo «no aparece» dice dónde y entre qué fechas.
- Una fila muestra una cuenta y una hora. Quién fue y para qué hay que probarlo aparte.

> **Fuente:** la diferencia entre la regla y la búsqueda, de «Custom detection use-cases» y «Threat hunting», en [Detection approaches](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-approaches), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. Los casos y la consulta son propios.
