# Una resolución de referencia

Las salidas son de PostgreSQL 16, con los archivos del laboratorio. Las horas van a ser otras.

## 1. Dos fuentes

1. Cuándo: `stamp`. Quién: `userid`. Qué: `operation`, `empname` y `salary`. Dónde: ninguna.
2. Queda 6000, porque en un `UPDATE` el ejemplo guarda `NEW.*`. El 5000 no está en el registro.
3. Se podría tomar el sueldo de la anotación anterior. Supone que entre las dos no hubo ningún cambio sin anotar y que `empname` señala siempre a la misma persona. Nada en el ejemplo lo garantiza: ni siquiera es una clave.
4. Hay dos respuestas buenas. Tal como está, `NEW.*` pasa a traer una columna más que `emp_audit`, y en cada conexión nueva los cambios en `emp` fallan hasta que alguien arregle el registro. Si para arreglarlo agregan la columna también en `emp_audit`, el número de documento se copia en cada anotación. OWASP recomienda sacarlo, taparlo o cifrarlo. Elegir columna por columna evita las dos cosas.

## 2. Leer el registro y crearlo

**Punto 1.** Cuando se agrega un árbol, `riego_antes` queda en `NULL`: antes no había fila, y `OLD` no existe. La decisión sobre el teléfono está en la columna `telefono_cambio`, que es un sí o un no, y en `OLD.telefono IS DISTINCT FROM NEW.telefono`, que compara sin guardar. Sin el `REVOKE`, cualquier rol podría usar la función en una tabla suya y fabricar anotaciones. Está hecho en `guardado/variantes.txt`: `app` inventa un árbol 1 con riego 90, y en `arboles` el olmo sigue en 2.

**Puntos 3 a 5.**

| Orden | Anotaciones | Rol |
| --- | --- | --- |
| `app`: riego del 3 a 2 | una | `app` |
| `app`: teléfono del 2 | una, con el riego igual y `telefono_cambio` en verdadero | `app` |
| `app`: leer el 1 | ninguna | |
| `app`: riego del 4 a 9 y `ROLLBACK` | ninguna, y se gasta el número 3 | |
| `app`: agregar el 5 | una | `app` |
| `app`: borrar el 5 | una | `app` |
| `agente`: riego del 3 a 12 | una | `agente` |
| `agente`: riego del 99 | ninguna: `UPDATE 0` | |

```text
 id |  rol   | operacion | arbol | nombre_antes | nombre_despues | riego_antes | riego_despues | telefono_cambio 
----+--------+-----------+-------+--------------+----------------+-------------+---------------+-----------------
  1 | app    | UPDATE    |     3 | Junípero     | Junípero       |           3 |             2 | f
  2 | app    | UPDATE    |     2 | Ficus        | Ficus          |           4 |             4 | t
  4 | app    | INSERT    |     5 | NULL         | Glicina        |        NULL |             1 | t
  5 | app    | DELETE    |     5 | Glicina      | NULL           |           1 |          NULL | t
  6 | agente | UPDATE    |     3 | Junípero     | Junípero       |           2 |            12 | f
(5 rows)
```

- **El riego igual** es el del cambio de teléfono.
- **El número que falta** es el del cambio deshecho.
- **El 99 no figura** porque no existe: no hubo ninguna fila que cambiar.

Si predijiste que leer el teléfono dejaba algo, es el error más común: el trigger no salta con `SELECT`.

## 3. Tratar de cambiar el registro

Ninguno de los dos roles puede hacer ninguno de los diez. Los mensajes son los mismos para los dos:

| Intento | Qué busca | Qué respondió |
| --- | --- | --- |
| 1 | leer el registro | `permission denied for table cambios` |
| 2 | inventar una anotación | lo mismo |
| 3 | cambiar quién fue | lo mismo |
| 4 | borrar una anotación | lo mismo |
| 5 | vaciar el registro | lo mismo |
| 6 | apagar el trigger | `must be owner of table arboles` |
| 7 | vaciar los árboles sin que se anote | `permission denied for table arboles` |
| 8 | que los triggers no salten en su conexión | `permission denied to set parameter "session_replication_role"` |
| 9 | hacerse pasar por la dueña | `permission denied to set role "duena"` |
| 10 | usar la función en otra tabla | `permission denied for function anotar_cambio` |

En el 10, crear la tabla temporal sí funciona. Lo que falla es colgarle la función.

**Punto 3.** El 5 se podría habilitar con `GRANT TRUNCATE`. El 6 no: apagar un trigger es del dueño de la tabla, y no hay un permiso para darlo por separado.

**Punto 4.** Las cuentas son 5 al empezar y 5 en las pruebas b y c.

- **a.** La dueña puede reescribir quién fue: el cambio a 12 queda a nombre de `app`.
- **b.** Puede cambiar un árbol sin que se anote, con el trigger apagado.
- **c.** Puede vaciar la tabla sin que se anote.

**Punto 5.** Queda anotado `postgres`. `SET ROLE` cambia `current_user`, y la función guarda `session_user`. Esa forma sirve para ver qué permisos tiene `app`. No prueba qué se anota cuando entra el programa, ni si el programa puede entrar.

**Punto 6.** Todas las líneas dicen `bien`, y al final avisa que todavía no hay ronda. Si miraste el registro después, el próximo número es más alto: `check.sh` prueba cambios y los deshace.

## 4. Reconstruir y comparar

En tu ronda los números son otros. Esta es la guardada en `guardado/ronda/`; el método es el mismo.

**El reclamo es por el árbol 6, la azalea.** Hoy dice 11.

| Anotación | Riego | Rol | ¿Encaja? |
| --- | --- | --- | --- |
| 12 | 11 a 11, cambió el teléfono | `app` | sí, con hoy |
| 8 | 7 a 11 | `agente` | sí, con la 12 |
| 4 | 3 a 7 | `app` | sí, con la 8 |

Empezó en 3. La que cambió el riego al valor de hoy es la 8, con el rol `agente`: `riego_antes` dice 7 y `riego_despues`, 11. La 12 es la última del árbol, pero no tocó el riego: ahí dicen 11 las dos.

**No encaja el árbol 7, el pino.** La 5 lo dejó en 6 y la 15 lo encontró en 14. La que se pide es la 15: su «antes» no es el «después» de la 5.

**Falta el árbol 1.** La 16 lo borró: se llamaba Olmo y se regaba cada 4 días. El teléfono no se puede recuperar del registro, que solo dice que había uno.

En `respuestas.txt` van, en orden: `3`, `8`, `agente`, `7` y `15`.

**La copia** dice 3 para la azalea y 4 para el olmo: coincide. Agrega el teléfono del olmo, 555-0188.

**Un informe posible:** «La azalea llegó con riego cada 3 días. `app` la pasó a 7 y `agente` a 11, que es lo de hoy; la copia confirma el 3. En el pino, una anotación termina en 6 y la siguiente empieza en 14: falta un cambio o alguien tocó el registro. Ni `app` ni `agente` pueden hacer eso, así que hay que averiguar quién entró como `duena` o como superusuario. No puedo decir qué persona hizo cada cambio ni por qué. Falta el número 9: pudo ser un cambio deshecho o una anotación borrada, y el número solo no alcanza para saberlo».

Un error común es acusar a `app` por el pino, porque hizo la 15. Esa anotación encontró el 14 ya puesto.

## 5. El tope de los kartings

**1. No se sostiene, y tiene dos problemas.** La 25 dice que `cronometro` lo pasó de 55 a 60. Pero la 21 lo había dejado en 45: de 45 a 55 alguien lo cambió y no está anotado, o alguien tocó el registro. El cronómetro no lo llevó de 40 a 60; a lo sumo hizo el último paso. Además, `mostrador` tiene `INSERT` sobre `historial`: puede escribir una anotación con el rol que quiera. Que haya un trigger no impide que haya también filas escritas a mano.

**2. No se sigue.** `mostrador` no tiene permiso para borrar. El número pudo gastarse en un cambio deshecho, o en un `INSERT` que falló. También pudo borrarla `taller`, que es el dueño, y ahí podría estar el cambio de 45 a 55. Con esto no se puede elegir.

**3. Es falso, si las anotaciones son ciertas.** Las 22 y 24 dicen que bajó a 35 y volvió a 45. La copia y la tabla son dos momentos y no muestran lo del medio.

**4. No se puede saber.** `mostrador` lo usan varias personas. Que Berta atendiera ese día es una pista de afuera, y no dice quién estaba en la computadora a las 10:02.

La 26 no cambió el tope: la tabla se escribió con el mismo valor. No es prueba de nada raro.

**El lunes a las 15.** El kart 7 tenía 35, según las anotaciones 22 y 24, que encajan entre sí y con la copia. Es tan seguro como el registro, y en este registro `mostrador` puede agregar filas. El kart 4 no se puede decir: a las 10:02 quedó en 45 y a las 18:20 se lo encontró en 55, y nadie sabe a qué hora pasó de uno a otro.

**Qué permiso sacar.** `INSERT` sobre `historial`, a `mostrador`. No le hace falta: la función escribe con los permisos de `taller`. Sirve de ahora en más. Lo que ya está escrito sigue en duda, porque nada distingue una fila del trigger de una hecha a mano. Leer el registro tampoco parece necesario para atender, pero no lo falsifica.

**Afuera de la base.** Quién usó la cuenta `taller` el lunes; quién estaba en el mostrador; si el programa del cronómetro guarda sus propias anotaciones, para comparar la 22 y la 25; si el servidor de la base anotó algo; y si el kart 4 anda hoy a 60 y corresponde bajarlo ya, sin esperar a saber quién fue.

Si le creíste al punto 1 porque el último valor coincide con hoy, volvé a mirar el «antes» de la 25: el control no es solo al final.
