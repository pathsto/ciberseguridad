# «No hubo eventos» no es «no hay datos» (8 min)

Mirá tres horas de un mismo equipo en un registro de ingresos:

| Hora | Eventos |
| --- | --- |
| 01 | 3 |
| 02 | 0 |
| 03 | 0 |

A las 02 no entró nadie. A las 03 el programa que manda los registros estaba caído, y entraron dos personas. En la tabla, las dos horas son iguales. **Con los eventos solos no se pueden distinguir.**

## Una señal que llega aunque no pase nada

La solución es que cada fuente de cada equipo mande algo a una hora fija, pase lo que pase. Acá la llamamos **señal**: una línea por hora que solo dice «sigo mandando». Con ella, la tabla cambia:

| Hora | Señales | Eventos | Qué se puede decir |
| --- | --- | --- | --- |
| 01 | 1 | 3 | Hubo tres eventos |
| 02 | 1 | 0 | **No hubo eventos registrados** |
| 03 | 0 | 0 | **No hay datos** |

El NCSC recomienda algo parecido en su paso D: avisar en forma automática cuando un registro deja de llegar o, si no se puede, provocar cada tanto un evento de prueba y comprobar que quedó anotado.

## El hueco no está en la tabla

Para contar por hora, lo natural en SQL es agrupar. Este es el registro de un equipo, con cuatro horas esperadas, de las 00 a las 03:

```text
hora   accion
00     señal
00     ingreso
01     señal
03     señal
03     ingreso
```

`GROUP BY hora` devuelve **tres** filas: 00, 01 y 03. La hora 02 no sale con un cero, porque `GROUP BY` agrupa las filas que existen y de esa hora no hay ninguna. Quien lee rápido no nota que falta.

Hay que partir de la lista de lo que **tendría que estar** y pegarle lo que llegó. Es un `LEFT JOIN`: conserva todas las filas de la izquierda y completa con `NULL` las que no tienen pareja.

```sql
SELECT h.hora,
       COUNT(CASE WHEN r.accion = 'señal' THEN 1 END) AS senales,
       COUNT(CASE WHEN r.accion <> 'señal' THEN 1 END) AS eventos
FROM horas AS h
LEFT JOIN registro AS r ON r.hora = h.hora
GROUP BY h.hora;
```

- `CASE WHEN … THEN 1 END` da 1 si se cumple la condición y `NULL` si no.
- `COUNT(algo)` cuenta los valores que no son `NULL`. Por eso la hora 02 da 0 y 0.
- `COUNT(*)` contaría filas, y daría 1 en la hora 02: la fila que el `LEFT JOIN` completó con `NULL`.

El resultado, con una razón para completar:

| hora | senales | eventos | Qué se puede decir |
| --- | --- | --- | --- |
| 00 | 1 | 1 | Hubo un evento |
| 01 | 1 | 0 | ______ |
| 02 | 0 | 0 | ______ |
| 03 | 1 | 1 | Hubo un evento |

Escribí las dos que faltan antes de seguir. Con equipos pasa lo mismo que con horas: la lista de la izquierda es la de los equipos que tendrían que mandar.

> **Fuente:** el aviso cuando un registro deja de llegar y el evento de prueba salen del paso D de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), del National Cyber Security Centre (Reino Unido), [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: síntesis en español. La señal por hora, las tablas y la consulta son propias.
