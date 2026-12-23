# Dos columnas, un solo orden

## La pregunta completa

En el teleférico casi nunca se pregunta solo por un pase. Se pregunta por un pase **en un rato**: dónde estuvo P07 desde las 09:05. Un índice puede llevar dos columnas:

```sql
CREATE INDEX mini_pase_momento ON mini (pase, momento);
```

Así queda, con las mismas ocho filas:

| pase | momento | id |
| --- | --- | --- |
| P01 | 09:40 | 7 |
| P02 | 09:05 | 2 |
| P02 | 09:11 | 4 |
| P02 | 09:31 | 6 |
| P05 | 09:05 | 3 |
| P07 | 09:02 | 1 |
| P07 | 09:08 | 8 |
| P07 | 09:20 | 5 |

Está ordenada por pase. La segunda columna **solo desempata**: ordena por momento adentro de cada pase. Es como una guía de personas por apellido y, entre las del mismo apellido, por nombre.

Mirá la columna `momento` de arriba abajo, sin mirar el pase: 09:40, 09:05, 09:11, 09:31, 09:05… No está ordenada.

## Un caso resuelto

| Pregunta | ¿Las filas quedan juntas en el índice? | Plan |
| --- | --- | --- |
| `WHERE pase = 'P07'` | sí: tres renglones seguidos | SEARCH, con `(pase=?)` |
| `WHERE pase = 'P07' AND momento >= '09:05'` | sí: los dos últimos de esos tres | SEARCH, con `(pase=? AND momento>?)` |
| `WHERE momento = '09:05'` | no: una está con los P02 y la otra con los P05 | SCAN |

La tercera pregunta queda afuera. No es que el índice no tenga el momento: lo tiene en cada renglón. Pero las 09:05 pueden estar con cualquier pase, y para encontrarlas todas hay que mirar todos. Nadie busca en una guía por nombre de pila.

De ahí salen tres reglas:

- **Un índice sirve desde la izquierda.** El de `(pase, momento)` sirve para `pase` solo y para las dos juntas. Por eso, al lado de él, un índice de `(pase)` solo casi siempre sobra.
- **El orden que importa es el del índice, no el del `WHERE`.** `momento >= '09:05' AND pase = 'P07'` es la misma pregunta escrita al revés, y da el mismo plan.
- **Primero la columna que se compara con `=`, después la del rango.** Con el pase fijo, los momentos quedan juntos y en orden. Si el índice fuera `(momento, pase)`, habría que leer **todas** las pasadas desde las 09:05, de cualquier pase, y descartar.

Mirá esa tercera regla con cuidado: con `(momento, pase)`, el plan de la segunda pregunta también diría SEARCH. Va a una parte, sí, pero a una parte mucho más grande.

## Hay excepciones

Si se corre `ANALYZE`, SQLite junta estadísticas: cuántas filas hay, más o menos, por cada valor. Con ellas, cuando cada valor de la primera columna **se repite mucho**, a veces salta de uno a otro y usa la segunda. En el plan aparece `ANY(...)`. Otros motores tienen trucos parecidos. En esta clase no corras `ANALYZE`: queremos ver la regla antes que la excepción.

## Para completar

Sobre la misma tabla hay ahora un solo índice, `(molinete, momento)`. Copiá y completá en papel:

- `WHERE molinete = 'M03' AND momento >= '09:05'`: las filas quedan ____, porque ____. El plan dice ____.
- `WHERE pase = 'P02'`: el plan dice ____, porque el índice ____.
- `WHERE momento >= '09:30'`: el plan dice ____, porque ____.

Para revisarlo, escribí los ocho renglones de ese índice, en orden, y marcá las filas que pide cada pregunta.

> **Fuente:** adaptado de los §§1.5 y 1.6 de [Query Planning](https://www.sqlite.org/queryplanner.html); el orden de las condiciones y la excepción, de los §§2 y 6 de [The SQLite Query Optimizer Overview](https://www.sqlite.org/optoverview.html), del proyecto SQLite, de [dominio público](https://www.sqlite.org/copyright.html). Cambios: traducción, resumen y otro ejemplo. La tabla, los planes y la comparación con la guía de personas son propios; los planes de la tabla están en `mini.sql`.
