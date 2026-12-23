# De una regla a una consulta

En las otras clases sabías dónde mirar: estaba en el título. Acá no. Te dan una base que anda, sin ningún error a la vista, y hay que decidir si está bien.

Una base no sabe qué está mal. Sabe qué reglas le escribieron. Las demás las tiene la gente que la usa, así que se empieza por ahí.

## Un caso resuelto

Caso ficticio. Una salina vende sal gruesa en bolsas y anota todo en dos tablas:

```text
ventas                                       cobros
id | remito | cliente | bolsas | estado      venta | monto
 1 |    801 | Nerea   |     10 | pagada          1 |   100
 2 |    802 | Bruno   |      4 | pagada          2 |    40
 3 |    803 | Nerea   |      6 | pendiente       4 |    80
 4 |    804 | Elvio   |      8 | pagada
 5 |    802 | Bruno   |      4 | pendiente
 6 |    805 | Elvio   |      5 | pagada
```

Un remito es el papel numerado que acompaña a la mercadería. Le preguntamos a la salina qué tiene que ser cierto siempre:

- **Regla 1.** Cada remito se carga una sola vez.
- **Regla 2.** Una venta `pagada` tiene su cobro. Se anotan juntos.

**Paso 1: dar vuelta la regla.** No busques las filas que la cumplen. Pedí las que la **rompen**. Si la regla se cumple, la consulta no devuelve nada.

```sql
SELECT remito, COUNT(*) AS veces FROM ventas GROUP BY remito HAVING COUNT(*) > 1;
```

```text
remito|veces
802|2
(1 fila)
```

**Paso 2: leer qué dice y qué no.** El remito 802 está dos veces. Las filas 2 y 5 afirman el mismo hecho. La consulta no dice cuál sobra.

**Paso 3: la otra regla, con dos tablas.** Que una venta no tenga pareja en `cobros` se ve con un LEFT JOIN:

```sql
SELECT v.id, v.cliente FROM ventas AS v
LEFT JOIN cobros AS c ON c.venta = v.id
WHERE v.estado = 'pagada' AND c.venta IS NULL;
```

```text
id|cliente
6|Elvio
(1 fila)
```

La venta 6 dice `pagada` y no tiene cobro. Alguien hizo una mitad de algo que iba junto.

## Cuando no aparece nada

Supongamos que la segunda consulta no devolvía filas. ¿La regla se cumple? Quizás. También puede ser que la consulta no sepa encontrarlas: un `INNER JOIN` en ese lugar nunca devuelve nada.

Antes de creerle a una respuesta vacía, mostrale algo que tendría que encontrar. En una **copia** de la base, borrá un cobro y corré la misma consulta. Si aparece la venta que quedó sola, la consulta sirve. Si sigue vacía, está mal la consulta, no la base.

## Una falla, una huella

| Qué pasó | Dónde se nota |
| --- | --- |
| El mismo hecho se cargó dos veces | Dos filas de una tabla que coinciden en lo que no se repite |
| Una operación quedó a medias | Dos lugares que hablan de lo mismo y se contradicen |
| Un rol puede de más | En los datos, en ningún lado |
| La copia está incompleta | En la base, en ningún lado |

Las dos últimas no se encuentran con más consultas sobre las ventas. Las vemos en la tercera lectura.

## Para completar

La salina agrega una regla: toda venta es de alguien que está en la tabla `clientes`, con su `nombre`. Completá la consulta que busca las que no cumplen:

```sql
SELECT v.id FROM ventas AS v
____ JOIN clientes AS c ON c.nombre = v.cliente
WHERE ____;
```

La base es de SQLite y `ventas.cliente` tiene escrita su clave foránea. ¿Por qué igual conviene correr la consulta? Escribilo antes de seguir.

> **Fuente:** repasa las clases 1, 3, 4, 5, 8 y 9 de este tramo, donde están las fuentes de cada idea. El caso, las tablas y las consultas son propios; el CI del repositorio las corre en SQLite.
