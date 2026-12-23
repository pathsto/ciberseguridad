# Las notas sobre las cosechas

Caso ficticio. Un apiario anota cuánta miel saca de cada colmena. Va a pasar el cuaderno a una sola tabla, `cosechas`, que va a guardar todas las temporadas. La base ya tiene esta parte:

```sql
CREATE TABLE cosechas (
  nro      INTEGER NOT NULL,
  colmena  TEXT NOT NULL,
  fecha    TEXT NOT NULL,
  persona  TEXT NOT NULL,
  kilos    INTEGER NOT NULL
) STRICT;
```

| fila | nro | colmena | fecha | persona | kilos |
| --- | --- | --- | --- | --- | --- |
| A | 1 | C3 | 2026-01-10 | Rosa | 12 |
| B | 2 | C5 | 2026-01-10 | Rosa | 9 |
| C | 3 | C3 | 2026-01-24 | Julio | 12 |
| D | 4 | C7 | 2026-01-24 | Rosa | 7 |
| E | 5 | C5 | 2026-02-07 | Julio | 11 |
| F | 6 | C7 | 2026-02-07 | Julio | 9 |

Las reglas del apiario:

> - Cada colmena se cosecha, como mucho, una vez por día.
> - Una misma persona puede cosechar varias colmenas el mismo día.
> - `nro` es el número de renglón. Cada temporada empieza un cuaderno nuevo, otra vez desde el 1.

Alguien te pasa estas notas para que las revises antes de elegir la clave. Están ordenadas y suenan seguras. **Tres de las nueve están equivocadas.**

Para cada nota, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (qué filas o qué regla) y **la prueba mínima** que lo muestra: una o dos filas para cargar y lo que haría la base. Para las correctas, escribí qué las sostiene.

> **Notas**
>
> 1. La fila C afirma que Julio sacó 12 kilos de la colmena C3 el 24 de enero, y no dice cuánto pesaba la colmena.
> 2. `colmena` queda descartada como clave: alcanza con las filas A y C, aunque las cosechas sean de días y personas distintas.
> 3. (colmena, fecha, kilos) cuida más que (colmena, fecha): rechaza todo lo que rechaza la corta, y algo más.
> 4. (persona, fecha) no sirve como clave: las filas A y B la descartan, y las reglas permiten ese caso.
> 5. (colmena, fecha) puede ser la clave: no se repite en estas filas y la primera regla la respalda para las que vengan.
> 6. Con `colmena` como clave entran tres filas. Las otras tres están mal cargadas: la base no rechaza datos buenos.
> 7. Así como está, la tabla no aceptaría «doce» en `kilos`, pero sí 900, aunque ninguna colmena dé esa cantidad.
> 8. `nro` es la mejor clave: no se repite en ninguna fila, es corta y el cuaderno ya la trae.
> 9. (fecha, kilos) tampoco se repite en estas filas, pero ninguna regla del apiario la respalda como clave.

La clave que se elija va a quedar para todas las temporadas.
