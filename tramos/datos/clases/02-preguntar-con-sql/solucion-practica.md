# Una resolución de referencia

Las salidas son de una corrida propia con SQLite 3.51.0 en macOS. La alineación puede variar con la versión; las filas, no.

## 1. Seguir los ejemplos de «Filtering»

- Visitas a `DR-1`: 619, 622 y 844.
- Salinidad de `lake` o de `roe`, sin paréntesis: siete filas. Con paréntesis: seis. La que las separa es la de `roe` en la visita 844, que es de radiación (`rad`). Sin paréntesis entra cualquier medición de `roe`.
- «Fix This Query»: con `(lat > -48) OR (lat < 48)` pasan los tres sitios. Con `AND` queda solo `DR-3`, en −47.15. **No hay ninguna latitud que la condición con OR deje afuera**: todo número es mayor que −48 o menor que 48. Una condición que siempre se cumple no filtra nada.

## 2 y 3. Las seis consultas

| Consulta | Filas | Dónde se suele fallar |
| --- | --- | --- |
| A | 2, 4, 7, 9 | El 6 y el 10 están expuestos, pero tienen criticidad 1 |
| B | 7, 8, 9, 10, 11 | «Taller y cima» es `OR` |
| C | 1, 5, 11 | `NOT` niega solo `expuesto = 'si'`; la fecha tiene que cumplirse igual |
| D | 4, 5, 7, 9, 11 | Hay que cumplir las dos cosas: no estar en la base y no tener criticidad 1 |
| E | 4, 2, 7, 9, 10, 6, en ese orden | La criticidad baja y la fecha sube |
| F | 5, 1, 4, en ese orden | Pasan el filtro 1, 2, 4, 5 y 6, y después se corta |

```text
sqlite> SELECT id, nombre, criticidad, actualizado FROM equipos WHERE expuesto = 'si' ORDER BY criticidad DESC, actualizado;
id  nombre    criticidad  actualizado
--  --------  ----------  -----------
4   boletera  3           2025-12-03
2   consola   3           2026-01-15
7   camaras   2           2025-09-30
9   mirador   2           2026-02-02
10  meteo     1           2025-12-19
6   pantalla  1           2026-02-21
```

En la F, `AND` se agrupa primero: son todos los de la media, y los de la base solo si tienen criticidad 3. Si te dio 1, 4 y 2, leíste `(media o base) y criticidad 3`.

```text
sqlite> SELECT id, nombre, actualizado FROM equipos WHERE lugar = 'media' OR lugar = 'base' AND criticidad = 3 ORDER BY actualizado LIMIT 3;
id  nombre    actualizado
--  --------  -----------
5   molinete  2025-10-08
1   motor     2025-11-20
4   boletera  2025-12-03
```

**La C con paréntesis.** `NOT (expuesto = 'si' AND actualizado < '2026-01-01')` deja afuera solo a los que están expuestos y además atrasados: 4, 7 y 10. Salen las otras nueve. Se suman 2, 3, 6, 8, 9 y 12 a las tres que ya estaban.

## 4. La lista que trae de más

```text
sqlite> SELECT id, nombre, expuesto, criticidad FROM equipos
   ...> WHERE expuesto = 'si' AND criticidad = 1 OR criticidad = 2;
id  nombre     expuesto  criticidad
--  ---------  --------  ----------
3   altavoces  no        2
5   molinete   no        2
6   pantalla   si        1
7   camaras    si        2
9   mirador    si        2
10  meteo      si        1
```

Sobran el 3 y el 5, que no están expuestos. SQLite leyó `(expuesto = 'si' AND criticidad = 1) OR criticidad = 2`.

Cambiar el orden no lo arregla: `criticidad = 1 OR criticidad = 2 AND expuesto = 'si'` trae 6, 7, 8, 9, 10 y 12. También son seis, y ahora sobran el 8 y el 12, los de criticidad 1 que no están expuestos. La cantidad de filas no dice nada de cuáles son.

```text
sqlite> SELECT id, nombre, expuesto, criticidad FROM equipos
   ...> WHERE expuesto = 'si' AND (criticidad = 1 OR criticidad = 2);
id  nombre    expuesto  criticidad
--  --------  --------  ----------
6   pantalla  si        1
7   camaras   si        2
9   mirador   si        2
10  meteo     si        1
```

También valen `criticidad <= 2`, porque la escala va de 1 a 3, `criticidad IN (1, 2)`, o repetir `expuesto = 'si'` a cada lado del `OR`.

**Qué habría pasado.** Irene habría revisado como expuestos dos equipos que no lo están. Con esta consulta no quedó ninguno afuera, así que el costo es tiempo y una idea equivocada de qué se ve desde internet. En otro pedido, por ejemplo dar acceso a quienes salgan en la lista, una fila de más es más grave.

**Para que no se viera** tendrían que faltar las dos filas, la 3 y la 5: con una sola, la otra sigue delatando el error. Sin equipos de criticidad 2 y no expuestos, las dos consultas darían lo mismo.

## 5. Tres equipos cualesquiera

```text
sqlite> SELECT nombre FROM equipos LIMIT 3;
nombre
---------
motor
consola
altavoces
sqlite> CREATE INDEX por_nombre ON equipos (nombre);
sqlite> SELECT nombre FROM equipos LIMIT 3;
nombre
----------
altavoces
boletera
calefactor
```

La tabla completa, ordenada por `id`, da las mismas doce filas antes y después. Lo que cambió es por dónde leyó SQLite: el índice nuevo ya tiene todos los nombres, y le alcanzó con recorrerlo. Las dos respuestas son correctas, porque la consulta pide tres nombres y no dice cuáles.

Si en tu versión salieron los mismos tres, tampoco es una promesa: el orden sigue sin estar definido.

**Los tres más críticos.** Hay cuatro con criticidad 3: 1, 2, 4 y 11. Una regla posible es «primero el que hace más tiempo no se actualiza»:

```text
sqlite> SELECT id, nombre, actualizado FROM equipos ORDER BY criticidad DESC, actualizado, id LIMIT 3;
id  nombre    actualizado
--  --------  -----------
1   motor     2025-11-20
4   boletera  2025-12-03
11  respaldo  2025-12-28
```

Queda afuera `consola`, que además está expuesta. Otra regla, como «primero los expuestos», también vale si la escribiste y dijiste a quién deja afuera. O contestarle a Irene que son cuatro. Con y sin el índice, la consulta con una regla que no deja empates da lo mismo.

## 6. Cuatro pedidos nuevos

Con los doce equipos: **1)** 7, 9 y 10. **2)** 2, 4, 5, 6, 7, 8, 9, 10 y 11. **3)** 7, 4 y 10, en ese orden. **4)** 1, 2, 4, 7 y 11.

```sql
-- 1
SELECT id, nombre FROM equipos
WHERE (lugar = 'taller' OR lugar = 'cima') AND expuesto = 'si';

-- 2
SELECT id, nombre FROM equipos
WHERE NOT (lugar = 'base' AND expuesto = 'no');

-- 3
SELECT id, nombre FROM equipos
WHERE expuesto = 'si' ORDER BY actualizado, id LIMIT 3;

-- 4
SELECT id, nombre FROM equipos
WHERE (criticidad = 3 OR expuesto = 'si' AND actualizado < '2026-01-01')
  AND NOT lugar = 'cima';
```

No son las únicas. En la 2, por ejemplo, `lugar <> 'base' OR expuesto = 'si'` pide lo mismo. Si el verificador dice que cumple, está bien aunque no se parezca.

**Los dos que acertaban por casualidad.** En la 3, sin `, id`, los doce equipos dan bien porque ninguno comparte la fecha. En la 4, sin el paréntesis que junta las dos primeras condiciones, «nada de la cima» se aplica solo a los expuestos atrasados. Con los doce equipos no se nota, porque en la cima no hay ninguno de criticidad 3. El verificador contesta:

```text
MAL  p3, bien con los doce equipos y mal con la tabla grande: las fechas están bien, pero falta el orden pedido para los empates
MAL  p4, bien con los doce equipos y mal con la tabla grande: filas de más: 8. Por ejemplo, id 4, lugar cima, expuesto si, actualizado 2026-03-10, criticidad 3
```

El día que se instale en la cima un equipo de criticidad 3, esa consulta va a mostrar algo que Irene pidió no ver.

**Qué queda sin probar.** Que la consulta cumpla el pedido no dice que la tabla esté al día. Si alguien expuso la impresora ayer y no lo anotó, ninguna consulta lo va a mostrar.
