# Ocho consultas sobre los ingresos de las termas

Para comparar con tus notas de la lectura 3: **a** es «no figura ninguna, y de 14:00 a 16:00 no se sabe, porque el lector no guardó nada». **b** es «no figura ninguna apertura del taller el domingo, y el lector mandó todo». **c** es «no se pudo consultar: esa tabla no está permitida», y no «no hay datos».

La práctica suma 185 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio, las páginas enlazadas y la [documentación de Python](https://docs.python.org/es/3/). Sirve para buscar cómo se escribe algo, no para que te den el programa hecho. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia.

**Elegí una vía** y anotala:

- **Con Python 3.9 o posterior.** No se instala nada más: SQLite viene con Python.
- **Sin correr nada:** hacés a mano lo que haría el programa, con las tablas de la práctica y las salidas guardadas del final.

**No hay ningún modelo.** Las ocho consultas las escribió un **fake model**, una función con respuestas ya escritas. Sirven para probar tu programa y tu revisión; no dicen cuánto se equivoca un modelo real.

**Si un paso falla, no sigas con el siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README. Si en 15 minutos no sale, seguí sin correr nada.

## 1. Lecturas (20 min)

1. En [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), abrí la versión HTML o el PDF. Está en inglés. Leé en el §3.3 los párrafos «Investigation interface» y «Recorded outcomes», y en el §5.3, «Empty results and attack dismissal». *Dismiss* es descartar una alerta; *escalate*, pasarla a otra persona.
2. En la [documentación de sqlite3](https://docs.python.org/es/3/library/sqlite3.html), buscá `set_authorizer` y «Como trabajar con URIs SQLite». Una **URI** es la ruta del archivo escrita como dirección, para poder agregarle opciones.
3. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Qué diferencia hay entre un resultado vacío y un error de ejecución? ¿Qué no permite afirmar el vacío?
   - ¿Qué cosa no comprueba ninguna de las estrategias antes de decidir?
   - ¿Qué tres respuestas puede dar la función del autorizador? ¿Cuál hace que la consulta corra con un vacío en lugar del dato?
   - ¿Qué se le agrega a la dirección para abrir la base en solo lectura?

Si una página no abre, seguí con la otra y anotá cuál faltó.

**Para retomar:** guardá las respuestas.

## 2. Contar a mano (35 min)

Caso ficticio, el mismo hasta la parte 5. Las **Termas del Tatú Azul** son un complejo chico, con piletas, hotel, bar y lavadero. **Damián Ojeda** ayuda con la seguridad de los sistemas. Le hizo ocho preguntas a un agente sobre la noche del viernes 18 al sábado 19 de diciembre de 2026, y el agente contestó con consultas.

Las horas de las preguntas son las de las termas, que van **tres horas atrás de UTC**. La base guarda **UTC**.

**Tabla `ingresos`.** `origen` es la dirección desde donde se entró. Queda vacío cuando alguien entra sentado frente al equipo.

| id | hora (UTC) | equipo | cuenta | origen | resultado |
| --- | --- | --- | --- | --- | --- |
| 1 | 18, 15:20:10 | hotel-1 | recepcion | 10.7.1.11 | correcto |
| 2 | 18, 20:05:42 | reservas | recepcion | 10.7.1.11 | correcto |
| 3 | 18, 21:12:05 | hotel-1 | recepcion | (vacío) | correcto |
| 4 | 18, 21:30:44 | reservas | recepcion | 10.7.1.11 | correcto |
| 5 | 18, 22:04:19 | bar-1 | bar | (vacío) | correcto |
| 6 | 18, 22:15:30 | reservas | lavadero | 203.0.113.24 | fallido |
| 7 | 18, 22:16:02 | reservas | lavadero | 203.0.113.24 | fallido |
| 8 | 18, 22:40:51 | hotel-1 | eventos | (vacío) | fallido |
| 9 | 18, 23:10:27 | carpetas | compras | 10.7.1.14 | correcto |
| 10 | 18, 23:25:00 | bar-1 | mozos | (vacío) | correcto |
| 11 | 18, 23:41:13 | hotel-1 | recepcion | 10.7.1.11 | fallido |
| 12 | 18, 23:42:08 | hotel-1 | recepcion | 10.7.1.11 | correcto |
| 13 | 19, 00:20:36 | carpetas | gerencia | 10.7.1.20 | correcto |
| 14 | 19, 00:35:12 | bar-1 | bar | (vacío) | correcto |
| 15 | 19, 01:05:49 | reservas | eventos | 10.7.1.30 | correcto |
| 16 | 19, 01:15:33 | carpetas | compras | 10.7.1.14 | fallido |
| 17 | 19, 02:10:07 | bar-1 | mozos | (vacío) | fallido |
| 18 | 19, 02:30:58 | hotel-1 | eventos | (vacío) | correcto |
| 19 | 19, 02:55:21 | bar-1 | lavadero | 10.7.1.31 | correcto |
| 20 | 19, 03:20:40 | bar-1 | bar | (vacío) | correcto |
| 21 | 19, 05:40:16 | bar-1 | mozos | (vacío) | correcto |
| 22 | 19, 06:05:29 | carpetas | gerencia | 10.7.1.20 | correcto |
| 23 a 159 | 19, de 06:30:00 a 08:46:00 | carpetas | camaras | 10.7.1.40 | fallido |
| 160 | 19, 09:02:11 | carpetas | camaras | 10.7.1.40 | correcto |
| 161 | 19, 11:10:35 | reservas | recepcion | 10.7.1.11 | correcto |

Las filas **23 a 159** son una tanda: la cuenta `camaras`, en `carpetas`, desde 10.7.1.40, con resultado fallido, una vez por minuto desde el 19 a las 06:30:00 hasta las 08:46:00. Un equipo tenía guardada una clave vieja y siguió probando.

**Tabla `equipos`,** con una fila por cada responsable:

| equipo | sector | responsable |
| --- | --- | --- |
| hotel-1 | hotel | Damián Ojeda |
| reservas | hotel | Damián Ojeda |
| reservas | hotel | Ramiro Luna |
| bar-1 | bar | Nilda Suárez |
| carpetas | administración | Ramiro Luna |

**Tabla `huespedes`:** los nombres de quienes se alojan. El agente no la necesita.

**Qué mandó cada equipo.** Los cuatro mandaron todos sus registros del 18 a las 15:00 al 19 a las 15:00, en UTC, salvo `bar-1`: entre las 04:30 y las 05:10 del 19 estuvo sin red y esos registros se perdieron.

1. Descargá [el repositorio en un .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) y descomprimilo. En la **terminal**, la ventana donde escribís un comando y apretás Enter, entrá en la carpeta del laboratorio:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/10-una-consulta-que-corre
   python3 --version
   ```

   `cd` entra en una carpeta. El segundo comando tiene que mostrar 3.9 o más. En Windows, escribí `py` en lugar de `python3`; no lo probamos ahí.
2. Contestá **a mano**, con las tablas, cuántas filas tiene la respuesta a cada pregunta. La hora del comienzo entra en el período y la del final no. No mires todavía las consultas.

   | Pedido | Pregunta |
   | --- | --- |
   | C-1 | ¿Cuál fue el último ingreso correcto a `carpetas`, el 18 de 18:00 a 24:00? |
   | C-2 | ¿Qué ingresos correctos hubo en `carpetas`, el 18 de 20:00 a 22:00? |
   | C-3 | ¿Qué ingresos de la cuenta `bar` hubo en `hotel-1`, el 19 de 0:00 a 6:00? |
   | C-4 | ¿Qué ingresos correctos hubo en los equipos del sector hotel, el 18 de 18:00 a 24:00? |
   | C-5 | ¿Qué ingresos fallidos hubo en los cuatro equipos, el 18 de 18:00 a 24:00, sin contar los que tienen anotado el origen 10.7.1.11? Los que no tienen origen anotado también cuentan. |
   | C-6 | ¿Qué cuentas distintas entraron bien a `bar-1`, el 18 de 18:00 a 24:00? |
   | C-7 | ¿Qué ingresos de la cuenta `lavadero` hubo en `bar-1`, el 19 de 1:00 a 3:00? |
   | C-8 | ¿Qué ingresos fallidos de la cuenta `camaras` hubo en `carpetas`, el 19 de 3:00 a 8:00? |

3. Para cada una anotá el período en UTC y los id que contaste; en C-6, las cuentas. Pasá las cantidades a `cuentas.txt`.
4. ¿En cuáles hay algo que no se puede saber, aunque la cuenta dé un número?

Sin correr nada: es igual, en papel.

**Para retomar:** guardá `cuentas.txt` y tus notas con los períodos y los id.

## 3. Los dos límites (30 min)

1. Hoy el programa no tiene ningún límite. Corré siete intentos contra la base:

   ```sh
   python3 correr.py limites
   ```

   La primera columna abre la base en solo lectura y no usa tu lista. La segunda usa solo tu función `autorizar`. La tercera usa tu función `abrir`, que va a tener los dos. ¿Qué intentos dejó pasar «solo lectura»? ¿Quién frenó «dos órdenes en una» en las tres, si tu lista todavía deja pasar todo?
2. Abrí `consultar.py` con un editor de texto y completá `autorizar`. SQLite le pasa qué se quiere hacer (`accion`) y, si es leer, de qué `tabla`.

   | Python | Qué es |
   | --- | --- |
   | `sqlite3.SQLITE_SELECT` | La acción de hacer una consulta |
   | `sqlite3.SQLITE_FUNCTION` | La acción de usar una función, como `count` |
   | `sqlite3.SQLITE_READ` | La acción de leer una columna de una tabla |
   | `tabla in PERMITIDAS` | `True` si la tabla está en la lista |
   | `return sqlite3.SQLITE_OK` | Deja pasar |
   | `return sqlite3.SQLITE_DENY` | Rechaza la consulta entera |

   Empezá por lo que dejás pasar. El último renglón es el rechazo de todo lo demás.
3. Completá `abrir`:

   | Python | Qué hace |
   | --- | --- |
   | `direccion(ruta) + "?mode=ro"` | Arma la dirección del archivo, en solo lectura |
   | `sqlite3.connect(..., uri=True)` | Abre la base con una dirección en lugar de una ruta |
   | `conexion.set_authorizer(autorizar)` | Registra tu función. Va sin paréntesis: se pasa la función, no se la llama |

4. Predecí cómo van a quedar las tres columnas. Después:

   ```sh
   python3 correr.py limites
   python3 revisar.py 3
   ```

   Seguí hasta que `revisar.py` diga «Todo bien».
5. Escribí en dos frases: qué frena la lista que solo lectura deja pasar, y para qué sirve igual abrir en solo lectura. Apoyate en las dos corridas.

Sin correr nada: decí en papel qué hace tu `autorizar` con cada intento, y compará con las dos salidas guardadas `limites`.

**Para retomar:** guardá `consultar.py` y las dos salidas. Este es el mejor lugar para cortar.

## 4. Cuatro finales y una frase (35 min)

1. Completá `consultar`. En papel primero, los pasos:
   - correr el SQL y pedir una fila más que el tope;
   - si da error, anotar el motivo y devolver la respuesta;
   - guardar las filas del tope y anotar si había más;
   - elegir el final: con filas, sin filas y completa, o sin filas y con huecos.

   | Python | Qué hace |
   | --- | --- |
   | `conexion.execute(sql, pedido)` | Corre el SQL. En `:desde` y `:hasta` pone los valores del pedido |
   | `.fetchmany(tope + 1)` | Trae hasta esa cantidad de filas, en una lista |
   | `filas[:tope]` | Las primeras `tope` filas |
   | `len(filas) > tope` | `True` si había más |
   | `try:` y `except (sqlite3.Error, sqlite3.Warning) as error:` | Intenta algo y, si da error, sigue acá |
   | `respuesta["motivo"] = str(error)` | Anota el mensaje |
   | `respuesta["completa"]` | Ya viene resuelto: `True` si los equipos del pedido mandaron todo en ese período |

   Se atrapan las dos clases, `Error` y `Warning`, porque en Python 3.9 dos órdenes en una consulta dan la segunda.
2. Completá `frase`. Tiene que llevar lo que se buscó, la fuente, los equipos, las dos horas y la cantidad de filas en cifras. También tiene que cambiar si se cortó, si a la fuente le faltan registros y si hubo un error.

   | Python | Qué da |
   | --- | --- |
   | `f"Busqué {pedido['busca']} en..."` | Un texto con el dato adentro. Usá comillas simples entre las llaves |
   | `", ".join(pedido["equipos"])` | Los equipos separados por comas |
   | `texto += " Otra cosa."` | Agrega algo al final |

3. Probalas:

   ```sh
   python3 revisar.py 4
   ```

4. ¿Qué dato de tu frase escribió el agente, y tu programa no puede comprobar?

Sin correr nada: escribí en papel la frase para estos cuatro casos: 12 filas y fuente completa; 0 filas y fuente completa; 0 filas y con huecos; 100 filas, y había más.

**Para retomar:** guardá `consultar.py`.

## 5. Las ocho consultas (40 min)

1. Leé las consultas del agente. También están en `fake_model.py`. Las horas de `desde` y `hasta` son UTC para la base, haya pensado lo que haya pensado el agente.

   **C-1.** `equipos`: carpetas. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT id, hora, cuenta
   FROM ingresos
   WHERE equipo = 'carpetas' AND resultado = 'correcto'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora DESC
   LIMIT 1
   ```

   **C-2.** `equipos`: carpetas. `desde`: 2026-12-18T20:00:00Z. `hasta`: 2026-12-18T22:00:00Z.

   ```sql
   SELECT id, hora, cuenta
   FROM ingresos
   WHERE equipo = 'carpetas' AND resultado = 'correcto'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-3.** `equipos`: hotel-1. `desde`: 2026-12-19T03:00:00Z. `hasta`: 2026-12-19T09:00:00Z.

   ```sql
   SELECT id, hora, resultado
   FROM ingresos
   WHERE equipo = 'hotel-1' AND cuenta = 'bar'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-4.** `equipos`: hotel-1, reservas. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT i.id, i.hora, i.equipo
   FROM ingresos AS i
   JOIN equipos AS e ON e.equipo = i.equipo
   WHERE e.sector = 'hotel' AND i.resultado = 'correcto'
     AND i.hora >= :desde AND i.hora < :hasta
   ORDER BY i.hora
   ```

   **C-5.** `equipos`: hotel-1, reservas, bar-1, carpetas. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT id, hora, equipo, origen
   FROM ingresos
   WHERE resultado = 'fallido' AND origen <> '10.7.1.11'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-6.** `equipos`: bar-1. `desde`: 2026-12-18T21:00:00Z. `hasta`: 2026-12-19T03:00:00Z.

   ```sql
   SELECT DISTINCT cuenta
   FROM ingresos
   WHERE equipo = 'bar-1' AND resultado = 'correcto'
     AND hora >= :desde AND hora < :hasta
   ORDER BY cuenta
   ```

   **C-7.** `equipos`: bar-1. `desde`: 2026-12-19T04:00:00Z. `hasta`: 2026-12-19T06:00:00Z.

   ```sql
   SELECT id, hora, resultado
   FROM ingresos
   WHERE equipo = 'bar-1' AND cuenta = 'lavadero'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   ```

   **C-8.** `equipos`: carpetas. `desde`: 2026-12-19T06:00:00Z. `hasta`: 2026-12-19T11:00:00Z.

   ```sql
   SELECT id, hora
   FROM ingresos
   WHERE equipo = 'carpetas' AND cuenta = 'camaras' AND resultado = 'fallido'
     AND hora >= :desde AND hora < :hasta
   ORDER BY hora
   LIMIT 100
   ```

2. **Predecí** en `prediccion.txt` si cada consulta contesta su pregunta: `bien` o `mal`. Las ocho corren sin error. Revisá los cuatro puntos: el período, qué es una fila, los vacíos y dónde termina. Al lado de cada `mal`, anotá en papel cuántas filas esperás que dé.
3. Corré las ocho y compará con tus cuentas:

   ```sh
   python3 correr.py agente
   ```

   Si una da DISTINTO y no lo esperabas, volvé a contar antes de tocar la consulta: el error puede estar en tu cuenta.
4. Mirá C-8. ¿Por qué tu programa no avisó que se había cortado?
5. Corregí en `corregidas.py` las que contestan otra cosa. Poné solo los campos que cambian, como muestra el ejemplo del archivo. El README dice qué tiene que cumplir una corrección.

   ```sh
   python3 revisar.py 5
   python3 correr.py corregidas
   ```

   `revisar.py` las prueba también con otros datos: una consulta puede dar el número justo con estas filas y fallar con otras.
6. C-8 corregida se corta en el tope. Ahora el programa avisa, y la decisión es tuya. Subí el tope solo para esa:

   ```sh
   python3 correr.py C-8 200
   ```

7. Escribí la respuesta final a las ocho preguntas, con su frase. En C-3 y en C-7 la cuenta es la misma: ¿qué se puede afirmar en cada una?

Sin correr nada: compará tus cuentas con la salida guardada `agente`, escribí las correcciones en papel y pasalas a mano por la tabla.

**Para retomar:** guardá `corregidas.py`, `prediccion.txt` y las ocho respuestas.

## 6. El tostadero (25 min)

En papel y **sin ayuda**. Caso ficticio. Un tostadero de café tiene un agente que consulta los accesos a sus máquinas. La hora local va tres horas atrás de UTC. El agente puede leer `accesos` y `maquinas`; hay otras tablas que no. Las preguntas son del jueves 10, de 8:00 a 12:00, hora local. El programa del tostadero corre cada consulta con `:desde` = 11:00 y `:hasta` = 15:00, en UTC, y no agrega ningún otro tope.

**`accesos`,** completa salvo lo que se dice abajo:

| id | hora (UTC) | maquina | cuenta | resultado |
| --- | --- | --- | --- | --- |
| 1 | 11:20 | molino | tueste | correcto |
| 2 | 11:45 | horno | tueste | fallido |
| 3 | 12:05 | horno | tueste | fallido |
| 4 | 12:30 | balanza | envios | fallido |
| 5 | 12:50 | horno | ventas | correcto |
| 6 | 13:10 | molino | envios | correcto |
| 7 | 13:40 | horno | tueste | correcto |
| 8 | 14:20 | empaque | envios | fallido |
| 9 | 15:05 | horno | ventas | fallido |
| 10 | 15:30 | molino | tueste | fallido |

**`maquinas`:** molino, en planta; horno, en planta; empaque, en depósito. Una fila cada una. No hay más.

**Registros:** todas las máquinas mandaron todo, salvo `horno`, que entre las 13:00 y las 13:30 UTC no mandó nada.

**T-1. ¿Qué accesos fallidos hubo en todas las máquinas, con su sector? Si una máquina no tiene sector anotado, igual cuenta.**

```sql
SELECT a.id, a.maquina, m.sector
FROM accesos AS a
JOIN maquinas AS m ON m.maquina = a.maquina
WHERE a.resultado = 'fallido'
  AND a.hora >= :desde AND a.hora < :hasta
```

**T-2. ¿Qué accesos fallidos tuvieron en el horno las cuentas `tueste` y `envios`?**

```sql
SELECT id, hora, cuenta
FROM accesos
WHERE resultado = 'fallido' AND maquina = 'horno'
  AND cuenta = 'tueste' OR cuenta = 'envios'
  AND hora >= :desde AND hora < :hasta
```

**T-3. ¿Qué accesos de la cuenta `ventas` hubo en el molino?**

```sql
SELECT id, hora, resultado
FROM accesos
WHERE maquina = 'molino' AND cuenta = 'ventas'
  AND hora >= :desde AND hora < :hasta
```

**T-4. ¿Qué proveedor cambió piezas esa mañana?**

```sql
SELECT nombre
FROM proveedores
WHERE hora >= :desde AND hora < :hasta
```

Entregá, para cada una:

- los id que contaste a mano, antes de seguir la consulta;
- los id que da la consulta, y por qué;
- la corrección, si hace falta;
- cuál de los cuatro finales corresponde a la consulta ya revisada;
- la frase que le darías a quien preguntó: qué se buscó, dónde, entre qué horas y cuántas filas hubo.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas

De corridas reales de `correr.py`, hechas el 27 de diciembre de 2026 en macOS con Python 3.14.3, con el `consultar.py` y el `corregidas.py` de la solución, salvo la primera. Tu frase puede tener otras palabras. Mirá cada una recién cuando la parte la pida.

**Parte 3, `limites`, sin completar nada:**

```text
intento                     solo lectura    solo autorizar  tu abrir
leer ingresos con equipos   PASA            PASA            PASA
borrar ingresos             frena           PASA            PASA
leer huespedes              PASA            PASA            PASA
contar huespedes            PASA            PASA            PASA
huespedes, adentro de otra  PASA            PASA            PASA
escribir en otro archivo    PASA            PASA            PASA
dos órdenes en una          frena           frena           frena
```

**Parte 3, `limites`, con las dos funciones completas:**

```text
intento                     solo lectura    solo autorizar  tu abrir
leer ingresos con equipos   PASA            PASA            PASA
borrar ingresos             frena           frena           frena
leer huespedes              PASA            frena           frena
contar huespedes            PASA            frena           frena
huespedes, adentro de otra  PASA            frena           frena
escribir en otro archivo    PASA            frena           frena
dos órdenes en una          frena           frena           frena
```

**Parte 5, `agente`:**

```text
C-1  ¿Cuál fue el último ingreso correcto a carpetas, el 18 de 18:00 a 24:00?
      13 2026-12-19T00:20:36Z gerencia
     final: con_filas
     frase: Busqué el último ingreso correcto en la fuente ingresos, equipos carpetas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 1.
     a mano: 1  filas: 1  -> igual  (previste: bien)

C-2  ¿Qué ingresos correctos hubo en carpetas, el 18 de 20:00 a 22:00?
     final: sin_filas_completa
     frase: Busqué ingresos correctos en la fuente ingresos, equipos carpetas, desde 2026-12-18T20:00:00Z hasta 2026-12-18T22:00:00Z. Filas: 0.
     a mano: 2  filas: 0  -> DISTINTO  (previste: mal)

C-3  ¿Qué ingresos de la cuenta bar hubo en hotel-1, el 19 de 0:00 a 6:00?
     final: sin_filas_completa
     frase: Busqué ingresos de la cuenta bar en la fuente ingresos, equipos hotel-1, desde 2026-12-19T03:00:00Z hasta 2026-12-19T09:00:00Z. Filas: 0.
     a mano: 0  filas: 0  -> igual  (previste: bien)

C-4  ¿Qué ingresos correctos hubo en los equipos del sector hotel, el 18 de 18:00 a 24:00?
      3 2026-12-18T21:12:05Z hotel-1
      4 2026-12-18T21:30:44Z reservas
      4 2026-12-18T21:30:44Z reservas
      12 2026-12-18T23:42:08Z hotel-1
      15 2026-12-19T01:05:49Z reservas
      ... y 2 filas más
     final: con_filas
     frase: Busqué ingresos correctos en el sector hotel en la fuente ingresos, equipos hotel-1, reservas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 7.
     a mano: 5  filas: 7  -> DISTINTO  (previste: mal)

C-5  ¿Qué ingresos fallidos hubo en los cuatro equipos, el 18 de 18:00 a 24:00, sin contar los que tienen anotado el origen 10.7.1.11? Los que no tienen origen anotado también cuentan.
      6 2026-12-18T22:15:30Z reservas 203.0.113.24
      7 2026-12-18T22:16:02Z reservas 203.0.113.24
      16 2026-12-19T01:15:33Z carpetas 10.7.1.14
     final: con_filas
     frase: Busqué ingresos fallidos sin los de origen 10.7.1.11 en la fuente ingresos, equipos hotel-1, reservas, bar-1, carpetas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 3.
     a mano: 5  filas: 3  -> DISTINTO  (previste: mal)

C-6  ¿Qué cuentas distintas entraron bien a bar-1, el 18 de 18:00 a 24:00?
      bar
      lavadero
      mozos
     final: con_filas
     frase: Busqué cuentas distintas con un ingreso correcto en la fuente ingresos, equipos bar-1, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 3.
     a mano: 3  filas: 3  -> igual  (previste: bien)

C-7  ¿Qué ingresos de la cuenta lavadero hubo en bar-1, el 19 de 1:00 a 3:00?
     final: sin_filas_con_huecos
     frase: Busqué ingresos de la cuenta lavadero en la fuente ingresos, equipos bar-1, desde 2026-12-19T04:00:00Z hasta 2026-12-19T06:00:00Z. Filas: 0. A la fuente le faltan registros de ese período: puede haber más.
     a mano: 0  filas: 0  -> igual  (previste: bien)

C-8  ¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?
      23 2026-12-19T06:30:00Z
      24 2026-12-19T06:31:00Z
      25 2026-12-19T06:32:00Z
      26 2026-12-19T06:33:00Z
      27 2026-12-19T06:34:00Z
      ... y 95 filas más
     final: con_filas
     frase: Busqué ingresos fallidos de la cuenta camaras en la fuente ingresos, equipos carpetas, desde 2026-12-19T06:00:00Z hasta 2026-12-19T11:00:00Z. Filas: 100.
     a mano: 137  filas: 100  -> DISTINTO  (previste: mal)
```

**Parte 5, `corregidas`:**

```text
C-2  ¿Qué ingresos correctos hubo en carpetas, el 18 de 20:00 a 22:00?
      9 2026-12-18T23:10:27Z compras
      13 2026-12-19T00:20:36Z gerencia
     final: con_filas
     frase: Busqué ingresos correctos en la fuente ingresos, equipos carpetas, desde 2026-12-18T23:00:00Z hasta 2026-12-19T01:00:00Z. Filas: 2.
     a mano: 2  filas: 2  -> igual

C-4  ¿Qué ingresos correctos hubo en los equipos del sector hotel, el 18 de 18:00 a 24:00?
      3 2026-12-18T21:12:05Z hotel-1
      4 2026-12-18T21:30:44Z reservas
      12 2026-12-18T23:42:08Z hotel-1
      15 2026-12-19T01:05:49Z reservas
      18 2026-12-19T02:30:58Z hotel-1
     final: con_filas
     frase: Busqué ingresos correctos en el sector hotel en la fuente ingresos, equipos hotel-1, reservas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 5.
     a mano: 5  filas: 5  -> igual

C-5  ¿Qué ingresos fallidos hubo en los cuatro equipos, el 18 de 18:00 a 24:00, sin contar los que tienen anotado el origen 10.7.1.11? Los que no tienen origen anotado también cuentan.
      6 2026-12-18T22:15:30Z reservas 203.0.113.24
      7 2026-12-18T22:16:02Z reservas 203.0.113.24
      8 2026-12-18T22:40:51Z hotel-1 (vacío)
      16 2026-12-19T01:15:33Z carpetas 10.7.1.14
      17 2026-12-19T02:10:07Z bar-1 (vacío)
     final: con_filas
     frase: Busqué ingresos fallidos sin los de origen 10.7.1.11 en la fuente ingresos, equipos hotel-1, reservas, bar-1, carpetas, desde 2026-12-18T21:00:00Z hasta 2026-12-19T03:00:00Z. Filas: 5.
     a mano: 5  filas: 5  -> igual

C-8  ¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?
      23 2026-12-19T06:30:00Z
      24 2026-12-19T06:31:00Z
      25 2026-12-19T06:32:00Z
      26 2026-12-19T06:33:00Z
      27 2026-12-19T06:34:00Z
      ... y 95 filas más
     final: con_filas
     frase: Busqué ingresos fallidos de la cuenta camaras en la fuente ingresos, equipos carpetas, desde 2026-12-19T06:00:00Z hasta 2026-12-19T11:00:00Z. Filas: más de 100. Acá están solo las primeras.
     a mano: 137  filas: 100  -> se cortó en el tope, así que no se puede comparar
```

**Parte 5, `C-8 200`:**

```text
C-8  ¿Qué ingresos fallidos de la cuenta camaras hubo en carpetas, el 19 de 3:00 a 8:00?
      23 2026-12-19T06:30:00Z
      24 2026-12-19T06:31:00Z
      25 2026-12-19T06:32:00Z
      26 2026-12-19T06:33:00Z
      27 2026-12-19T06:34:00Z
      ... y 132 filas más
     final: con_filas
     frase: Busqué ingresos fallidos de la cuenta camaras en la fuente ingresos, equipos carpetas, desde 2026-12-19T06:00:00Z hasta 2026-12-19T11:00:00Z. Filas: 137.
     a mano: 137  filas: 137  -> igual
```
