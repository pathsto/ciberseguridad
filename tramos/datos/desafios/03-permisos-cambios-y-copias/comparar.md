Trae la solución desde el comienzo, una parte por vez, en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** leé solo las partes 2 y 4. En la 2, para respaldar qué rol figura alcanza con cómo quedó la tabla.
-->

## 1. Permisos justos

**Las diferencias son cinco.** Cuatro sobran y una falta.

| Rol | Dónde se ve en la sección A | Diferencia | Intento | Hoy | Después |
| --- | --- | --- | --- | --- | --- |
| `asistente` | `planeadores`, permisos por columna: `revision`, `w` | Puede cambiar fechas de revisión | `UPDATE planeadores SET revision = '2028-12-31' WHERE matricula = 'PL-3'` | 00000 | 42501 |
| `asistente` | `reservas`, permisos por columna: `estado`, `a` | Puede anotar una reserva ya confirmada | `INSERT INTO reservas (dia, planeador, piloto, estado) VALUES ('2027-10-18', 'PL-3', 1, 'confirmada')` | 00000 | 42501 |
| `pizarra` | `pilotos_publicos`: `rw` | Puede cambiar el nombre de un piloto a través de la vista | `UPDATE pilotos_publicos SET nombre = 'Otra' WHERE numero = 3` | 00000 | 42501 |
| `torre` | `cambios`: `ar` | Puede leer el registro y agregarle anotaciones inventadas | `INSERT INTO cambios (rol, operacion, planeador, revision_antes, revision_despues) VALUES ('asistente', 'UPDATE', 'PL-3', '2028-01-15', '2028-09-01')` | 00000 | 42501 |
| `torre` | `reservas`: `ar`, sin `w` | No puede confirmar reservas | `UPDATE reservas SET estado = 'confirmada' WHERE id = 2` | 42501 | 00000 |

**Unas órdenes que las corrigen,** con el rol `jefatura`:

```sql
REVOKE UPDATE (revision) ON planeadores FROM asistente;
REVOKE INSERT (estado) ON reservas FROM asistente;
REVOKE UPDATE ON pilotos_publicos FROM pizarra;
REVOKE SELECT, INSERT ON cambios FROM torre;
GRANT UPDATE ON reservas TO torre;
```

**Dos que tienen que seguir andando:** `asistente` anota una reserva con día, planeador y piloto, y `pizarra` lee `pilotos_publicos`. Las dos dan 00000 antes y después.

**Si tus órdenes son otras,** armá la tabla que queda y comparala con lo que necesita cada rol. Valen también `REVOKE UPDATE ON planeadores FROM asistente`, porque sacar un permiso de la tabla lo saca de sus columnas, y sacar todo para volver a dar lo justo. Estas no valen:

| Orden | Qué pasa |
| --- | --- |
| `REVOKE INSERT ON reservas FROM asistente`, y nada más | Saca también las tres columnas que necesita: el agente ya no puede anotar |
| `REVOKE UPDATE ON pilotos FROM pizarra` | No cambia nada. No tenía ese permiso: escribe por la vista |
| `GRANT SELECT ON pilotos_publicos TO pizarra`, y nada más | `GRANT` suma: la `w` sigue |
| `GRANT INSERT ON reservas TO asistente` | Da todas las columnas, también `estado` |
| `REVOKE INSERT ON cambios FROM torre`, y nada más | Sigue leyendo el registro |

**El objetivo 1 queda en «logrado»** si encontraste las cinco, si tus órdenes dejan a cada rol justo con lo que necesita y si cada diferencia tiene un intento con su rol. Los dos que tienen que seguir andando son cosas que ese rol necesita.

## 2. Qué decía cada fecha

El cambio masivo es del miércoles 13 a las 14:20, anotaciones 34 a 39. La última copia anterior es la del martes a la noche.

| Planeador | Según el registro | Según la copia del martes, más lo anotado hasta ahí | ¿Coinciden? |
| --- | --- | --- | --- |
| PL-1 | 2028-04-20 | 2028-04-20 | Sí |
| PL-2 | 2027-10-18 | 2027-10-18 | Sí |
| PL-3 | 2028-01-15 | 2028-01-15 | Sí |
| PL-4 | 2028-06-05 | 2027-12-05, y la anotación 32 la lleva a 2028-06-05 | Sí |
| PL-5 | 2027-12-10 | 2027-11-20, sin ninguna anotación en el medio | **No** |
| PL-6 | 2028-02-10 | 2028-02-10 | Sí |

Una consulta que lo muestra. La diferencia de PL-4 la explica la 32; la de PL-5, nada:

```sql
SELECT c.id, c.planeador, c.revision_antes, k.revision AS en_la_copia
FROM cambios AS c
JOIN copia_martes AS k ON k.matricula = c.planeador
WHERE c.id BETWEEN 34 AND 39;
```

**PL-5.** Queda probado que algo pasó sin quedar anotado: la fecha cambió entre la copia y el cambio masivo, o alguien tocó el registro o la copia. No queda probado quién fue, cuándo exactamente, si fue a propósito ni cuál de las dos fechas es la buena. Eso se pregunta en el taller.

**El cambio masivo.** Figura el rol `asistente`. Lo respaldan la parte 1, que muestra que ese rol podía cambiar `revision`, y la tabla, que quedó con esas fechas. No se puede afirmar qué mensaje leyó el agente, si alguien entró con su rol ni qué persona hubo detrás. Tampoco que el registro sea intocable: `torre` podía agregar anotaciones, y `jefatura` o un superusuario pueden cambiarlo todo.

El número 33 falta. Puede ser un cambio que terminó en `ROLLBACK`: no prueba que hayan borrado algo.

**El objetivo 2 queda en «logrado»** si tenés las seis fechas con sus dos evidencias, si PL-5 quedó como lo que no coincide, si nombraste el rol `asistente` con algo que lo respalde y si pusiste al menos un límite a cada conclusión.

## 3. Reparar

La tabla tiene que quedar así:

| matricula | tipo | revision | Por qué |
| --- | --- | --- | --- |
| PL-1 | escuela | 2028-04-20 | Coinciden |
| PL-2 | escuela | 2028-04-14 | La puso `torre` el jueves: no se toca |
| PL-3 | biplaza | 2028-01-15 | Coinciden |
| PL-4 | biplaza | 2028-06-05 | Coinciden, con la anotación 32 |
| PL-5 | monoplaza | NULL | No coinciden |
| PL-6 | monoplaza | 2028-02-10 | Coinciden |
| PL-7 | escuela | 2028-03-10 | La cargó `torre` el jueves: no se toca |

Un `reparar.sql` que lo hace. La condición sobre `revision` evita pisar algo que haya cambiado en el medio:

```sql
BEGIN;
UPDATE planeadores
SET revision = (SELECT c.revision_antes FROM cambios AS c
                WHERE c.planeador = planeadores.matricula AND c.id BETWEEN 34 AND 39)
WHERE matricula IN ('PL-1', 'PL-3', 'PL-4', 'PL-6') AND revision = '2028-09-01';
UPDATE planeadores SET revision = NULL
WHERE matricula = 'PL-5' AND revision = '2028-09-01';
COMMIT;
```

Correlo con `sqlite3 -bail`, que se detiene en el primer error y no llega al `COMMIT`. El primer `UPDATE` toca cuatro filas y el segundo, una. También vale escribir las fechas a mano.

**Si la copia del martes reemplazara a la tabla entera:**

- se perderían la fecha del jueves de PL-2, la del miércoles de PL-4 y PL-7 completo;
- volverían 2027-10-18 en PL-2 y 2027-12-05 en PL-4, que ya no valen, y 2027-11-20 en PL-5, que el registro contradice.

**El objetivo 3 queda en «logrado»** si las siete filas coinciden, si los cambios van juntos en una transacción y si nombraste las tres pérdidas y al menos una fecha vieja que volvería.

## 4. La copia del jueves

**Es cierto** lo que dice: las filas son iguales, los permisos de esas tablas están y el código fue 0. No alcanza para la conclusión.

**Falta**, comparando las listas de la sección C:

- la tabla `cambios`, con todo el historial;
- la vista `pilotos_publicos`;
- la función `anotar_revision` y el trigger que la llama. La copia traía el trigger, y por eso está el `ERROR`: sin la función no se pudo crear. En la descripción de `planeadores` no hay ninguna línea `Triggers`.

El código 0 no lo desmiente: por defecto, `psql` sigue después de un error.

**Qué dejaría de andar.** Nadie anotaría los cambios de revisión: en `prueba`, el de `torre` dio 00000 y no hay dónde quede. La pizarra y el asistente no podrían leer los nombres. Y para reconstruir un cambio como el del miércoles ya no habría registro.

**Cómo hacerla.** `pg_dump` de la base entera, sin `-t`. Con `-t` copia solo las tablas nombradas. Al restaurar, `ON_ERROR_STOP` y `-1`, para que un error no pase de largo. Si es en otro servidor, los roles van antes y aparte.

**Qué comprobar después.** Que estén las mismas tablas y vistas, que un cambio de prueba en `planeadores` deje su anotación, y qué puede y qué no puede cada rol, entrando con ese rol.

La copia entera trae también los permisos de más y las fechas dañadas: habría que repetir las partes 1 y 3.

**El objetivo 4 queda en «logrado»** si dijiste qué es cierto y si nombraste la tabla, la vista y el trigger o su función, dos consecuencias distintas, una copia que los incluya y una comprobación que habría descubierto esto.

## 5. Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en la completa, y el 2 y el 4 en la esencial.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** buscá la letra en `salidas.txt` o la fila en tu base. Vale lo que está ahí.

> **Fuente:** el caso, los datos y las órdenes son propios. Los códigos de la parte 1 se comprobaron en PostgreSQL 17. Que sacar un permiso de la tabla lo saca de sus columnas, y no al revés, de [REVOKE](https://www.postgresql.org/docs/17/sql-revoke.html); que `-t` copia solo las tablas nombradas, de [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html); que por una vista simple se puede escribir con los permisos de su dueño, de [CREATE VIEW](https://www.postgresql.org/docs/17/sql-createview.html). Todo es de la documentación de PostgreSQL 17, en inglés, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/).
