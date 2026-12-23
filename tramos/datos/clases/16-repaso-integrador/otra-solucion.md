# Solución: otra base, otro día

Es la solución de la base número **2**. Con otro número, `check.sh` dice qué campo está mal, pero no explica por qué.

## Los datos

**El talón repetido** es el 238, en los encargos 3 y 6. El 3 está armado y tiene su salida; el 6 está pendiente. Sobra el **6**. Es al revés que la otra vez: el que sobra tiene el número más alto. A quien aprendió «se borra el primero» la base se lo rechaza: el 3 tiene una salida que lo nombra. Los tres sin talón son el 2, el 5 y el 8. Los encargos 11 y 12 son iguales y tienen talones distintos: están bien.

**La operación a medias.** Ningún armado está sin salida y ningún pendiente la tiene. La que habla es la cuenta por fieltro:

```text
codigo|compradas|quedan|salieron|tendrian_que_quedar
F1|7|7|NULL|NULL
F2|5|5|NULL|NULL
F3|24|8|18|6
F4|9|9|NULL|NULL
F5|5|5|NULL|NULL
F6|11|11|NULL|NULL
(6 filas)
```

En **F3** figuran 8 y salieron 18 de 24: tendrían que quedar 6. Renata contó 6. Las salidas están bien y falta el **descuento** de 2 piezas.

```sql
BEGIN;
DELETE FROM encargos WHERE id = 6 AND talon = 238 RETURNING *;
UPDATE fieltros SET quedan = quedan - 2 WHERE codigo = 'F3' AND quedan = 8 RETURNING *;
CREATE UNIQUE INDEX un_encargo_por_talon ON encargos (talon);
COMMIT;
```

La condición `quedan = 8` cuida que no se reste dos veces: la segunda vez cambia 0 filas. Escribir directamente `quedan = 6` también vale.

**Lo que no se puede saber:** de qué encargo es el descuento que falta. Hay cuatro con una salida de 2 piezas de ese fieltro: 1, 4, 11 y 12. Si escribiste uno, buscá qué lo muestra: nada. La reparación es la misma igual.

## El permiso

`informe` puede borrar en `salidas`: en `\dp` tiene `rd` donde tendría que tener `r`. Esta vez está en la tabla y no en una columna. `bash intentar.sh informe "DELETE FROM salidas"` da `00000`; con `agente` da `42501`.

```sql
REVOKE DELETE ON salidas FROM informe;
```

¿Explica el descuento que falta? No. `informe` no puede tocar `fieltros`, y las salidas están completas.

## La copia

Falta la tabla **`clientes`**, y con ella la vista. Esta vez **sí** hay un error: `encargos` tiene una clave foránea hacia `clientes`, y al restaurar esa tabla no existe. `psql` sale con código 3. Como va con `-1`, se deshace todo y `ensayo` queda vacía. Sin `ON_ERROR_STOP` ni `-1` habrían entrado las tres tablas, con un mensaje fácil de pasar por alto.

La diferencia con la primera base es que nada apuntaba a `salidas`, y por eso su ausencia no hizo ruido. **Que una copia incompleta avise depende de qué le falta.** Con un error sabés que algo anda mal; sin error, no sabés nada todavía.

La copia nueva, de la base entera, da código `0` y `check.sh postgres` termina en `Está todo.`

## Dictamen

```text
talon_repetido=238
encargo_que_sobra=6
fieltro_a_medias=F3
cambio_que_falta=descuento
rol_con_permiso_de_mas=informe
tabla_de_ese_permiso=salidas
permiso_de_mas=DELETE
tabla_que_falta_en_la_copia=clientes
```
