# Casos para validarte Datos y bases de datos

Dos casos, cada uno con su variante. Todos son **ficticios** y ninguno sale de las clases: mezclan lo que viste de la clase 1 a la 16. Ningún caso dice qué clase aplica. Parte del trabajo es elegirla.

<!-- con-niveles
**Si hacés solo lo esencial:** elegí cualquiera de los dos pares, A y A2 o B y B2. Las partes marcadas «para profundizar» son optativas y no frenan ninguna casilla.
-->

**Se resuelven en papel.** Las tablas, los registros y las salidas están **preparados**: los escribimos para el caso y no salen de un servidor que hayamos usado. Están recortados. No hace falta abrir una terminal. Las bases son de PostgreSQL, con sus opciones por defecto.

## Cómo se usan

1. **Respondé.** Elegí un caso (A o B) y respondelo **sin apuntes, sin buscar y sin ayuda**, por escrito o en voz alta grabándote. Guardá lo que respondiste, también las cuentas. Calculá entre 60 y 80 minutos para responder y unos 20 para cotejar; es una estimación, no un límite. Podés hacer una pausa después de la pregunta 3.
2. **Anotá tu confianza.** Antes de comparar, poné de 1 (muy poca) a 5 (mucha) en cada pregunta.
3. **Compará y marcá.** En «Para comparar», leé primero solo el dato nuevo. Frená ahí y escribí si acertaste, por qué y qué no demuestra ese dato. Después leé el resto y marcá la [lista](lista.md) con tu frase, tu cuenta o tu instrucción al lado de cada casilla.
4. **Otro día, la variante.** Sin mirar lo anterior, resolvé la variante del mismo caso (A2 o B2) y repetí los pasos 2 y 3. Cambia cómo se relacionan las partes: no esperes la misma respuesta.

Si un criterio queda en «todavía no», la lista dice qué repasar y cómo seguir. El [examinador](examinador.md) es opcional: un texto para pegar en tu propio asistente, que te toma un oral de práctica con casos nuevos y no decide si aprobaste.

Cada caso trae seis preguntas, una por criterio de la lista, y dos cortas de tramos anteriores, que no llevan casilla. En el SQL que escribas, un punto y coma de menos o un nombre mal copiado no cuentan. Cuenta que haga lo que decís.

**Para leer los permisos.** `r` es `SELECT`; `a`, `INSERT`; `w`, `UPDATE`, y `d`, `DELETE`. Un renglón sin nombre antes del `=` es de `PUBLIC`: vale para todos los roles. Un permiso dado sobre la tabla entera vale para todas sus columnas. En todos los casos, `duenia` creó las tablas y las vistas, y un trigger suyo anota los cambios en `cambios`, donde los demás roles no pueden escribir.

---

## Caso A · Los pagos que ya no están

Una cooperativa tiene un molino de aceite. Los productores piden turno para una tanda, llevan sus cajones de aceitunas y pagan 100 por cajón, en una o en varias veces. Esta es la base impresa el **viernes 9 de abril a las 18:00**:

```text
productores                      tandas
id | nombre | telefono           id | dia        | cajones | libres
 1 | Abel   | 555-0171           21 | 2027-04-10 |      40 |      9
 2 | Brisa  | 555-0172           22 | 2027-04-17 |      40 |     28
 3 | Corina | 555-0173
 4 | Darío  | 555-0174

turnos                                            pagos
id | productor | tanda | cajones | estado         id | turno | monto | cuando
61 |         1 |    21 |       8 | confirmado      1 |    61 |   800 | mié 07 09:20
62 |         2 |    21 |      14 | confirmado      2 |    62 |   500 | mié 07 10:05
63 |      NULL |    21 |       5 | pedido          3 |    62 |   500 | jue 08 11:30
64 |         3 |    21 |       9 | confirmado      4 |    64 |   900 | jue 08 12:10
65 |         1 |    22 |      12 | confirmado      5 |    65 |   600 | vie 09 08:40
66 |         2 |    22 |       7 | pedido          6 |    62 |   400 | vie 09 17:15
67 |         3 |    22 |       6 | confirmado      7 |    65 |   600 | vie 09 17:40
```

`turnos.productor` y `pagos.turno` son claves foráneas; `productor` puede faltar, cuando el agente anota un mensaje sin saber de quién es. En `tandas`, `cajones` es la capacidad y `libres`, lo que queda.

**Confirmar un turno son tres cambios que van juntos:** pasarlo a `confirmado`, descontar sus cajones de `libres` y anotar el primer pago. El programa del mostrador hace esto, y nada más:

```sql
UPDATE turnos SET estado = 'confirmado', cajones = 6 WHERE id = 67;
UPDATE tandas SET libres = libres - 6 WHERE id = 22;
INSERT INTO pagos (turno, monto) VALUES (67, 600);
```

Corina, dueña del turno 67, dice: «El jueves a la mañana eran 8 cajones. Ahora dice 6». Esto dice `cambios` sobre ese turno:

```text
id | cuando       | rol       | operacion | turno | cajones_antes | cajones_despues | estado_antes | estado_despues
88 | mar 06 10:05 | agente    | INSERT    |    67 |          NULL |               3 | NULL         | pedido
91 | mié 07 18:30 | mostrador | UPDATE    |    67 |             3 |               8 | pedido       | pedido
95 | vie 09 10:12 | mostrador | UPDATE    |    67 |             5 |               6 | pedido       | confirmado
```

Y estos son los permisos sobre `turnos`. No hay permisos por columna:

```text
duenia=arwdDxtm/duenia
mostrador=arw/duenia
lectura=r/duenia
agente=arw/duenia
```

Lo previsto para `agente`: leer los turnos y anotar turnos nuevos con productor, tanda y cajones, que empiezan en `pedido` (el valor por defecto). No confirma ni corrige.

El viernes a las 20:00, alguien con el rol `duenia` corrió `DROP TABLE pagos`. Todos los días a las 13:00 se hace una copia entera con `pg_dump`. Hay tres: jueves, viernes y sábado. El sábado a la mañana el mostrador anotó el turno 68: Darío, tanda 22, 4 cajones, `pedido`. Ahora es sábado, 15:00.

En la cooperativa dicen:

- Elsa: «Antes del borrado saqué la lista de turnos con nombre y monto. Hay siete turnos y salieron siete filas: están todos». Su consulta:

  ```sql
  SELECT t.id, p.nombre, g.monto
  FROM turnos AS t
  JOIN productores AS p ON p.id = t.productor
  JOIN pagos AS g ON g.turno = t.id;
  ```

- Fabián: «Cada productor lleva como mucho un turno por tanda. Pongamos `UNIQUE (productor, tanda, cajones)`».
- Gabriel: «Con `REVOKE UPDATE ON turnos FROM agente`, el agente ya no puede confirmar».
- Hilda: «Restauremos la copia del sábado, que es la más nueva, sobre la base que está en uso».

1. **Consultar.** Con la base del viernes: ¿qué turnos salen en las siete filas de Elsa, cuántas veces cada uno, y cuáles faltan? Escribí una consulta que muestre **todos** los turnos, el nombre de quien lo pidió y cuánto pagó en total. ¿Cuántas filas tiene que dar y por qué?
2. **Poner una regla.** ¿Qué deja pasar la regla de Fabián? Escribí la que corresponde, una fila que acepta y otra que rechaza. ¿Qué deja pasar todavía la tuya?
3. **Todo o nada.** Con la base del viernes: ¿en qué punto quedó la confirmación del turno 67? Decí con qué datos lo sabés. Reescribí el programa para que no pueda quedar a medias. Si lo cortan después del segundo cambio, ¿qué queda con el tuyo, y qué mirarías para demostrarlo?
4. **Reconstruir.** ¿Cuántos cajones tenía el turno 67 el miércoles a las 19:00, y cuántos el jueves a la mañana? ¿Qué prueba el registro y qué no? ¿Quién pudo hacerlo? ¿Qué otra cosa del caso achicaría la duda?
5. **Dar y quitar permisos.** ¿Qué deja de funcionar con lo de Gabriel y qué no? Dejá los permisos como están previstos. Escribí dos intentos que tienen que fallar y uno que tiene que andar, con el rol y el código que esperás.
6. **Recuperar.** ¿Qué copia usás, dónde la restaurás y cómo vuelve `pagos` a la base en uso? Antes de leer «Para comparar», escribí cuántos pagos va a tener la base restaurada, cuáles se perdieron y cuántas filas va a dar tu consulta de la pregunta 1 cuando termines.
7. **De otros tramos.** Un script corre `copiar && avisar`. ¿Cuándo no se ejecuta `avisar`? Y: «si un turno está confirmado, tiene un pago». ¿Qué turno desmiente esa frase, y cuál no la desmiente aunque no tenga pagos?

### Para comparar (A)

**Dato nuevo, también preparado.** Restauraron la copia del viernes en una base nueva, `ensayo`, y la del jueves en otra, `jueves`:

```text
ensayo:  pagos, 5 filas, 3300 en total. turnos, 7 filas.
jueves:  turno 67, 5 cajones, estado pedido.
```

Pasaron `pagos` de `ensayo` a la base en uso y cargaron a mano dos pagos que estaban en la hoja impresa. La consulta corregida dio 8 filas.

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Consultar.** Salen 61 una vez, 62 tres, 64 una y 65 dos: 1 + 3 + 1 + 2 = 7. Faltan 63, que no tiene productor ni pagos, y 66 y 67, que no tienen pagos. Tres que faltan y tres repeticiones de más: el total coincide de casualidad. Una consulta que sirve:

  ```sql
  SELECT t.id, p.nombre, SUM(g.monto) AS pagado
  FROM turnos AS t
  LEFT JOIN productores AS p ON p.id = t.productor
  LEFT JOIN pagos AS g ON g.turno = t.id
  GROUP BY t.id, p.nombre;
  ```

  Son 7 filas: `LEFT JOIN` conserva cada turno, el `id` de `productores` no se repite, y `GROUP BY` vuelve a juntar los pagos de cada turno. El 63, el 66 y el 67 quedan con `NULL` en `pagado`. También vale resumir los pagos aparte, o hacer dos consultas. Clases 3, 4 y 5.
- **Poner una regla.** La de Fabián deja pasar a Abel dos veces en la tanda 21, si los cajones son distintos: agregar columnas la vuelve más tolerante. La que corresponde: `UNIQUE (productor, tanda)`. Acepta (4, 21, 3), porque Darío no tiene turno en esa tanda. Rechaza (1, 21, 3). Se puede agregar ya, porque ningún par se repite. Todavía deja pasar varios turnos sin productor en la misma tanda, porque dos `NULL` no cuentan como iguales: acá hace falta, y alguien tiene que revisar esos turnos cuando se sepa de quién son. Clases 3, 1 y 8.
- **Todo o nada.** Quedó hecho solo el primer cambio. El turno dice `confirmado`; en la tanda 22 hay 28 libres, que es 40 − 12, sin descontar los 6; y no hay ningún pago del 67. Es lo que dejaría un corte después del primer `UPDATE`. Que haya sido un corte se deduce: alguien pudo cambiar el estado a mano. El programa corregido empieza con `BEGIN`, termina con `COMMIT` solo si los tres salieron bien y si no, `ROLLBACK`; además mira que cada `UPDATE` haya cambiado una fila. Cortado después del segundo cambio, queda lo de antes: `pedido`, 28 libres y ningún pago. Para demostrarlo se miran **los tres** lugares desde otra conexión. Para reparar hay que saber si Corina pagó: completar o volver a `pedido` dejan las tablas de acuerdo, y una sola cuenta lo que pasó. Clases 9 y 16.
- **Reconstruir.** El miércoles a las 19:00 tenía 8, el valor nuevo de la 91. El jueves a la mañana no se sabe con el registro: 8, 5 u otro número, si falta más de un cambio. La 91 lo dejó en 8 y la 95 lo encontró en 5. Eso prueba que falta al menos un cambio, o que alguien tocó el registro. No prueba quién ni cuándo, dentro de ese rato. Quedan `duenia` y quien administre el servidor: los demás no pueden apagar el trigger ni escribir en `cambios`. Los números que faltan en `id` no prueban nada: pueden ser de otros turnos o de un `ROLLBACK`. La copia del jueves achica la duda. El dato nuevo dice 5: lo que falta anotar pasó entre el miércoles a las 18:30 y el jueves a las 13:00. Corina pudo tener razón esa mañana. Clase 15.
- **Dar y quitar permisos.** Deja de poder cambiar turnos que ya están. Sigue leyendo, y sigue anotando turnos con cualquier valor: puede cargar uno **ya confirmado**. Lo previsto:

  ```sql
  REVOKE INSERT, UPDATE ON turnos FROM agente;
  GRANT INSERT (productor, tanda, cajones) ON turnos TO agente;
  ```

  Como `agente`, tienen que dar `42501` cambiar el estado del 66 y anotar un turno que diga `estado`. Tiene que dar `00000` anotar uno con las tres columnas previstas. Los mismos dos intentos que fallan, con `mostrador`, tienen que andar: así se sabe que la instrucción está bien escrita. Si probás el último con (1, 21, 3) después de poner la regla, da un error de la regla, y eso no dice que falte el permiso. Clases 14 y 13.
- **Recuperar.** La del viernes: es la más nueva **de antes** del borrado. La del sábado no tiene `pagos`. Se restaura en una base nueva y se trae solo esa tabla, por ejemplo con `pg_dump -t pagos` desde `ensayo`. Reemplazar la base entera perdería el turno 68 y todo lo demás que pasó desde el viernes a las 13:00. Los pagos vuelven con 5 filas: 800 + 500 + 500 + 900 + 600 = 3300. Faltan el 6 y el 7, 1000 en total, y están en la hoja impresa. La consulta da 8 filas, porque ahora hay 8 turnos. También hay que mirar que hayan vuelto la clave foránea y los permisos de la tabla. **No demuestra** que no haya habido un pago entre las 18:00 y las 20:00 del viernes: no estaría en la copia ni en la hoja. Clase 14.
- **De otros tramos.** `avisar` no se ejecuta si `copiar` termina con un código distinto de 0. La desmiente el 67, confirmado y sin pago. El 63 y el 66 no la desmienten: no están confirmados, y la frase no habla de ellos.

---

## Caso A2 · Variante (otro día)

Un lavadero de alfombras tiene dos máquinas. Cada una usa agua de un tanque de 400 litros. Esta es su base, el **martes 4 de mayo a las 9:00**:

```text
clientes                    alfombras                 maquinas
id | nombre | telefono      id | cliente | metros     id | tanque | agua
 1 | Ema    | 555-0181      31 |       1 |      6     M1 |    400 |  210
 2 | Félix  | 555-0182      32 |       1 |      4     M2 |    400 |  220
 3 | Ema    | 555-0183      33 |       2 |      9
 4 | Gina   | 555-0184      34 |       3 |      5
                            35 |       4 |      7

lavados
 id | alfombra | maquina | litros | estado    | inicio    | fin
701 |       31 | M1      |     60 | terminado | lun 09:30 | lun 10:20
702 |       33 | M1      |     90 | terminado | lun 10:40 | lun 12:10
703 |       31 | M2      |     60 | terminado | lun 11:00 | lun 11:45
704 |       34 | M2      |     50 | en curso  | mar 08:30 | NULL
705 |       32 | M1      |     40 | en curso  | mar 08:35 | NULL
706 |       35 | M2      |     70 | terminado | lun 15:00 | NULL
```

Las columnas que nombran a otra tabla (`cliente`, `alfombra`, `maquina`) son claves foráneas y no pueden faltar. **Empezar un lavado son dos cambios que van juntos:** descontar los litros de `agua` y anotar el lavado.

Hoy, a las 8:50, un script quiso empezar un lavado con `psql -f empezar.sql`, sin más opciones. Esta es su salida:

```text
BEGIN
UPDATE 1
psql:empezar.sql:3: ERROR:  insert or update on table "lavados" violates foreign key constraint "lavados_alfombra_fkey"
DETAIL:  Key (alfombra)=(39) is not present in table "alfombras".
ROLLBACK
```

El archivo tenía cuatro instrucciones: `BEGIN`, un `UPDATE` que resta 60 al agua de `M1`, un `INSERT` del lavado y `COMMIT`. `psql` terminó con código 0.

La Ema del número 3 dice que su alfombra, la 34, mide 8 metros y no 5. Esto dice `cambios` sobre la 34. Lo que se hace desde la página entra con el rol `web`, sea quien sea:

```text
id | cuando    | rol | operacion | alfombra | metros_antes | metros_despues
12 | lun 09:00 | web | INSERT    |       34 |         NULL |              8
14 | lun 16:40 | web | UPDATE    |       34 |            8 |              3
15 | mar 08:15 | web | UPDATE    |       34 |            3 |              5
```

Permisos: `web=arw` sobre las cuatro tablas y `etiquetas=r` sobre `clientes`, `alfombras` y `clientes_sin_telefono`, una vista con `id` y `nombre`. El rol `etiquetas` imprime etiquetas con la medida y el nombre. No tiene que ver teléfonos.

Hoy a la tarde pasan la base a un servidor nuevo. Hicieron una copia con `pg_dump` el lunes a las 22:00 y, para ensayar, la van a restaurar en ese servidor, en una base vacía, con `psql -X -d ensayo < copia.sql`. En el servidor nuevo solo existe el rol `postgres`, el superusuario.

En el lavadero dicen:

- Hugo: «En la lista de lavados con el nombre del cliente, Ema sale cuatro veces. Pongan `SELECT DISTINCT` y listo».
- Iris: «Para que nadie cargue horarios absurdos: `CHECK (fin > inicio)`».
- Hugo: «El script terminó con código 0 y tenía su `COMMIT`: el agua se descontó».
- Iris: «En `cambios` falta el número 13. Alguien borró una anotación».
- Juana: «Saquémosle a `etiquetas` el `SELECT` sobre `clientes`, y a `web` el `SELECT` sobre `lavados`: `web` solo escribe ahí».

1. **Consultar.** La lista de lavados que muestra metros y nombre une `lavados`, `alfombras` y `clientes`. ¿Cuántas filas da y por qué? ¿Qué pasa con lo de Hugo, si las columnas son solo `nombre` y `metros`? Después escribí una consulta nueva: por **cliente**, cuántos lavados terminados tiene, también quien no tiene ninguno. ¿Cuántas filas tiene que dar?
2. **Poner una regla.** La regla del lavadero: un lavado `terminado` tiene su hora de fin, posterior a la de inicio, y uno `en curso` no tiene. `estado` admite solo esos dos valores. `estado` e `inicio` ya tienen `NOT NULL`. ¿Qué deja pasar lo de Iris? Escribí la regla, una fila que acepta y otra que rechaza. ¿Se puede agregar hoy?
3. **Todo o nada.** ¿Cuánta agua tenía `M1` después del script, si antes tenía 210? ¿Qué parte de la salida lo dice? ¿Y si el archivo no hubiera tenido `BEGIN` ni `COMMIT`? ¿Qué mirarías para demostrar que no quedó a medias?
4. **Reconstruir.** ¿Cuánto decía la 34 el lunes a las 12:00 y a las 20:00? ¿Qué contestás sobre el número 13? ¿Se puede saber quién puso 3, y cuánto mide la alfombra?
5. **Dar y quitar permisos.** Decí qué deja de funcionar y qué no con cada uno de los dos cambios de Juana. ¿Cuál harías? Escribí un intento que tiene que fallar y uno que tiene que andar, con el rol y el código que esperás.
6. **Recuperar.** Antes de leer «Para comparar», escribí qué va a pasar en el ensayo: con qué código termina, qué va a estar bien y qué no, cuántos metros va a decir la 34 y qué va a recibir `etiquetas` al pedir los nombres. Después crean los roles en el servidor nuevo y `etiquetas` prueba otra vez **en la misma base** `ensayo`: ¿qué recibe ahora? ¿Cómo lo harías bien?
7. **De otros tramos.** Un archivo tiene permisos `-rw-r-----`, y una cuenta no es la dueña ni está en su grupo. ¿Puede leerlo? Y: una función de Python devuelve `False` cuando falla y el programa no mira ese valor. ¿Qué parte del script de las 8:50 se le parece?

### Para comparar (A2)

**Dato nuevo, también preparado.** El ensayo:

```text
$ psql -X -d ensayo < copia.sql
...
ERROR:  role "duenia" does not exist
ERROR:  role "web" does not exist
ERROR:  role "etiquetas" does not exist
...
código de salida: 0

como postgres:   clientes 4, alfombras 5, maquinas 2, lavados 4; alfombra 34, 3 metros
como etiquetas:  FATAL:  role "etiquetas" does not exist

(crean los roles)
como etiquetas:  ERROR:  permission denied for view clientes_sin_telefono
```

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Consultar.** Da 6, una por lavado: cada lavado tiene una sola alfombra, que existe, y cada alfombra, un solo cliente. Ema sale cuatro veces y está bien: son tres lavados de la 1 y uno de la 3. Con `DISTINCT` sobre `nombre` y `metros` salen 5: el 701 y el 703 se vuelven uno solo, y sigue sin verse que hay dos Emas. Lo que falta es el `id` del cliente. La consulta nueva:

  ```sql
  SELECT c.id, c.nombre, COUNT(l.id) AS terminados
  FROM clientes AS c
  LEFT JOIN alfombras AS a ON a.cliente = c.id
  LEFT JOIN lavados AS l ON l.alfombra = a.id AND l.estado = 'terminado'
  GROUP BY c.id, c.nombre;
  ```

  Son 4 filas, una por cliente: Ema (1), 2; Félix, 1; Ema (3), 0; Gina, 1. Con la condición del estado en `WHERE` se pierde la Ema 3. Con `COUNT(*)` ella figura con 1. Agrupando solo por `nombre` salen 3 filas y se mezclan dos personas. Control: 2 + 1 + 0 + 1 = 4 lavados terminados. Clases 4 y 5.
- **Poner una regla.** Lo de Iris deja pasar un `terminado` sin fin, porque la comparación con `NULL` no da falso, y un `en curso` con fin. Una forma de escribirla:

  ```sql
  CHECK ((estado = 'en curso' AND fin IS NULL)
      OR (estado = 'terminado' AND fin IS NOT NULL AND fin > inicio))
  ```

  Acepta un lavado en curso sin fin. Rechaza uno terminado sin fin, o uno que termina antes de empezar. Hoy no se puede agregar: la fila 706 no la cumple y la base rechaza el cambio. Primero hay que averiguar a qué hora terminó. Inventar una hora deja la regla contenta y la tabla falsa. Clases 3, 8 y 16.
- **Todo o nada.** Tenía 210. El `INSERT` falló y dejó la transacción abortada; el `COMMIT` del final contestó `ROLLBACK`, y eso deshizo también el `UPDATE 1`. Sin `BEGIN` ni `COMMIT`, cada instrucción se guarda sola: quedaban 150 litros y ningún lavado. El código 0 dice que `psql` llegó al final del archivo. Para demostrarlo se miran los dos lugares: 210 en `maquinas` y ningún lavado nuevo. Hay un control más: 400 − 60 − 90 − 40 = 210, así que el agua coincide con los lavados anotados. Clases 9 y 14.
- **Reconstruir.** A las 12:00, 8; a las 20:00, 3. Las tres anotaciones encajan entre sí y con el 5 de hoy. El 13 no prueba un borrado: puede ser de otra alfombra, porque esta es solo la parte de la 34, o de un cambio que terminó en `ROLLBACK`. Se sabe que el 3 entró con el rol `web`, no qué persona lo escribió. Y el registro dice qué se anotó, no cuánto mide la alfombra: para eso hay que medirla. Que todo encaje tampoco prueba que esté todo. Clase 15.
- **Dar y quitar permisos.** Sacarle a `etiquetas` la tabla `clientes` está bien. Deja de leer los teléfonos; sigue viendo los nombres por la vista, que lee con los permisos de `duenia`. Si algún programa suyo consulta la tabla directo, se rompe: hay que mirarlo antes. Sacarle a `web` el `SELECT` sobre `lavados` rompe el trabajo: `UPDATE lavados SET estado = 'terminado' WHERE id = 704` da `42501`, porque para encontrar la fila hay que leer `id`. Anotar un lavado nuevo sigue andando, y también un `UPDATE` sin `WHERE` que no lea nada, justo el más peligroso. Un par que sirve, como `etiquetas`: `SELECT telefono FROM clientes`, `42501`; `SELECT nombre FROM clientes_sin_telefono`, `00000`. Clases 14 y 13.
- **Recuperar.** Termina con código 0 aunque hubo errores. Las filas están y las reglas de las tablas también. No hay dueño ni permisos, porque esas órdenes nombran roles que no existen. Las tablas dicen lo del lunes a las 22:00: 4 lavados, porque el 704 y el 705 son del martes, y la 34 con 3 metros, lo que decía el registro para las 20:00. Son dos caminos distintos que coinciden. `etiquetas` no entra. Crear el rol después cambia el error y no lo arregla: las órdenes que fallaron no se repiten. Bien hecho: crear los roles primero, restaurar en otra base vacía con `-v ON_ERROR_STOP=1 -1`, y probar con cada rol. Y para la mudanza de verdad, una copia nueva, hecha con los programas parados. **No demuestra** cuánto va a tardar la mudanza ni que la copia de hoy sirva. Clase 14.
- **De otros tramos.** No puede: le tocan los tres últimos permisos, que están vacíos. Se le parece el código 0: el script sigue de largo si nadie mira la salida.

---

## Caso B · Está todo entregado

Una fábrica de fideos toma pedidos de dos maneras. En el mostrador los carga una persona. Los mensajes los carga un agente, que anota el número de mensaje: **cada mensaje es un solo pedido**. Cada pedido reserva sus kilos, que se descuentan de `quedan`; si se anula, vuelven. Esta es la base, el **jueves 10 de junio a las 11:00**:

```text
clientes                   fideos
id | nombre | telefono     id | tipo      | hechos | quedan
 1 | Lalo   | 555-0191     F1 | tirabuzón |     40 |     15
 2 | Mirta  | 555-0192     F2 | moño      |     20 |      8
 3 | Nino   | 555-0193     F3 | cinta     |     12 |      4
 4 | Olga   | 555-0194

pedidos                                                    entregas
 id | mensaje | cliente | fideo | kilos | estado           id | pedido | dia
401 |    9001 |       1 | F1    |    10 | reservado         1 |    401 | mié 09
402 |    9002 |       2 | F2    |     6 | reservado         2 |    403 | mié 09
403 |    NULL |       2 | F2    |     6 | reservado         3 |   NULL | mié 09
404 |    9001 |       1 | F1    |    10 | reservado
405 |    NULL |       3 | F3    |     8 | anulado
406 |    9005 |       4 | F3    |     8 | reservado
407 |    NULL |       1 | F1    |     5 | reservado
```

Todo lo que nombra a otra tabla es clave foránea. `entregas.pedido` puede faltar, si quien reparte no anotó el número. Mirta confirma que hizo dos pedidos iguales: uno por mensaje y otro en el mostrador.

El agente anota así, dentro de una transacción. Los valores son los de cada mensaje:

```sql
BEGIN;
UPDATE fideos SET quedan = quedan - 3 WHERE id = 'F3' AND quedan >= 3;
INSERT INTO pedidos (mensaje, cliente, fideo, kilos) VALUES (9011, 1, 'F3', 3);
COMMIT;
```

Si alguna instrucción da error, hace `ROLLBACK`. No mira nada más.

Esto dice `cambios` sobre los pedidos 402 y 406:

```text
id | cuando       | rol       | operacion | pedido | kilos_antes | kilos_despues
47 | mar 08 09:10 | agente    | INSERT    |    402 |        NULL |             4
49 | mar 08 15:25 | mostrador | UPDATE    |    402 |           4 |             9
52 | mié 09 08:05 | agente    | INSERT    |    406 |        NULL |             8
54 | mié 09 13:30 | agente    | UPDATE    |    402 |           9 |             6
```

Permisos sobre `clientes`:

```text
duenia=arwdDxtm/duenia
mostrador=arw/duenia
agente=r/duenia
=r/duenia
```

Lo previsto: `agente` y `lectura` ven los nombres y no los teléfonos. Para eso está la vista `clientes_sin_telefono`, y los dos ya tienen `SELECT` sobre ella.

En la fábrica dicen:

- Nora: «Busqué lo reservado que falta entregar y no salió nada. Está todo entregado». Su consulta:

  ```sql
  SELECT id FROM pedidos
  WHERE estado = 'reservado' AND id NOT IN (SELECT pedido FROM entregas);
  ```

- Otto: «El 401 y el 404 son el mismo mensaje, cargado dos veces. Con `UNIQUE (cliente, fideo, kilos)` no pasa más».
- Otto: «Con `quedan >= 3` en el `UPDATE`, no se puede reservar de más».
- Olga, por teléfono: «Yo pedí 5 kilos, no 8. Alguien me lo cambió».
- Pilar: «`REVOKE SELECT ON clientes FROM agente`, y el agente deja de ver teléfonos».

1. **Consultar.** ¿Por qué la consulta de Nora no trae nada? Escribí una que muestre los pedidos reservados sin entrega anotada, con el nombre del cliente y el tipo de fideo. ¿Cuántas filas tiene que dar, y cuáles? ¿Qué no se puede afirmar de ellas?
2. **Poner una regla.** ¿Qué pasa con la regla de Otto? Escribí la que corresponde, una fila que acepta y otra que rechaza. ¿Qué hay que hacer antes de agregarla, con cuál de los dos pedidos y qué número de otra tabla cambia?
3. **Todo o nada.** Quedan 4 kilos de `F3`. Dos copias del agente atienden a la vez los mensajes 9011 y 9012, de 3 kilos cada uno. La segunda llega al `UPDATE` antes de que la primera confirme. En PostgreSQL, el segundo `UPDATE` espera a que la primera termine y vuelve a mirar su condición. Contá paso a paso qué recibe cada una y qué queda guardado. ¿Con qué cuenta se ve que está mal? ¿Qué le falta al programa? Y si cortan a la primera justo antes de su `COMMIT`, ¿qué queda?
4. **Reconstruir.** ¿Cuántos kilos tenía el 402 el martes a las 18:00, y quién lo dejó en 6? ¿Qué le contestás a Olga con el registro? Nora dice que el miércoles a las 11:00 bajó el 402 a 2, vio `UPDATE 1` y que el registro «se lo comió»: ¿qué pudo pasar?
5. **Dar y quitar permisos.** ¿Qué cambia con lo de Pilar? Escribí lo que hace falta para llegar a lo previsto. ¿Qué deja de funcionar y qué no? Escribí un intento que tiene que fallar y uno que tiene que andar, con el rol y el código que esperás.
6. **Recuperar.** A las 12:00 dejan bien el pedido repetido, la regla y los permisos. A las 15:00 anotan la entrega del 407. A las 16:00, por error, borran la tabla `entregas`. La última copia entera es de hoy a las 2:00, y nadie había cambiado nada desde anoche hasta las 12:00. Nora propone reemplazar la base en uso por esa copia. Antes de leer «Para comparar», escribí qué va a tener la copia al restaurarla en una base nueva: entregas, pedidos, `quedan` de `F1`, qué pasa si se carga otra vez el mensaje 9001 y si el agente ve teléfonos. ¿Qué harías?
7. **De otros tramos.** Un agente recibe un timeout, no sabe si su pedido entró y lo manda de nuevo. ¿Qué tendría que tener el pedido para que repetirlo no haga daño? Y: ¿qué se afectó con el pedido repetido, confidencialidad, integridad o disponibilidad?

### Para comparar (B)

**Dato nuevo, también preparado.** Restauraron la copia de las 2:00 en `ensayo`:

```text
entregas 3, pedidos 7, F1: quedan 15
INSERT con el mensaje 9001, como agente:   INSERT 0 1
SELECT telefono FROM clientes, como agente: 4 filas
```

Trajeron solo `entregas` a la base en uso y volvieron a anotar la del 407. Ahí, el mismo `INSERT` da `23505` (valor repetido) y el mismo `SELECT`, `42501`.

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Consultar.** La lista de `entregas` tiene un `NULL`. Para el 402, «no está en la lista» queda en «no se sabe», y `WHERE` solo deja pasar lo verdadero. Con esa lista no puede salir ninguna fila. Una que sirve:

  ```sql
  SELECT p.id, c.nombre, f.tipo
  FROM pedidos AS p
  JOIN clientes AS c ON c.id = p.cliente
  JOIN fideos AS f ON f.id = p.fideo
  LEFT JOIN entregas AS e ON e.pedido = p.id
  WHERE p.estado = 'reservado' AND e.pedido IS NULL;
  ```

  Son 4: 402, 404, 406 y 407. La cuenta: 7 pedidos, menos 1 anulado, menos 2 con entrega. Las uniones con `clientes` y `fideos` no agregan ni sacan filas: cada pedido tiene uno de cada uno. No se puede afirmar que los cuatro estén sin entregar: la entrega 3 es de algún pedido y no se sabe de cuál. Clases 3, 4 y 16.
- **Poner una regla.** La de Otto rechazaría los dos pedidos de Mirta, que son legítimos. Además hoy no se puede agregar, por esos dos y por el repetido. La que corresponde: `UNIQUE (mensaje)`. Acepta otro pedido del mostrador, sin mensaje, y rechaza otro con el 9001. Antes hay que resolver el repetido. Conviene borrar el 404: el 401 tiene la entrega. Anularlo no alcanza, porque la fila sigue teniendo el 9001. Y vuelven 10 kilos a `F1`: de 15 a 25, porque la carga repetida también los había descontado. Todo en una transacción. La regla no frena un mensaje repetido por la persona con otro número. Clases 3, 1, 8 y 16.
- **Todo o nada.** La primera descuenta y queda 1. La segunda espera. Cuando la primera confirma, la base revisa otra vez la condición: 1 no llega a 3, y contesta `UPDATE 0`. No es un error, así que el programa sigue, anota el pedido y confirma. Quedan 1 kilo y **dos** pedidos de 3. La cuenta: hechos 12, y 1 + 8 + 3 + 3 = 15. Otto tiene razón a medias: `quedan` no baja de más, y se reserva de más igual. Falta mirar cuántas filas cambió el `UPDATE` y, si no fue una, `ROLLBACK`. Si cortan a la primera antes del `COMMIT`, no queda nada de ella; la segunda recibe `UPDATE 1` y reserva bien. Clases 9 y 10.
- **Reconstruir.** El martes a las 18:00, 9. Lo dejó en 6 una conexión con el rol `agente`; el motivo no está. A Olga: el pedido entró con 8 y nadie lo cambió después, según el registro. Que entrara con 8 no dice que ella haya pedido 8: hay que leer el mensaje 9005. Nora pudo haber terminado en `ROLLBACK`, o cerrado sin `COMMIT`: el `UPDATE 1` y la anotación se deshicieron juntos. El 53, que falta y cae a esa hora, puede ser eso o el cambio de otro pedido: no lo prueba. La cadena no tiene saltos: la 54 encontró 9, lo que había dejado la 49. Clases 9 y 15.
- **Dar y quitar permisos.** No cambia nada: el agente sigue leyendo por el renglón de `PUBLIC`. Hace falta también `REVOKE SELECT ON clientes FROM PUBLIC`. Con los dos, `agente` y `lectura` dejan de leer la tabla y siguen viendo los nombres por la vista. `mostrador` no pierde nada, porque tiene su propio permiso. Cualquier otro rol que leía la tabla por `PUBLIC` deja de poder, y hay que ver si alguno lo necesitaba. Como `agente`: `SELECT telefono FROM clientes`, `42501`; `SELECT nombre FROM clientes_sin_telefono`, `00000`. El mismo `SELECT telefono`, con `mostrador`, tiene que andar. Clases 14 y 13.
- **Recuperar.** La copia es de antes de las reparaciones y las deshace: vuelven el 404, los 15 kilos y el permiso de `PUBLIC`, y la regla no está. Por eso el 9001 entra otra vez y el agente ve los teléfonos. Tiene 3 entregas; la del 407 es posterior. Conviene restaurar en una base nueva, traer solo `entregas` y anotar la del 407 de nuevo. Las tres filas entran, porque los pedidos 401 y 403 siguen estando. **No demuestra** que no falte otra entrega hecha entre las 2:00 y las 16:00: hay que preguntarle a quien reparte. Después conviene hacer una copia nueva, con las reparaciones adentro. Clases 14 y 16.
- **De otros tramos.** Un identificador propio, que sea el mismo en los dos intentos: el número de mensaje, si la base no lo deja repetir. Se afectó la integridad: la base afirma un pedido que no existió.

---

## Caso B2 · Variante (otro día)

Un barrio organiza un corso, con murgas que actúan en dos escenarios. Esta es la base, impresa el **viernes 5 de febrero a las 10:00**:

```text
murgas                     funciones                                     ventas
id | nombre | telefono     id | escenario | dia        | vendidas        id | codigo | funcion | entradas
 1 | Andén  | 555-0161     81 | plaza     | 2027-02-06 |      120         1 | V1     |      81 |       50
 2 | Bruma  | 555-0162     82 | estación  | 2027-02-06 |       60         2 | V2     |      81 |       70
 3 | Calma  | 555-0163     83 | plaza     | 2027-02-13 |        0         3 | V3     |      82 |       60

actuaciones
id | funcion | murga | minutos | estado
 1 |      81 |     1 |      30 | aprobada
 2 |      81 |     2 |      45 | aprobada
 3 |      82 |     3 |      40 | aprobada
 4 |      82 |     1 |      30 | pedida
 5 |      82 |     2 |      35 | pedida
```

Lo que nombra a otra tabla es clave foránea y no puede faltar. `codigo` es único. **Vender son dos cambios que van juntos:** anotar la venta y sumar las entradas en `vendidas`.

El programa de ventas hace, en este orden: `BEGIN`, el `INSERT`, el `UPDATE`, manda un correo que dice «Compra confirmada» y `COMMIT`. Hoy a las 9:40 se cortó la conexión en medio de la venta `V4`, de 20 entradas para la función 82. El programa no sabe si llegó a confirmar. El correo salió.

El trigger que escribe `cambios` corre con los permisos de `duenia` y, en la columna `rol`, guarda `current_user`. Sobre los minutos dice:

```text
 id | cuando       | rol    | operacion | actuacion | minutos_antes | minutos_despues
301 | lun 01 11:00 | duenia | INSERT    |         4 |          NULL |              45
305 | mié 03 17:20 | duenia | UPDATE    |         4 |            45 |              20
309 | jue 04 19:45 | duenia | UPDATE    |         4 |            20 |              30
310 | vie 05 09:00 | duenia | UPDATE    |         2 |            40 |              45
```

Permisos sobre `actuaciones`: `web=arw` y `agente=arw`. No hay permisos por columna. Lo previsto para `agente`: leer las actuaciones y corregir los minutos. No agrega ni aprueba.

En la organización dicen:

- Quique: «Hice el resumen por función. La 81 vendió 240 entradas». Su consulta:

  ```sql
  SELECT f.id, SUM(a.minutos) AS minutos, SUM(v.entradas) AS entradas
  FROM funciones AS f
  JOIN actuaciones AS a ON a.funcion = f.id
  JOIN ventas AS v ON v.funcion = f.id
  GROUP BY f.id;
  ```

- Rita: «Dos reglas nuevas: una murga actúa una sola vez por función, y las actuaciones de una función no suman más de 90 minutos. Las dos con restricciones».
- Sergio: «Si salió el correo, la venta se guardó».
- Rita: «Los minutos de la 4 los cambió la dueña: lo dice el registro».
- Quique: «Con `REVOKE UPDATE (estado) ON actuaciones FROM agente`, el agente ya no aprueba».

1. **Consultar.** ¿Cuántas filas arma la unión de Quique **antes** de agrupar, y qué pasa con cada función? Corregí el resumen: por función, minutos y entradas, también las que no tienen nada. Podés usar más de una consulta. ¿Cuántas filas tiene que dar y con qué total lo controlás? Después escribí una que una tres tablas y muestre cada actuación con el nombre de la murga y el día: ¿cuántas filas da, y por qué?
2. **Poner una regla.** ¿Cuál de las dos reglas de Rita se puede escribir con una restricción sobre estas columnas y cuál no? Escribí la que se puede, una fila que acepta y otra que rechaza. ¿Quién cuida la otra, y cómo se ve si hoy se cumple?
3. **Todo o nada.** ¿Qué pudo quedar en la base de la venta `V4`? Con la base de las 10:00, ¿qué quedó, y qué dos datos lo muestran? ¿Qué hay que hacer antes de repetirla? ¿Qué cambiarías en el orden del programa, y qué problema queda igual?
4. **Reconstruir.** ¿Cuántos minutos tenía la actuación 4 el jueves al mediodía? ¿Qué contestás a lo de Rita? ¿Qué cambiarías en el registro, y qué pasa con lo ya anotado?
5. **Dar y quitar permisos.** ¿Qué deja de funcionar con lo de Quique y qué no? Dejá los permisos como están previstos. Escribí dos intentos que tienen que fallar y uno que tiene que andar, con el rol y el código que esperás.
6. **Recuperar.** El viernes a las 11:00, `web` corrió `UPDATE actuaciones SET minutos = 30`, sin `WHERE`, y confirmó. Hay una copia de las 3:00 de ese día. Entre las 10:00 y las 11:00 no hubo otros cambios. El trigger anota cambios de filas, y no que se borre una tabla. Antes de leer «Para comparar», escribí qué minutos tiene cada actuación en la copia y cuáles va a mostrar el registro como valor anterior de ese `UPDATE`. ¿Con cuál recuperarías los minutos, y por qué? ¿Y si en vez de eso hubieran borrado la tabla con `DROP TABLE`?
7. **De otros tramos.** Alguien dice: «El registro tiene un solo nombre, así que lo hizo una sola persona». ¿Qué dato haría falta para sostenerlo? Y: ¿qué muestra `print(total)` si `total` empieza en 0 y se le suma cada número de `[50, 70]` **dos** veces?

### Para comparar (B2)

**Dato nuevo, también preparado.** Los minutos de las cinco actuaciones, de la 1 a la 5:

```text
copia de las 3:00, restaurada en otra base:                30, 40, 40, 30, 35
valor anterior de las anotaciones 311 a 315, de las 11:00: 30, 45, 40, 30, 35
```

En las cinco anotaciones, el valor nuevo es 30.

¿Acertaste? Explicá la coincidencia o la diferencia, y qué no demuestran estos datos. **Escribilo antes de seguir leyendo.**

- **Consultar.** Arma 7: la 81 tiene 2 actuaciones y 2 ventas, 2 × 2 = 4; la 82, 3 × 1 = 3; la 83 no sale. En la 81 se duplican las dos sumas: 150 minutos en lugar de 75 y 240 entradas en lugar de 120. En la 82, los minutos dan bien, 105, y las entradas se cuentan tres veces: 180 en lugar de 60. Las ventas y las actuaciones no tienen que ver entre sí, y la unión arma todas las combinaciones. Lo más claro son dos consultas:

  ```sql
  SELECT f.id, SUM(a.minutos) AS minutos
  FROM funciones AS f LEFT JOIN actuaciones AS a ON a.funcion = f.id
  GROUP BY f.id;

  SELECT f.id, SUM(v.entradas) AS entradas
  FROM funciones AS f LEFT JOIN ventas AS v ON v.funcion = f.id
  GROUP BY f.id;
  ```

  Cada una da 3 filas, una por función; la 83, con `NULL`. Los totales se controlan sin unir: 180 minutos en `actuaciones` y 180 entradas en `ventas`. `SUM(DISTINCT …)` no sirve: juntaría dos ventas iguales. La de tres tablas une `actuaciones` con `murgas` y con `funciones` y da 5, una por actuación, porque cada una tiene una sola murga y una sola función. Clases 4 y 5.
- **Poner una regla.** «Una sola vez por función» se puede: `UNIQUE (funcion, murga)`. Acepta (81, 3) y rechaza (81, 1). La de los 90 minutos no: hay que sumar otras filas, y un `CHECK` mira solo la que entra. La cuida el programa, dentro de la transacción, y se revisa con una consulta que agrupe por función y muestre las que suman más de 90. Hoy muestra la 82: 40 + 30 + 35 = 105. Si dos sesiones agregan a la vez, las dos pueden ver que hay lugar: hace falta reservar la fila de la función. También vale cambiar el diseño para que la regla sea de otra clase, si se explica cómo. Clases 3, 8 y 10.
- **Todo o nada.** O están los dos cambios o no está ninguno: es una transacción. A las 10:00 no está ninguno: no hay ninguna venta `V4`, y en la 82 hay 60 vendidas, lo mismo que suman sus ventas. Mirar una sola de las dos cosas no alcanza para saber que está entera. El correo no prueba nada: salió antes del `COMMIT`, y `ROLLBACK` no lo trae de vuelta. Antes de repetir se busca el código `V4`; como no está, se puede vender de nuevo con el mismo código. El correo va después del `COMMIT`. Queda un problema: si se corta entre los dos, hay venta y no hay correo. Es un error más fácil de reparar, porque la base sabe qué ventas hay. Clases 9 y 10.
- **Reconstruir.** El jueves al mediodía, 20: la 305 lo dejó ahí y la 309 lo encontró ahí. Lo de Rita no se sostiene: con `current_user`, la función anota siempre a `duenia`, por cuyos permisos corre. Pudo ser cualquiera que tuviera permiso: `web`, `agente` o la propia `duenia`. Hay que guardar `session_user`. Lo ya anotado no se arregla: ese dato no se guardó, y cambiarlo a mano sería inventar. Los valores de antes y de después siguen sirviendo. Clase 15.
- **Dar y quitar permisos.** No deja de funcionar nada. El permiso está dado sobre la tabla entera, y sacar una columna no lo achica: el agente sigue aprobando. Lo previsto:

  ```sql
  REVOKE INSERT, UPDATE ON actuaciones FROM agente;
  GRANT UPDATE (minutos) ON actuaciones TO agente;
  ```

  Conserva el `SELECT`, que necesita para encontrar la fila. Como `agente`, tienen que dar `42501` cambiar el `estado` de la 4 y agregar una actuación; tiene que dar `00000` cambiar los minutos de la 4. Con `web` andan los tres. Clases 14 y 13.
- **Recuperar.** La copia dice 40 en la 2, porque el cambio a 45 es de las 9:00. El registro dice 45: guardó lo que había justo antes. Conviene el registro: con la copia se pierde el cambio de las 9:00. Los otros cuatro coinciden por dos caminos distintos, y eso da confianza. La reparación toca `minutos` en una transacción, y las dos actuaciones que ya tenían 30 no cambian. Con `DROP TABLE` el trigger no anota nada, porque salta con cambios de filas: haría falta la copia, restaurada en otra base, y después rehacer el cambio de las 9:00 con la anotación 310. **No demuestra** que esos minutos sean los que pidió cada murga. Clases 14, 15 y 16.
- **De otros tramos.** Haría falta que cada persona entre con su propia cuenta y que el registro guarde esa cuenta: acá no pasa ninguna de las dos. Muestra 240, como la suma de Quique.
