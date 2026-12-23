# Solución: el taller de sombreros

Tus consultas pueden ser otras. Lo que importa es que muestren las mismas filas y que hayas mostrado que podían encontrarlas. Las salidas son del laboratorio, con la base número 1.

## 1. Una lista para no olvidarse

| Punto de la lista | Con qué lo comprobás |
| --- | --- |
| No usar las cuentas de fábrica, como `root`, `sa` o `SYS` | Con qué rol se conecta cada programa: su configuración. `\du` dice qué roles hay |
| La cuenta no tiene permisos de administración | `\du`, la columna de atributos |
| Conectarse solo desde las máquinas permitidas | La configuración del servidor (`pg_hba.conf`) y el firewall |
| Acceso solo a las bases que hacen falta, y bases y cuentas separadas para desarrollo, prueba y uso real | `\l` dice quién entra a cada base. Las otras copias, preguntando |
| Solo los permisos necesarios, y la cuenta no es la dueña | `\dp`, contra la tabla de lo que necesita cada rol; `\dtv` dice el dueño |
| No usar enlaces entre bases, o darles lo mínimo | Preguntando, y mirando si hay extensiones para eso |

Los niveles más finos son por tabla, por columna, por fila y mediante vistas que tapan las tablas. En el tramo usaste tabla, columna y vistas. Limitar filas dentro de una tabla no lo viste.

La lista dice que a la mayoría de las aplicaciones les alcanza con `SELECT`, `UPDATE` y `DELETE`. Para anotar un pedido nuevo falta `INSERT`. Y el mostrador de este taller no necesita `DELETE`. Una lista general orienta; la que decide es la de quienes usan la base.

## 2. Encontrar qué está mal

**Línea de base.** Las cuatro primeras entran, y está bien. No entran la del cliente que no existe ni la de las piezas en negativo, y también está bien. La séptima, un talón ya usado, **entra**: contradice la regla A.

**Regla A.**

```sql
SELECT talon, COUNT(*) FROM encargos GROUP BY talon HAVING COUNT(*) > 1;
```

```text
talon|COUNT(*)
NULL|3
206|2
(2 filas)
```

`NULL|3` son los tres encargos del agente: la regla lo permite. El 206 sí es una falla:

```text
id|talon|dia|cliente|fieltro|piezas|estado
5|206|2026-11-09|3|F4|1|pendiente
8|206|2026-11-09|3|F4|1|armado
(2 filas)
```

Los encargos 2 y 3 también son iguales, pero tienen los talones 202 y 203: son dos encargos, por la regla B. Quien busque repetidos por fecha, cliente y fieltro los va a ver y puede borrar uno bueno.

¿Cuál sobra? El 8 tiene su salida, y las piezas de F4 cierran contándola una sola vez. Sobra el **5**. Si alguien lo arma, el taller hace un sombrero de más.

**Regla C.** Un armado sin salida:

```sql
SELECT e.id, e.fieltro, e.piezas FROM encargos AS e
LEFT JOIN salidas AS s ON s.encargo = e.id
WHERE e.estado = 'armado' AND s.encargo IS NULL;
```

```text
id|fieltro|piezas
9|F2|3
(1 fila)
```

Y al revés, un pendiente que ya tiene salida: `JOIN` y `e.estado = 'pendiente'`. No devuelve nada. Para mostrar que podría, en la copia corré `UPDATE encargos SET estado = 'pendiente' WHERE id = 8` y repetila: aparece el 8.

**Regla D.** Lo que tendría que quedar, por fieltro:

```sql
SELECT f.codigo, f.compradas, f.quedan, SUM(s.piezas) AS salieron,
       f.compradas - SUM(s.piezas) AS tendrian_que_quedar
FROM fieltros AS f
LEFT JOIN encargos AS e ON e.fieltro = f.codigo
LEFT JOIN salidas AS s ON s.encargo = e.id
GROUP BY f.codigo, f.compradas, f.quedan ORDER BY f.codigo;
```

```text
codigo|compradas|quedan|salieron|tendrian_que_quedar
F1|5|5|NULL|NULL
F2|15|8|3|12
F3|12|9|3|9
F4|11|9|2|9
F5|17|6|11|6
F6|7|7|NULL|NULL
(6 filas)
```

F1 y F6 dan `NULL` porque no salió ninguna pieza, no porque falte algo: compradas y quedan son iguales. En **F2** quedan 8 y, según las salidas, tendrían que quedar 12. Las otras cierran.

**El diagnóstico de F2.** El encargo 9 está armado y no tiene salida. De F2 faltan 15 − 8 = 7 piezas y hay 3 anotadas. Las 4 restantes son las del encargo 9. Renata contó 8 en el estante, y la base dice 8: el descuento **sí** se hizo. El estado también. Lo que falta es la **salida**, de **4** piezas. El encargo pedía 3: se usó una de más, y la regla C dice que puede pasar. Anotar 3 dejaría la cuenta sin cerrar.

**Lo que no se sabe:** por qué quedó a medias, quién lo hizo ni quién cargó dos veces el talón. Y que las piezas de más se rompieron es la explicación que da la regla; la base no lo dice.

## 3. Reparar los datos

| Falla | Dos maneras de apagar la alarma | Cuál es verdad |
| --- | --- | --- |
| Talón 206 | Borrar el 5, o cambiarle el número a uno | Borrar el 5: el talón es uno solo y el 8 se armó |
| Encargo 9 | Anotar la salida, o volver el 9 a `pendiente` y sumar 4 piezas a F2 | Anotar la salida: el recuento dice que las piezas no están |

**Lo esperado:** una fila borrada, la 5; una fila agregada en `salidas`, (9, 4). Quedan 11 encargos y 8 salidas. Fieltros y clientes no cambian.

```sql
BEGIN;
DELETE FROM encargos WHERE id = 5 AND talon = 206 RETURNING *;
INSERT INTO salidas VALUES (9, 4) RETURNING *;
CREATE UNIQUE INDEX un_encargo_por_talon ON encargos (talon);
COMMIT;
```

**Después.** En `usar` cambia un solo renglón, el último: ahora el talón ya usado no entra. Los encargos sin talón siguen entrando, porque dos `NULL` no cuentan como iguales para `UNIQUE`.

**Las dos pruebas.** Con la regla antes de borrar, la base contesta `UNIQUE constraint failed: encargos.talon` y no queda nada. Si borrás el 8, contesta `FOREIGN KEY constraint failed`: su salida lo nombra. También se puede dejar el 5 si pasás a él la salida y el estado del 8, y `check.sh` lo acepta. Son tres cambios en lugar de uno.

**La columna `quedan`.** Es un dato que se puede calcular, así que puede contradecirse con el resto, como en la clase 7. Las dos fallas de hoy existirían igual sin ella. La que dejaría de ser posible es un descuento olvidado. Pero se perdería una pista: la consulta de la regla C seguiría mostrando que al encargo 9 le falta la salida, y nadie sabría que fueron 4 piezas, y no las 3 pedidas, hasta contar el estante. También se perdería la regla que impide piezas en negativo. Guardarla es una decisión, con un costo: cada cambio la tiene que mantener.

## 4. Revisar los permisos

| | `fieltros` | `clientes` | `encargos` | `salidas` | vista |
| --- | --- | --- | --- | --- | --- |
| `mostrador` | ver, corregir | ver, agregar, corregir | ver, agregar, corregir | ver, agregar | — |
| `informe` | ver | — | ver | ver | ver |
| `agente` | ver | — | ver; agregar solo `cliente`, `fieltro`, `piezas` | — | ver |

Que `mostrador` no tenga permiso sobre la vista no le impide nada: ya ve la tabla.

El permiso de más está en el renglón de `fieltros`, en *Column privileges*: `quedan:` y debajo `agente=w/duenio`. La `w` es `UPDATE`. Es fácil saltearlo si mirás solo *Access privileges*, donde `agente` tiene `r`, como corresponde.

**La prueba:** `bash intentar.sh agente "UPDATE fieltros SET quedan = 0"` da `00000`. El mismo intento con `informe` da `42501`. El agente podía dejar en cero todo el estante.

**La línea de base:** las dieciséis tareas dan `00000`.

**La reparación:**

```sql
REVOKE UPDATE (quedan) ON fieltros FROM agente;
```

`REVOKE UPDATE ON fieltros FROM agente` también lo saca: en PostgreSQL, quitar un permiso de la tabla quita el mismo permiso de sus columnas. En cambio, `REVOKE ALL` le sacaría también la lectura, y una de las dieciséis tareas dejaría de andar.

**Después:** el intento da `42501` y las dieciséis siguen en `00000`.

Los once intentos guardados, antes de reparar, dan en orden: `00000`, `42501`, `00000`, **`00000`**, `00000`, `42501`, `42501`, `42501`, `42501`, `00000`, `42501`. El cuarto es el que no tendría que andar.

**La lista de OWASP, completa:**

| Punto | Antes de reparar | Con qué |
| --- | --- | --- |
| Cuentas de fábrica | desde acá no se ve | Los roles de trabajo existen, pero no sabemos con cuál entra cada programa |
| Sin administración | cumple | En `\du`, solo `postgres` tiene atributos |
| Máquinas permitidas | desde acá no se ve | Este servidor de práctica solo atiende tu cuenta: no dice nada del real |
| Solo sus bases, y separadas | desde acá no se ve | Hay una sola base del taller. No sabemos si tienen otra para pruebas |
| Solo lo necesario, y no ser la dueña | **no cumple** | `agente` puede cambiar `quedan`. Lo de la dueña sí: es `duenio` y no se usa a diario |
| Enlaces entre bases | desde acá no se ve | `\dp` y `\du` no los muestran |

Si pusiste «cumple» en alguna de las que no se ven, buscá qué salida lo muestra. Si la tenés, tu respuesta vale.

**«El permiso explica la operación a medias»:** no. El agente podía cambiar `quedan`, y en F2 `quedan` está bien: coincide con el recuento. Lo que falta es una fila en `salidas`, y ahí el agente no puede escribir ni borrar. Tampoco sabemos quién armó el 9. El permiso sobra igual.

## 5. Probar la copia

El código es `0`. Prueba que todo lo que había en `copia.sql` entró. No dice si estaba todo.

En `sombrereria` hay cuatro tablas y una vista. En `ensayo` hay tres tablas: faltan **`salidas`** y también la vista `clientes_sin_telefono`. Si partís de `ensayo`, sus tres tablas son iguales a las de la original y parece completa.

Volviendo con esta copia se pierde qué piezas salieron para cada encargo. Además, `informe` y `agente` se quedan sin los nombres de los clientes. Y como se hizo antes de reparar, trae las fallas de los datos, y el permiso de más, que está en una tabla copiada. Una copia guarda lo que hay, también lo que está mal.

La copia nueva da código `0`, tiene las cuatro tablas y la vista, y cada `diff` contesta `iguales`. `check.sh postgres` termina en `Está todo.`

**Por qué nunca dio error.** `como-se-copia.txt` nombra las tablas una por una: `-t fieltros -t clientes -t encargos`. `pg_dump` hizo lo que le pidieron. Una tabla nueva tampoco va a entrar, y otra vez sin aviso. `pg_dump` de la base entera no depende de que alguien actualice la lista. Los roles siguen sin ir en esa copia, y tampoco va quién puede conectarse a la base: eso va solo con `--create`.

**Un informe posible:**

> Renata: revisé la base con las cuatro reglas que me diste. Había cuatro problemas. El talón 206 estaba cargado dos veces; borré el encargo 5, que nunca se armó, y ahora la base rechaza un talón repetido. El encargo 9 estaba armado y le faltaba anotar la salida de 4 piezas grises; lo sé porque tu recuento coincide con lo que queda. El agente podía cambiar las piezas del estante sin que nadie se lo pidiera; ya no puede. La copia de todas las noches no guarda las salidas ni la lista de nombres; hice una entera y la restauré aparte, igual a la base. Probé antes y después las tareas del mostrador, del informe y del agente, y todas andan. No sé quién cargó dos veces el talón ni por qué quedó a medias el 9: la base no lo registra. Falta que cambies el comando de la copia de todas las noches, y no revisé quién puede llegar al servidor real.

## Dictamen

```text
talon_repetido=206
encargo_que_sobra=5
fieltro_a_medias=F2
cambio_que_falta=salida
rol_con_permiso_de_mas=agente
tabla_de_ese_permiso=fieltros
permiso_de_mas=UPDATE
tabla_que_falta_en_la_copia=salidas
```

> **Fuente:** los puntos de la parte 1, de «Creating Secure Permissions», de la [Database Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Database_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y la columna de pruebas, que es propia; estas tablas quedan bajo la misma licencia. Que quitar un permiso de la tabla lo quita de sus columnas, de [REVOKE](https://www.postgresql.org/docs/17/sql-revoke.html), en la documentación de PostgreSQL 17, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/).
