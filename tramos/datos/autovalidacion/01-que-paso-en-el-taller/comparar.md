# Para comparar · Contestar con consultas qué pasó en una organización ficticia

**Abrilo con tu trabajo terminado.** La parte 1 trae resultados. Desde la parte 3 aparece la solución.

Sirve para validarte sin un agente. También para revisar lo que te contestó uno.

## 1. Tus consultas con los datos que recibiste

No importa el orden de las filas ni cómo se llamen las columnas.

| Consulta | Qué tiene que dar |
| --- | --- |
| 1 | 14 filas, una por uso. Sin persona: 4, 9 y 12 |
| 2, habilitada ese día | 1, 3, 5, 7, 8, 10, 13 y 14, cada uno una sola vez |
| 2, no habilitada ese día | 2, 6 y 11 |
| 2, no se sabe | 4, 9 y 12 |
| 4 | 2027-09-08, láser, 130 · 2027-09-09, torno, 120 |

La consulta 3:

| legajo | nombre | usos | minutos | sin minutos |
| --- | --- | --- | --- | --- |
| 1 | Ema | 5 | 145 | 1 |
| 2 | Fabio | 2 | 60 | 0 |
| 3 | Inés | 2 | 110 | 0 |
| 4 | Inés | 2 | 85 | 0 |
| 5 | Tadeo | 0 | vacío o 0 | 0 |
| 6 | Zulma | 0 | vacío o 0 | 0 |

**Si no coincide,** buscá tu resultado en esta lista antes de seguir:

| Qué te dio | Qué está pasando |
| --- | --- |
| 11 filas en la 1 | Una unión descarta los usos sin persona conocida |
| El 1, el 7 y el 13 dos veces | Ema tiene dos habilitaciones de torno y el uso encuentra las dos |
| El 2 entre los habilitados | Falta comparar la fecha: Ema se habilitó en la sierra al día siguiente |
| El 8 entre los no habilitados | La habilitación vale desde ese mismo día: es «menor o igual» |
| 4, 9 y 12 entre los no habilitados | Que no se sepa quién era no es que no estuviera habilitado |
| Una sola Inés, con 4 usos y 195 minutos | Se agrupó por nombre y no por `legajo` |
| Cuatro personas en la 3 | Se perdieron las que no usaron nada |
| Tadeo o Zulma con 1 uso | `COUNT(*)` cuenta la fila que agrega el `LEFT JOIN` |
| Solo el torno en la 4 | Se perdió el uso 9, con un llavero que no está en la lista |
| La sierra del 2027-09-06 en la 4 | Sumó 100 justos, y se pedían más de 100 |

## 2. Tus consultas con otra semana

Cargá [`otros-datos.sql`](otros-datos.sql) en una base nueva y corré las mismas consultas, sin cambiarles nada:

```sh
sqlite3 otra.db < otros-datos.sql
sqlite3 -box -nullvalue NULL otra.db
```

| Consulta | Qué tiene que dar |
| --- | --- |
| 1 | 8 filas. Sin persona: 25 y 26 |
| 2, habilitada ese día | 21, 22, 24 y 28 |
| 2, no habilitada ese día | 23 y 27 |
| 2, no se sabe | 25 y 26 |
| 3 | 1, Olga: 2 usos, 120 minutos, 0 sin minutos · 3, Olga: 4 usos, 130 minutos, 2 sin minutos · Rita y Saúl: 0 usos |
| 4 | 2027-10-04, fresa, 120 · 2027-10-05, horno, 101 |
| 6 | Rita y Saúl |

Los usos 21 y 22 son de la misma persona, el mismo día, con la misma máquina y los mismos minutos. Son dos usos. Si te quedó 60 en lugar de 120, `SUM(DISTINCT …)` sacó uno. Si tu consulta 4 usa `LIMIT`, revisala aunque coincida: en los dos juegos salen dos filas por casualidad, y otra semana puede tener otra cantidad.

**El objetivo 1 queda en «logrado»** si las consultas 1 y 2 coinciden con los dos juegos. **El objetivo 2,** si coinciden la 3 y la 4.

## 3. Las cuentas y la conclusión de Fabio

**Las cuentas de control.** Las tuyas pueden ser otras. Tienen que compararse con `usos`, que tiene 14 filas, 495 minutos anotados y 2 usos sin minutos.

| Consulta | Una fila es | Una cuenta que sirve |
| --- | --- | --- |
| 1 | un uso | 14 filas y 14 `id` distintos |
| 2 | un uso | 8 + 3 + 3 = 14 |
| 3 | una persona | 5 + 2 + 2 + 2 + 0 + 0 = 11 usos, más 3 sin persona conocida, 14. En minutos, 400 + 95 = 495 |
| 4 | una máquina en un día | Sin el `HAVING`, los minutos de todos los grupos suman 495 |

Que la cuenta cierre no prueba que cada uso esté en su grupo: mover uno de un grupo a otro da la misma suma.

**Por qué no salió nada.** La lista de adentro es 1, 2, 3, 4, 1, `NULL` y 5. Para Ema, `NOT IN` da falso. Para Zulma pregunta «¿6 es distinto de todos, también de uno que no se sabe cuál es?», y la respuesta es desconocida. `WHERE` solo deja pasar lo verdadero, así que con un `NULL` en la lista no sale nadie, tenga llavero o no.

**Qué se puede afirmar.** Sale Zulma: no hay ningún llavero **anotado** a su nombre. No se puede afirmar que no tenga ninguno. El L6 se usó y nadie anotó a quién se le dio, y el L9 ni siquiera está en la lista. Tampoco se puede afirmar que alguno sea de ella.

**El objetivo 3 queda en «logrado»** si tus cuentas se comparan con los datos de origen y cierran, si explicaste qué provoca el `NULL`, si tu consulta trae a Zulma con los primeros datos y a Rita y Saúl con los otros, y si dijiste al menos una cosa que no se puede afirmar.

## 4. Una solución

```sql
-- 1. Cada uso con su persona
SELECT u.id, u.maquina, p.legajo, p.nombre
FROM usos AS u
LEFT JOIN llaveros AS l ON l.numero = u.llavero
LEFT JOIN personas AS p ON p.legajo = l.legajo;

-- 2a. Habilitada ese día
SELECT DISTINCT u.id
FROM usos AS u
JOIN llaveros AS l ON l.numero = u.llavero
JOIN habilitaciones AS h
  ON h.legajo = l.legajo AND h.maquina = u.maquina AND h.desde <= u.dia;

-- 2b. Se sabe quién era y no estaba habilitada
SELECT u.id
FROM usos AS u
JOIN llaveros AS l ON l.numero = u.llavero
LEFT JOIN habilitaciones AS h
  ON h.legajo = l.legajo AND h.maquina = u.maquina AND h.desde <= u.dia
WHERE l.legajo IS NOT NULL AND h.legajo IS NULL;

-- 2c. No se sabe
SELECT u.id
FROM usos AS u
LEFT JOIN llaveros AS l ON l.numero = u.llavero
WHERE l.legajo IS NULL;

-- 3. Un renglón por persona
SELECT p.legajo, p.nombre, COUNT(u.id) AS usos, SUM(u.minutos) AS minutos,
       COUNT(u.id) - COUNT(u.minutos) AS sin_minutos
FROM personas AS p
LEFT JOIN llaveros AS l ON l.legajo = p.legajo
LEFT JOIN usos AS u ON u.llavero = l.numero
GROUP BY p.legajo, p.nombre;

-- 4. Más de 100 minutos en un día
SELECT dia, maquina, SUM(minutos) AS minutos
FROM usos
GROUP BY dia, maquina
HAVING SUM(minutos) > 100;

-- 6. Quién no tiene un llavero anotado
SELECT p.legajo, p.nombre
FROM personas AS p
LEFT JOIN llaveros AS l ON l.legajo = p.legajo
WHERE l.numero IS NULL;
```

- En 2a, `DISTINCT` no esconde un error: una fila es una pareja de uso y habilitación, y la pregunta es por el uso.
- En 2b, la fecha va en `ON`. Si fuera en `WHERE`, el uso que no encontró habilitación desaparecería en lugar de quedar con `NULL`.
- En 3 los minutos no se multiplican porque cada uso tiene un solo llavero y cada llavero, como mucho una persona. Las habilitaciones no entran en esa consulta.
- En 6 también vale la de Fabio con `WHERE legajo IS NOT NULL` adentro de los paréntesis.

Si la tuya es distinta y pasa las partes 1 y 2, vale.

## 5. Cómo seguir

- **Los tres objetivos en «logrado»:** el desafío está cumplido. Guardá tus consultas.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un agente te dijo otra cosa,** buscá el uso que nombra en las tablas de la consigna y corré tu consulta con los datos que te dio. Vale lo que muestran las tablas.

> **Fuente:** el caso, los datos y las consultas son propios.
