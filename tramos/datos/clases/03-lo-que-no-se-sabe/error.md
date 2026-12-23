# La nota que quedó sobre los accesos

Caso ficticio. Quien revisó los quince accesos del mariposario dejó esta nota para la próxima persona. Los datos son los de la práctica, en `trabajo/accesos.db`.

**Tres de las nueve afirmaciones están equivocadas:** los datos las contradicen, o dicen más de lo que los datos permiten.

Para cada una que marques, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: una consulta corta, qué esperás que dé y qué dio. Para las correctas, escribí qué las sostiene.

> **Nota**
>
> 1. Vera aprobó 5 accesos, otra persona aprobó 6 y de 4 no se sabe. Suman 15, el total de la tabla.
> 2. `aprobo = NULL` no trae ninguna fila. De ahí no se puede sacar que todos los accesos tengan anotado quién los aprobó.
> 3. `NOT (aprobo = 'Vera')` trae 10 filas: todas menos las 5 de Vera.
> 4. En `lugar = 'incubadora' AND (aprobo <> 'Vera' OR aprobo IS NULL)` hacen falta los paréntesis. Si se sacan, se agregan accesos a otros lugares.
> 5. En las 4 filas donde no se sabe quién aprobó, `lugar = 'incubadora' AND aprobo = 'Vera'` da desconocido.
> 6. `aprobo IN ('Vera', NULL)` trae 5 filas, las mismas que si se saca el NULL de la lista.
> 7. `aprobo NOT IN ('Vera', NULL)` no trae ninguna, aunque hay 6 accesos que aprobó otra persona.
> 8. La consulta corregida trae a Ramiro y a Delfina. Queda probado que ninguno de los dos aprobó un acceso.
> 9. Si mañana se averigua quién aprobó los 4 dudosos y nadie toca las otras filas, la cuenta de Vera puede subir, pero no bajar.

La próxima persona va a trabajar con esta nota: lo que no corrijas, lo va a creer.
