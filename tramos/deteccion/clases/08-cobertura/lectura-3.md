# Una tabla que se arma sola (9 min)

Si los estados se escriben a mano, la tabla dice lo que era cierto el día que alguien la llenó. Si la arma una consulta, cambia cuando cambian los datos.

Hacen falta tres piezas de SQL. Las vemos con otra pregunta: **¿de qué equipos de la biblioteca llegó completa la fuente `flujos`, que anota quién le habló a quién en la red?** La Biblioteca Rodante Amancay es la organización ficticia de este tramo, y sus tablas son las de la práctica.

```sql
WITH horas_de_flujos AS (
    SELECT e.equipo, COUNT(DISTINCT substr(e.hora, 1, 13)) AS horas
    FROM eventos AS e, periodo AS p
    WHERE e.fuente = 'flujos' AND e.accion = 'señal'
      AND e.hora >= p.desde AND e.hora < p.hasta
    GROUP BY e.equipo
)
SELECT q.equipo,
    CASE
        WHEN NOT EXISTS (SELECT 1 FROM horas_de_flujos AS r WHERE r.equipo = q.equipo) THEN 'no llegó'
        WHEN EXISTS (SELECT 1 FROM horas_de_flujos AS r WHERE r.equipo = q.equipo AND r.horas < 24) THEN 'con huecos'
        ELSE 'completa'
    END AS flujos
FROM equipos AS q
ORDER BY q.rowid;
```

```text
equipo   | flujos
-------- | --------
catalogo | completa
archivos | completa
respaldo | completa
puesto-1 | completa
puesto-2 | completa
puesto-3 | completa
movil-1  | no llegó
movil-2  | no llegó
movil-3  | no llegó
(9 filas)
```

## Las tres piezas

**`WITH nombre AS (…)`** le pone nombre a un resultado para usarlo después como si fuera una tabla. Acá, `horas_de_flujos` tiene una fila por equipo.

Adentro, `substr(e.hora, 1, 13)` se queda con los primeros trece caracteres: de `2026-12-09T14:00:00Z` sale `2026-12-09T14`, la hora sin los minutos. `COUNT(DISTINCT …)` cuenta cada una una sola vez, así que una línea repetida no suma.

`periodo` es una tabla de una sola fila, con `desde` y `hasta`. `desde` entra y `hasta` no: por eso `>=` y `<`. Con los dos extremos adentro se cuela la medianoche del día siguiente y un equipo con un hueco parece tener 24 horas.

**`EXISTS (…)`** pregunta si la consulta de adentro devuelve alguna fila. No importa cuántas ni qué columnas traiga: por eso se escribe `SELECT 1`. `NOT EXISTS` es lo contrario. La consulta de adentro puede usar la fila de afuera, como en `r.equipo = q.equipo`.

**`CASE`** prueba cada `WHEN` en orden y se queda con el primero que se cumple. Si ninguno se cumple, usa `ELSE`. El orden de los `WHEN` es, entonces, parte de la respuesta.

## Por qué no unir directamente

Con `LEFT JOIN` sale una fila por cada pareja que coincide:

```sql
SELECT h.hipotesis, r.regla
FROM hipotesis AS h
LEFT JOIN reglas AS r ON r.hipotesis = h.hipotesis
ORDER BY h.hipotesis, r.regla;
```

Hay diez hipótesis y salen once filas, porque H06 tiene dos reglas. En una tabla de cobertura contaría doble. `EXISTS` contesta «¿hay alguna?» y no multiplica nada. También se puede unir y después agrupar; si elegís ese camino, revisá que no haya filas de más.

## De dónde sale cada fila

La consulta empieza por `equipos`, la lista de lo que tendría que estar. `movil-3` aparece con «no llegó» **porque está en esa lista**. Si empezara por `eventos`, faltaría sin avisar. En la práctica, la lista de partida es `alcance`.

Esa lista la escribe alguien. Un equipo que nadie anotó no sale en rojo: no sale.

## La prueba

Quitá, en una copia, los registros de un equipo. Sus filas tienen que pasar a `sin dato`, sin tocar la consulta. Si nada cambia, la tabla cuenta reglas.

Es una prueba necesaria y no alcanza. Una tabla puede cambiar bien y seguir dando por buena una prueba de la versión anterior.

## Para llevarte

- Tener una regla no es ver. Hace falta el dato, la regla y una prueba con aviso, en ese equipo.
- La cobertura se dice con dos cuentas: en cuántos equipos y cuántas formas.
- Cada hueco tiene su causa, y la causa dice qué trabajo sirve.
- Lo que no se cierra se acepta por escrito, con motivo y fecha.

> **Fuente:** explicación, consultas y datos propios. Las salidas son las del laboratorio de esta clase.
