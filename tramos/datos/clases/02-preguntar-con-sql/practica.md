# Doce equipos a la vista

**Ayuda permitida: documentación** en las partes 1, 3, 4 y 5: las lecturas de la clase, la lección de Software Carpentry y la documentación de SQLite. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En las partes 2 y 6, **sin ayuda**. Todo es gratis y sin cuenta.

Son 155 minutos en seis partes. Podés cortar al terminar cualquiera y seguir otro día con lo que guardaste en «Para retomar».

**Antes de correr** una consulta escribí qué filas esperás. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

El caso es ficticio. La base es un archivo en tu máquina: ningún programa abre una conexión.

**Qué necesitás.** Python 3, la consola de SQLite (`sqlite3 --version`) y una copia de este camino, con `git clone https://github.com/pathsto/ciberseguridad`. macOS ya trae `sqlite3`. En Debian o Ubuntu se instala con `sudo apt install sqlite3`. También podés usar la máquina virtual del tramo de Arquitectura.

**Si algo falla:**

- **No tenés la consola.** Con Python 3.12 o más nuevo podés correr cada consulta así: `python3 -m sqlite3 trabajo/funicular.db "SELECT id, nombre FROM equipos;"`. Muestra las mismas filas entre paréntesis y sin el nombre de las columnas.
- **Aparece `...>` y no pasa nada.** Falta el punto y coma. Escribí `;` y Enter.
- **`no such column`.** Revisá el nombre de la columna y que los textos estén entre comillas simples.
- **`no such table`.** Abriste otro archivo: si el nombre no existe, `sqlite3` empieza una base vacía. Salí con `.quit`, volvé a la carpeta del laboratorio y abrí la base de nuevo.
- **La salida no se ve igual.** Las versiones nuevas alinean las columnas de otra manera y pueden mostrar otro texto en lugar de `sqlite>`. Compará las filas y los valores.
- **Tu predicción y la salida no coinciden.** No cambies la predicción: buscá la fila en la que se separan y evaluá la condición ahí.

## 1. Seguir los ejemplos de «Filtering» (25 min)

La lección está en inglés y usa datos de una expedición a la Antártida.

1. En [Selecting Data](https://swcarpentry.github.io/sql-novice-survey/01-select.html), ubicá las tablas `Site`, `Visited` y `Survey`. Dejala abierta: son tus datos.
2. En [Filtering](https://swcarpentry.github.io/sql-novice-survey/03-filter.html), leé desde el comienzo hasta el ejemplo de los paréntesis. En estas tres consultas, tapá la salida y escribí primero qué filas esperás:
   - los `id` de las visitas al sitio `DR-1`;
   - las mediciones de salinidad (`sal`) de `lake` o de `roe`, sin paréntesis;
   - la misma, con paréntesis. ¿Qué fila separa a las dos?
3. En «Fix This Query», antes de abrir la solución, evaluá la condición equivocada en los tres sitios. Después buscá una latitud que esa condición deje afuera.

Aparecen también `IN`, `LIKE` y `DISTINCT`. Leelos, pero no hacen falta para lo que sigue.

Si la página no abre, pasá a la parte 2, que usa solo las lecturas, y anotá que la parte 1 quedó sin hacer.

**Para retomar:** guardá tus tres predicciones y la respuesta sobre la latitud.

## 2. Seis consultas a mano (30 min)

Sin ayuda y sin computadora. Estos son los doce equipos del funicular. `expuesto` dice si se puede llegar al equipo desde internet; `actualizado`, la fecha de su última actualización; `criticidad` va de 1 a 3, y 3 es la más alta.

| id | nombre | lugar | expuesto | actualizado | criticidad |
| --- | --- | --- | --- | --- | --- |
| 1 | motor | base | no | 2025-11-20 | 3 |
| 2 | consola | base | si | 2026-01-15 | 3 |
| 3 | altavoces | base | no | 2026-02-10 | 2 |
| 4 | boletera | media | si | 2025-12-03 | 3 |
| 5 | molinete | media | no | 2025-10-08 | 2 |
| 6 | pantalla | media | si | 2026-02-21 | 1 |
| 7 | camaras | taller | si | 2025-09-30 | 2 |
| 8 | impresora | taller | no | 2026-01-27 | 1 |
| 9 | mirador | cima | si | 2026-02-02 | 2 |
| 10 | meteo | cima | si | 2025-12-19 | 1 |
| 11 | respaldo | taller | no | 2025-12-28 | 3 |
| 12 | calefactor | base | no | 2026-01-09 | 1 |

Para cada consulta anotá los `id` que salen. En la E y la F importa el orden; en las otras, no.

- **A.** `SELECT id, nombre, lugar FROM equipos WHERE expuesto = 'si' AND criticidad >= 2;`
- **B.** `SELECT id, nombre FROM equipos WHERE lugar = 'taller' OR lugar = 'cima';`
- **C.** `SELECT id, nombre, actualizado FROM equipos WHERE NOT expuesto = 'si' AND actualizado < '2026-01-01';`
- **D.** `SELECT id, nombre FROM equipos WHERE NOT (lugar = 'base' OR criticidad = 1);`
- **E.** `SELECT id, nombre, criticidad, actualizado FROM equipos WHERE expuesto = 'si' ORDER BY criticidad DESC, actualizado;`
- **F.** `SELECT id, nombre, actualizado FROM equipos WHERE lugar = 'media' OR lugar = 'base' AND criticidad = 3 ORDER BY actualizado LIMIT 3;`

Para la F, anotá también qué filas pasaron el filtro antes de cortar.

**Para retomar:** guardá las seis predicciones sin corregirlas.

## 3. Correrlas y comparar (25 min)

1. Prepará el laboratorio y abrí la base:

   ```sh
   cd ciberseguridad/tramos/datos/labs/02-preguntar-con-sql
   bash preparar.sh
   sqlite3 -header -column trabajo/funicular.db
   ```

   `-header` muestra el nombre de las columnas y `-column` las alinea.
2. Escribí `.tables` para ver qué tablas hay y `SELECT * FROM equipos ORDER BY id;` para comprobar que son los doce equipos de la parte 2. Lo que empieza con punto es una orden para la consola, no una consulta, y no lleva punto y coma.
3. Corré las seis consultas. Para cada una completá: qué esperaba, qué salió y, si no coincide, en qué fila me equivoqué y qué parte de la condición leí mal.
4. En la C, sacá el `NOT` y ponelo delante de un paréntesis que abarque las dos condiciones. Predecí qué filas se suman antes de correrla.
5. Salí con `.quit`.

**Para retomar:** guardá la tabla de comparación.

## 4. La lista que trae de más (20 min)

Irene pidió: «Pasame los equipos expuestos que sean de criticidad 1 o 2». Bruno escribió:

```sql
SELECT id, nombre, expuesto, criticidad FROM equipos
WHERE expuesto = 'si' AND criticidad = 1 OR criticidad = 2;
```

1. A mano, marcá qué filas trae y cuáles sobran. Después correla.
2. Escribí la condición con los paréntesis que SQLite puso por su cuenta.
3. Bruno prueba cambiar el orden: `criticidad = 1 OR criticidad = 2 AND expuesto = 'si'`. Predecí el resultado y comprobalo. ¿Arregló algo?
4. Corregí la consulta. Antes de correrla, anotá qué filas esperás.
5. Contestá: ¿qué habría pasado si Irene mandaba a revisar la primera lista? ¿Qué filas tendrían que faltar en la tabla para que el error no se viera?

**Para retomar:** guardá las tres consultas, sus salidas y tu respuesta.

## 5. Tres equipos cualesquiera (20 min)

1. Abrí la base y corré `SELECT nombre FROM equipos LIMIT 3;`. Anotá los tres.
2. Corré `SELECT * FROM equipos ORDER BY id;` y copiá la salida en un archivo.
3. Creá un **índice**: una estructura aparte que la base arma para encontrar filas más rápido. No agrega, saca ni cambia filas de `equipos`.

   ```sql
   CREATE INDEX por_nombre ON equipos (nombre);
   ```

4. Antes de seguir, escribí qué esperás de cada una de las dos consultas anteriores. Después repetilas y compará.
5. Explicá qué cambió, qué no, y por qué ninguna de las dos respuestas a `LIMIT 3` está mal. Si en tu versión salieron los mismos tres, anotalo y contestá: ¿eso alcanza para prometer que mañana salen iguales?
6. Irene quiere «los tres equipos más críticos». ¿Cuántos tienen criticidad 3? Escribí una consulta que diga con qué regla se elige entre ellos. Anotá esa regla y qué equipo queda afuera.
7. Borrá el índice con `DROP INDEX por_nombre;`, repetí tu consulta del punto 6 y compará. Salí con `.quit`.

**Para retomar:** guardá las dos salidas de `LIMIT 3`, la de la tabla completa y tu consulta con la regla.

## 6. Cuatro pedidos nuevos (35 min)

Sin ayuda. Cada pedido se contesta con **una** consulta sobre `equipos` que muestre `id` y `nombre`, en ese orden. Escribilas con un editor en `trabajo/p1.sql`, `p2.sql`, `p3.sql` y `p4.sql`, abajo de la línea que ya tienen. Lo que sigue a `--` es un comentario: SQLite no lo lee.

1. «Los equipos del taller y los de la cima a los que se puede llegar desde internet». La condición de internet vale para los dos lugares.
2. «De la lista completa sacá los que están en la base y además no están expuestos. Mostrame todos los demás».
3. «De los expuestos, los tres que hace más tiempo no se actualizan, el más atrasado primero. Si dos tienen la misma fecha, va primero el de `id` más chico».
4. «Los de criticidad 3, estén expuestos o no. También los expuestos cuya última actualización es anterior a 2026. En ningún caso me muestres equipos de la cima: de esos se ocupa otra empresa».

Para cada uno, primero anotá a mano qué `id` esperás con los doce equipos. Después corré la consulta:

```sh
sqlite3 -header -column trabajo/funicular.db < trabajo/p1.sql
```

Cuando las cuatro den lo que esperabas, corré el verificador. Antes, anotá cuáles creés que van a pasar:

```sh
bash check.sh
```

El verificador prueba cada consulta con los doce equipos y con una tabla de 96 filas, que tiene todas las combinaciones de lugar, exposición y criticidad con cuatro fechas distintas. Si dice que está bien con los doce y mal con la tabla grande, muestra una fila de ejemplo: evaluá tu condición en esa fila antes de cambiar nada.

**Para retomar:** guardá las cuatro consultas, tus predicciones y lo que contestó el verificador, también si al principio falló.

---

Cuando termines, pegá tus predicciones, la tabla de comparación, las consultas y lo que explicaste en las partes 4 y 5. Después podés abrir la resolución de referencia.
