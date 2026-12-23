# Una resolución de referencia

Las salidas son del laboratorio, con Python 3.14 y SQLite 3.53.4. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa. Tus consultas pueden estar escritas de otra manera y dar lo mismo.

## 1. Lo que dice la documentación

- **`ROWS` y `RANGE`.** `ROWS` se mide «by counting individual rows relative to the current row»: cuenta filas. `RANGE` busca valores «within some band of values relative to the current row»: compara el valor del `ORDER BY`.
- **Cuántos datos en el `ORDER BY`.** Uno solo: «exactly one term». Tiene sentido: hay que restar un número de otro.
- **1000, 600 y 400.** Entra. La condición es `Xi>=Xc OR Xi+<expr>>=Xc`: 400 + 600 = 1000, y 1000 >= 1000 es cierto. Con 399 no entraba.
- **Los que valen lo mismo.** Son *peers*, y `CURRENT ROW` los incluye: «peers of the current row are also included in the frame».

**Lo que esto no demuestra:** que tu versión de SQLite lo haga. Eso se ve al correrlo. Las ventanas `RANGE` con un número existen desde SQLite 3.28.0, de 2019.

## 2. A mano

```text
ingresos.log:5 no
ingresos.log:6 avisa
ingresos.log:12 no
ingresos.log:18 dudoso
```

- **`ingresos.log:5`, `copias`:** un solo fallo.
- **`ingresos.log:6`, Rocío Vera:** desde las 13:51:15 hay cinco fallos. El primero, de las 13:56:10, está 305 segundos antes.
- **`ingresos.log:12`, Tomás Luna:** la ventana empieza a las 14:10:01, y su primer fallo es de las 14:10:00. Quedan cuatro.
- **`ingresos.log:18`, Irene Paz:** cuatro seguros y uno con `repite`. Con los posibles llega a cinco.

**Por `actor`:** Rocío Vera figura como `rocio` en los equipos y como `rocio.vera` en la base. Por nombre de cuenta quedaban tres fallos de un lado y dos del otro, y el único aviso de la mañana se perdía.

**Lo que esto no demuestra:** que alguien haya adivinado la clave de Rocío Vera. Muestra una secuencia.

## 3. Por hora de reloj

```sql
SELECT identidad, strftime('%Y-%m-%d %H', hora) AS hora_de_reloj,
       SUM(resultado = 'fallo') AS fallos, SUM(resultado = 'éxito') AS correctos
FROM ingresos
WHERE repite IS NULL
GROUP BY identidad, hora_de_reloj
HAVING fallos >= 5 AND correctos >= 1
ORDER BY hora_de_reloj, identidad;
```

```text
identidad   hora_de_reloj  fallos  correctos
Tomás Luna  2026-11-17 14  5       1
(1 fila)
```

- **Se perdió Rocío Vera.** Tiene cuatro fallos en la hora 13, y uno más el ingreso en la hora 14.
- **Sobra Tomás Luna.** Los cinco fallos y el ingreso son de la hora 14, y van de las 14:10:00 a las 14:20:01: 601 segundos.
- **Diez minutos más tarde**, la secuencia de Rocío Vera iría de las 14:06:10 a las 14:11:15 y aparecería. Los mismos hechos, con la misma distancia entre ellos, dan otra respuesta según a qué hora empezaron.

**Lo que esto no demuestra:** que agrupar por hora esté mal para todo. Para saber cuántos fallos hubo en cada hora, sirve.

## 4. La ventana

```sql
WITH con_segundos AS (
  SELECT id, hora, identidad, resultado, repite,
         CAST(strftime('%s', hora) AS INTEGER) AS segundos
  FROM ingresos
), contados AS (
  SELECT id, hora, identidad, resultado, repite,
         COUNT(*) FILTER (WHERE resultado = 'fallo' AND repite IS NULL) OVER (
           PARTITION BY identidad ORDER BY segundos
           RANGE BETWEEN 600 PRECEDING AND 1 PRECEDING
         ) AS seguros,
         COUNT(*) FILTER (WHERE resultado = 'fallo') OVER (
           PARTITION BY identidad ORDER BY segundos
           RANGE BETWEEN 600 PRECEDING AND CURRENT ROW
         ) AS posibles
  FROM con_segundos
)
SELECT id, identidad, hora, seguros, posibles,
       CASE WHEN seguros >= 5 THEN 'avisa' ELSE 'dudoso' END AS veredicto
FROM contados
WHERE resultado = 'éxito' AND repite IS NULL AND posibles >= 5
ORDER BY hora;
```

```text
id               identidad   hora                  seguros  posibles  veredicto
ingresos.log:6   Rocío Vera  2026-11-17T14:01:15Z  5        5         avisa
ingresos.log:18  Irene Paz   2026-11-17T14:36:20Z  4        5         dudoso
(2 filas)
```

- **Con `ROWS` aparece `ingresos.log:12`**, Tomás Luna. El 600 pasa a querer decir «600 filas», y todas sus filas entran. Con una tabla de un año daría avisos por fallos de meses distintos.
- **Un segundo.** Le sobró uno. Se puede discutir si el plazo tiene que ser de diez minutos o de once, y cambiarlo para todos. No se puede cumplir la regla en un caso y en otro no: quien lea la lista no sabría qué quiere decir.

Otra forma válida es unir la tabla con ella misma y contar, para cada ingreso, los fallos de la misma identidad entre `segundos - 600` y `segundos`.

## 5. La segunda base

| Ingreso | Seguros | Posibles | Veredicto | Qué lo decide |
| --- | --- | --- | --- | --- |
| Irene Paz, 12:00:00 | 5 | 5 | avisa | El primer fallo está a 600 segundos justos, y además cruza la hora |
| Tomás Luna, 12:24:10 | 4 | 5 | dudoso | El quinto fallo tiene la misma hora que el ingreso |
| `copias`, 13:02:00 | 3 | 4 | no | Ni sumando la línea repetida llega a cinco |
| Rocío Vera, 14:37:30 | 5 | 5 | avisa | Uno de los cinco llegó a las 15:40:05 |
| `asistente-catalogo`, 16:05:00 | 0 | 0 | no | Los cinco fallos son posteriores |
| Tomás Luna, 17:14:00 | 5 | 6 | avisa | La repetida no hace falta. Dos fallos tienen la misma hora entre sí, en equipos distintos, y cuentan los dos |

```text
id                identidad   hora                  seguros  posibles  veredicto
ingresos.log:92   Irene Paz   2026-11-18T12:00:00Z  5        5         avisa
ingresos.log:103  Tomás Luna  2026-11-18T12:24:10Z  4        5         dudoso
ingresos.log:122  Rocío Vera  2026-11-18T14:37:30Z  5        5         avisa
ingresos.log:146  Tomás Luna  2026-11-18T17:14:00Z  5        6         avisa
(4 filas)
```

```text
identidad           hora_de_reloj  fallos  correctos
Tomás Luna          2026-11-18 12  5       1
Rocío Vera          2026-11-18 14  5       1
asistente-catalogo  2026-11-18 16  5       1
Tomás Luna          2026-11-18 17  5       1
Rocío Vera          2026-11-18 18  5       1
Irene Paz           2026-11-18 19  5       5
(6 filas)
```

De las seis filas de `por-hora`, dos coinciden con un aviso: Rocío Vera a las 14 y Tomás Luna a las 17. Las otras cuatro no:

- **Tomás Luna, hora 12:** la agrupación lo da por seguro y es dudoso.
- **`asistente-catalogo`, hora 16:** el ingreso fue antes que los fallos.
- **Rocío Vera, hora 18:** los cinco fallos están repartidos en 16 minutos.
- **Irene Paz, hora 19:** cinco fallos sueltos, repartidos en 50 minutos.

El aviso que no está en `por-hora` es el de Irene Paz a las 12:00:00, que cruza la hora.

**Qué se sabía.** La consulta es la misma, con una condición más en la primera parte:

```sql
  FROM ingresos
  WHERE hora_llegada <= :corte
```

A las 14:40:00 no sale Rocío Vera: había cuatro fallos suyos. A las 15:40:05 llega el quinto, `ingresos.log:128`, y aparece:

```text
id                identidad   hora                  seguros  posibles  veredicto
ingresos.log:92   Irene Paz   2026-11-18T12:00:00Z  5        5         avisa
ingresos.log:103  Tomás Luna  2026-11-18T12:24:10Z  4        5         dudoso
ingresos.log:122  Rocío Vera  2026-11-18T14:37:30Z  5        5         avisa
(3 filas)
```

**A las 15:10** las señales daban la pista:

```text
fuente    equipo     ultima_senal
base      catalogo   2026-11-18T15:00:00Z
ingresos  archivos   2026-11-18T15:00:00Z
ingresos  bibliobus  2026-11-18T13:00:00Z
ingresos  catalogo   2026-11-18T15:00:00Z
ingresos  puesto-1   2026-11-18T15:00:00Z
ingresos  puesto-2   2026-11-18T15:00:00Z
(6 filas)
```

A `bibliobus` le faltaban las de las 14:00 y las 15:00.

**Un mensaje posible:** «15:10 UTC. Con lo que llegó hasta ahora, la regla da un aviso, Irene Paz a las 12:00:00, y un dudoso, Tomás Luna a las 12:24:10. De `bibliobus` no tenemos registros desde la señal de las 13:00: lo que haya pasado ahí después no se puede saber todavía. Hay que volver a correrla cuando se conecte».

## 6. El plazo y el par cercano

| Plazo | Casos en `bordes` |
| --- | --- |
| 300 | Tomás Luna 12:24:10, dudoso, y Tomás Luna 17:14:00, avisa |
| 600 | Los dos anteriores, más Irene Paz 12:00:00 y Rocío Vera 14:37:30 |
| 1800 | Los cuatro anteriores, más Rocío Vera 18:20:00 |
| 3600 | Los cinco anteriores, más Irene Paz 19:58:33 |

El de 1800 es una secuencia de cinco fallos seguidos, uno cada cuatro minutos, y un ingreso. En el de 3600, después de cada fallo hay un ingreso correcto a los pocos segundos, cinco veces. Se parece a alguien que escribe mal y corrige. No lo prueba: los registros no dicen quién estaba escribiendo.

**Un plazo posible:** «Diez minutos. Deja afuera a quien prueba una clave cada cuatro minutos, como el caso de las 18:20:00. Con treinta minutos lo vería, y en este día eso agrega un solo caso. Antes de cambiarlo, lo probaría con más días: uno no alcanza para saber cuántos avisos de más daría». Elegir treinta también está bien si dice qué deja afuera y qué costo tiene.

**El par cercano.** El dato está en la columna `original` de `ingresos.log:183`: `motivo=clave-vencida vencio=2026-11-18T21:00:00Z`. El fallo trae su propia causa, y es una hora anterior a la copia. Que sean equipos distintos no alcanzaba: una copia en `archivos` podría afectar ingresos en otro equipo.

**Lo que esto no demuestra:** que la copia nunca moleste a nadie. Muestra que a este fallo no le hace falta.

## 7. La puerta del museo

| Pase | A las 11:30 | A las 12:10 | Qué lo sostiene |
| --- | --- | --- | --- |
| `d`, Lía | avisa | avisa | `a`, `b` y `c`. `a` está a 300 segundos justos |
| `h`, Bruno | no | dudoso | `e` y `f` son seguros. `g` repite a `f` y llegó a las 12:05:00 |
| `l`, Nora | no había ocurrido | dudoso | `i` y `j` son seguros. `k` tiene la misma hora que el pase |
| `m`, Omar | no había ocurrido | no | Antes no hay ningún rechazo |
| `q`, Omar | no había ocurrido | no | La ventana empieza a las 11:51:10: quedan `o` y `p` |

**El resumen, corregido:** «Avisa Lía: tres rechazos y un pase en cinco minutos justos, aunque cruce las 11. Bruno y Nora quedan dudosos: Bruno, porque su tercer rechazo puede ser una línea repetida; Nora, porque el suyo tiene la misma hora que el pase. Omar no cumple el plazo».

**El plazo para Omar:** 310 segundos, de las 11:51:00 a las 11:56:10.

El resumen original hizo la cuenta por hora de reloj y se equivocó en las cuatro personas. Con Bruno hay además una trampa: que llegue una línea nueva no quiere decir que haya un hecho nuevo.

## Las respuestas de las lecturas

**Olga (segunda lectura).** `v09` 2, `v10` 2, `v11` 3 y `v12` 3. `v09` no da 1, porque `v10` tiene la misma hora y `CURRENT ROW` incluye los empates. `v12` está a 300 segundos justos de los dos primeros: el borde entra y son 3 fallos.

**Otra mañana en el vivero (tercera lectura).** A las 07:40 habían llegado `w1`, `w2` y `w3`: dos seguros y tres posibles, **dudoso**. A las 08:30 ya estaba `w4`: tres seguros, **avisa**. Los hechos son los mismos. Cambió lo que se sabía.
