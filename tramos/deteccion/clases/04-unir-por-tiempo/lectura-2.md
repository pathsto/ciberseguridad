# Una ventana que se mueve con cada evento (10 min)

En el papel, para cada ingreso miraste cinco minutos hacia atrás. SQL puede hacer lo mismo con una **función de ventana** (*window function*).

`GROUP BY` junta varias filas y devuelve una por grupo. Una función de ventana no junta nada: deja todas las filas y le agrega a cada una una cuenta hecha sobre sus vecinas. Lo que dice qué vecinas mirar va después de `OVER`.

## El ejemplo completo

**Caso ficticio.** El vivero guarda sus ingresos en una tabla `ingresos`, con `id`, `hora`, `identidad` y `resultado`:

```sql
WITH con_segundos AS (
  SELECT id, hora, identidad, resultado,
         CAST(strftime('%s', hora) AS INTEGER) AS segundos
  FROM ingresos
)
SELECT id, identidad, substr(hora, 12, 8) AS reloj, resultado,
       COUNT(*) FILTER (WHERE resultado = 'fallo') OVER (
         PARTITION BY identidad
         ORDER BY segundos
         RANGE BETWEEN 300 PRECEDING AND CURRENT ROW
       ) AS fallos
FROM con_segundos
ORDER BY hora, id;
```

```text
id   identidad  reloj     resultado  fallos
v01  Marga      08:57:20  fallo      1
v02  Marga      08:58:40  fallo      2
v03  Marga      09:00:10  fallo      3
v04  Marga      09:01:00  éxito      3
v05  Dino       09:10:00  fallo      1
v06  Dino       09:12:30  fallo      2
v07  Dino       09:14:20  fallo      3
v08  Dino       09:16:00  éxito      2
```

De a una parte:

| Parte | Qué hace |
| --- | --- |
| `WITH con_segundos AS (…)` | Le pone nombre a una consulta, para usarla abajo como si fuera una tabla. |
| `CAST(strftime('%s', hora) AS INTEGER)` | Pasa la hora a segundos contados desde 1970. `strftime` devuelve texto y `CAST` lo convierte en número: con números se puede restar. |
| `COUNT(*) FILTER (WHERE …)` | Cuenta solo las filas que cumplen esa condición. |
| `PARTITION BY identidad` | Separa: cada identidad se cuenta con lo suyo. |
| `ORDER BY segundos` | Pone en orden, y dice sobre qué número se mide la distancia. |
| `RANGE BETWEEN 300 PRECEDING AND CURRENT ROW` | La ventana: desde 300 segundos antes hasta la fila actual. |

Mirá `v04`, el ingreso de Marga: tiene 3 fallos en su ventana. En `v08`, el de Dino, hay 2, porque `v05` pasó 360 segundos antes.

Falta quedarse con los ingresos correctos que tienen 3 o más. SQL hace esa cuenta después del `WHERE`, así que no se la puede usar ahí. Se le pone nombre también a esta consulta, con otro `WITH`, y se filtra afuera:

```sql
SELECT id, identidad, fallos
FROM contados
WHERE resultado = 'éxito' AND fallos >= 3;
```

En `WITH`, la segunda consulta se separa de la primera con una coma: `WITH con_segundos AS (…), contados AS (…)`.

## `RANGE` mide, `ROWS` cuenta filas

Hay otra palabra que parece servir, `ROWS`. Con `ROWS BETWEEN 3 PRECEDING AND CURRENT ROW`, la ventana son las tres filas anteriores y la actual, **sin importar cuándo pasaron**. Dino daría 3 fallos. También los daría alguien que falló una vez en marzo, otra en junio y otra en agosto. Para un plazo hace falta `RANGE`.

`RANGE` trae dos detalles que deciden casos:

- **El borde entra.** Con `300 PRECEDING`, una fila de exactamente 300 segundos antes está adentro.
- **Los empates van juntos.** Las filas con el mismo valor de `segundos` se tratan como iguales (*peers*), y `CURRENT ROW` las incluye a todas, estén antes o después en la pantalla.

> **Fuente:** los tipos de ventana, el borde y los empates están adaptados de los §§2.2, 2.2.1 y 2.2.2 de [Window Functions](https://www.sqlite.org/windowfunctions.html), y la hora en segundos, de [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html), del Proyecto SQLite, dominio público. Cambios: síntesis en español y ejemplos propios. Los §§2.2.1 y 2.2.2 los vas a leer en la práctica.

## Para completar

En el vivero, Olga tiene cuatro ingresos más. Los dos primeros pasaron en el mismo segundo, desde dos equipos distintos:

```text
id   identidad  reloj     resultado  fallos
v09  Olga       10:00:00  fallo      …
v10  Olga       10:00:00  fallo      …
v11  Olga       10:02:00  fallo      …
v12  Olga       10:05:00  éxito      …
```

Escribí los cuatro números que daría la misma consulta y por qué. Cuidado con el primero. La respuesta está al final de la solución de la práctica.
