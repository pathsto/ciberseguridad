# Una resolución de referencia

Las salidas son de una corrida propia, con SQLite 3.51.0 en macOS. En otras versiones puede cambiar el dibujo de los bordes, no los números. Hay más de una consulta válida para cada pedido: si `comprobar` dijo `bien`, la tuya sirve aunque no se parezca.

## 1. Leer y preparar

- `count(reading)` y `count(*)` dan lo mismo si ninguna de las filas elegidas tiene `NULL` en `reading`. El texto lo aclara enseguida, con la columna `person`.
- `lake` es el valor de una de las siete filas. No se pidió cómo resumir esa columna, así que la base eligió uno.
- `GROUP BY person`: una fila por persona, y el nombre pasa a ser el mismo en todo el grupo.

## 2. A mano y con GROUP BY

```sql
SELECT cuenta, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY cuenta
ORDER BY fallos DESC;
```

```text
┌──────────┬────────┐
│  cuenta  │ fallos │
├──────────┼────────┤
│ tobias   │ 5      │
│ deposito │ 4      │
│ admin    │ 3      │
│ irene    │ 2      │
└──────────┴────────┘
```

```sql
SELECT strftime('%Y-%m-%d %H', momento) AS hora, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY hora
ORDER BY hora;
```

```text
┌───────────────┬────────┐
│     hora      │ fallos │
├───────────────┼────────┤
│ 2026-09-14 08 │ 2      │
│ 2026-09-14 09 │ 5      │
│ 2026-09-14 21 │ 3      │
│ 2026-09-15 09 │ 4      │
└───────────────┴────────┘
```

**Control:** 5 + 4 + 3 + 2 = 14 y 2 + 5 + 3 + 4 = 14. Son los 14 fallos de las 24 filas.

**La que falta es `nadia`.** Hizo cinco intentos y no falló ninguno. `WHERE` descartó sus filas antes de agrupar, así que no quedó con qué armar su grupo.

**Solo con `%H`** salen tres filas, no cuatro: 08 con 2, 09 con 9 y 21 con 3. Suman 14 y coinciden con el total. Pero el 9 junta los 5 del lunes y los 4 del martes. Puede servir para preguntar a qué hora del día se falla más; no dice cuándo pasó. La suma prueba que ninguna fila se perdió ni se repitió. No prueba que los grupos sean los que hacían falta.

**La columna sin agrupar.** En una corrida, `irene` salió con `pc-taller` y 5 intentos, y dos de esos cinco, el 9 y el 10, son desde `tablet`. `deposito` salió con `tablet` y 5, y en dos de ellos el equipo no se reconoció. Cualquiera de esas sirve como prueba. `nadia` no: sus cinco intentos son desde el mismo equipo. La mayoría de los otros motores rechaza la consulta con un error.

## 3. Tres o más, y qué cuenta COUNT

```sql
SELECT cuenta, strftime('%Y-%m-%d %H', momento) AS hora, COUNT(*) AS fallos
FROM intentos
WHERE resultado = 'falla'
GROUP BY cuenta, hora
HAVING COUNT(*) >= 3
ORDER BY hora;
```

```text
┌────────┬───────────────┬────────┐
│ cuenta │     hora      │ fallos │
├────────┼───────────────┼────────┤
│ tobias │ 2026-09-14 09 │ 3      │
│ admin  │ 2026-09-14 21 │ 3      │
└────────┴───────────────┴────────┘
```

**Control:** esto suma 6. Sin la línea de `HAVING` salen ocho grupos que suman 14: los otros seis tienen uno o dos fallos cada uno y juntan los 8 que faltan. Si te apareció `deposito` con 3, agrupaste solo por `%H`: juntaste uno del lunes con dos del martes.

**Las dos reglas.** «Cuatro o más en total» muestra a `tobias`, con 5, y a `deposito`, con 4. No muestra a `admin`, que tuvo tres fallos en seis segundos. La tuya muestra a `admin` y no a `deposito`, que nunca pasó de dos en una hora. Una pregunta quién acumula fallos y la otra, dónde hubo una seguidilla. Ninguna es la correcta en general: hay que decir cuál se está contestando.

```sql
SELECT cuenta, COUNT(*) AS intentos, COUNT(equipo) AS con_equipo,
       COUNT(DISTINCT equipo) AS equipos
FROM intentos
GROUP BY cuenta
ORDER BY cuenta;
```

```text
┌──────────┬──────────┬────────────┬─────────┐
│  cuenta  │ intentos │ con_equipo │ equipos │
├──────────┼──────────┼────────────┼─────────┤
│ admin    │ 3        │ 0          │ 0       │
│ deposito │ 5        │ 3          │ 1       │
│ irene    │ 5        │ 5          │ 2       │
│ nadia    │ 5        │ 5          │ 1       │
│ tobias   │ 6        │ 6          │ 2       │
└──────────┴──────────┴────────────┴─────────┘
```

**Control:** 3 + 5 + 5 + 5 + 6 = 24 intentos y 19 con equipo. Los 5 de diferencia son los que tienen `NULL`.

**Contar los fallos con `COUNT(equipo)`** informa 9 en lugar de 14. `admin` queda en 0 y `deposito`, en 2. Se borran justo los intentos desde equipos que el sistema no reconoció, que son los que más conviene mirar.

**Los fallos de `admin`.** El registro muestra que alguien o algo escribió `admin` tres veces en seis segundos, desde un equipo no reconocido, y que las tres fallaron. No muestra quién fue, si fue una persona o un programa, ni si las tres veces fue el mismo equipo. Tampoco si la cuenta existe: `cuenta` guarda lo que se escribió. Que no esté en `permisos` es una pista, no una prueba.

## 4. Catorce fallos que se vuelven veinte

| Cuenta | Fallos | Áreas | Filas después de unir | Cambio |
| --- | --- | --- | --- | --- |
| `tobias` | 5 | 2 | 10 | +5 |
| `deposito` | 4 | 1 | 4 | 0 |
| `admin` | 3 | 0 | 0 | −3 |
| `irene` | 2 | 3 | 6 | +4 |
| **Total** | **14** | | **20** | **+6** |

```text
┌───────────┬────────┐
│   area    │ fallos │
├───────────┼────────┤
│ clientes  │ 2      │
│ planos    │ 7      │
│ repuestos │ 11     │
└───────────┴────────┘
```

Suman 20. Los de `tobias` y los de `irene` se repiten una vez por área, y los de `admin` desaparecen. Mirar solo el +6 esconde que faltan tres.

**Los números por área no están mal.** El 11 quiere decir «fallos de cuentas que pueden abrir `repuestos`»: 5 de `tobias`, 2 de `irene` y 4 de `deposito`. No quiere decir que alguien haya querido abrir esa área: `intentos` no guarda para qué se entraba. Lo que no se puede hacer es sumar los tres, porque un mismo fallo está en más de uno.

**Con `LEFT JOIN`** dan 23: los 20 y los 3 de `admin`, con `NULL` en `area`. No se pierde ninguno y se siguen repitiendo.

```sql
SELECT intentos.cuenta, COUNT(DISTINCT intentos.id) AS fallos,
       COUNT(DISTINCT permisos.area) AS areas
FROM intentos
LEFT JOIN permisos ON permisos.cuenta = intentos.cuenta
WHERE intentos.resultado = 'falla'
GROUP BY intentos.cuenta
ORDER BY fallos DESC;
```

```text
┌──────────┬────────┬───────┐
│  cuenta  │ fallos │ areas │
├──────────┼────────┼───────┤
│ tobias   │ 5      │ 2     │
│ deposito │ 4      │ 1     │
│ admin    │ 3      │ 0     │
│ irene    │ 2      │ 3     │
└──────────┴────────┴───────┘
```

**Control:** 5 + 4 + 3 + 2 = 14. Con `JOIN` en lugar de `LEFT JOIN`, `admin` no sale. Con `COUNT(*)` en lugar de `COUNT(DISTINCT intentos.id)`, `tobias` da 10.

## 5. La puerta del depósito

**Lo que se sostiene.** Hubo 15 rechazos en 9 filas. El 15 sale de `SUM(veces)`, porque una fila no es un rechazo: es una seguidilla. Contar filas daría 9.

```sql
SELECT tarjeta, SUM(veces) AS veces_rechazada
FROM rechazos
GROUP BY tarjeta
ORDER BY veces_rechazada DESC;
```

```text
┌──────────┬─────────────────┐
│ tarjeta  │ veces_rechazada │
├──────────┼─────────────────┤
│ lucio    │ 6               │
│ suplente │ 3               │
│ ramon    │ 3               │
│ marta    │ 3               │
└──────────┴─────────────────┘
```

Las tres últimas empatan: en tu consola pueden salir en otro orden.

**Lo que no se sostiene.** «No se perdió ni se repitió nada». Pasaron las dos cosas y se compensaron. `marta` trabaja en dos turnos: sus 2 filas, con 3 rechazos, aparecen dos veces. `suplente` no está en `turnos`: sus 2 filas, con otros 3 rechazos, desaparecen. Por eso siguen siendo 9 filas y 15 rechazos. **La prueba:** después de unir, `COUNT(DISTINCT rechazos.id)` da 7, no 9.

Tampoco se sostiene el reparto en 9 y 6. En cada número están los 3 de `marta` y en ninguno los de `suplente`. Además, `turnos` dice en qué turno trabaja cada persona, no cuándo pasó cada rechazo. Eso está en `desde`, y las nueve filas empiezan entre las 07:10 y las 09:50. Los rechazos de `ramon`, contados como «tarde», empezaron a las 09:15 y a las 09:30.

**Sobre el lector.** Todas las filas de ese día son de la mañana, pero eso no prueba que el lector falle. Un rechazo puede ser la puerta funcionando bien: una tarjeta fuera de su turno, vencida o sin permiso. Y es un solo día.

**Qué pedir antes de tocarlo.** El motivo de cada rechazo, si el sistema lo guarda. Si no, el horario de cada turno, de quién es la tarjeta `suplente` y cuántas aperturas correctas hubo en el mismo rato. Con una de esas ya se puede avanzar. Un dictamen que pide otro dato también es bueno si explica qué decisión cambiaría con él.
