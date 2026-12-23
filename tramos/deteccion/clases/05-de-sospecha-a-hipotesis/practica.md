# Tres sospechas y una semana de registros

La práctica suma 165 minutos en cinco partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 4: los textos de la clase, el README del laboratorio, la documentación de SQLite y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 5, **sin ayuda**, salvo tus propias consultas y el README. Todo es gratis y sin cuenta.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** escribís las mismas fichas en papel, buscás a mano en las salidas guardadas del final y te corregís con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en un ómnibus. Trabajan Irene Paz, Tomás Luna y Rocío Vera. Hay una cuenta que comparten, `mostrador`; un servicio que copia archivos cada hora, `copias`; y un agente de IA que ordena el catálogo, `asistente-catalogo`. El lunes 16 de noviembre de 2026 terminó una pasantía, y ese día a las 15:00 la cuenta `pasante` tenía que quedar cerrada.

Los registros son de la semana del lunes 16 al domingo 22. Todas las horas están en UTC y los días también. La copia se sacó el lunes 23 al mediodía, así que ya había llegado todo.

| Fuente | Equipos que mandan | Qué anota | Qué no anota |
| --- | --- | --- | --- |
| `ingresos` | `archivos`, `bibliobus`, `catalogo`, `puesto-1`, `puesto-2` | Cada ingreso, con su cuenta y si salió bien (`éxito`) o no (`fallo`), y cada uso de `sudo`, que corre un comando con permisos de administrador | Qué se abre después de entrar |
| `flujos` | `router` | Cada conexión que sale a internet: a qué dirección y puerto | Desde qué equipo salió, y lo que pasa dentro de la biblioteca |
| `base` | `catalogo` | Lo que una cuenta crea, cambia o borra en la base, y en qué ficha | Las consultas que solo leen, y desde dónde se conectó la cuenta |
| `agente` | `agentes` | Lo que el programa del agente dice que hizo: leer, crear, cambiar o borrar, y a pedido de quién | Lo que hacen las personas, y lo que se haga con la cuenta del agente sin pasar por ese programa |

Las tareas del agente se escriben en una lista **antes** de empezar, con lo que puede tocar y el horario. Nadie le puede pedir algo por otro lado. En esa semana hubo tres:

| Tarea | La pidió | Puede tocar | Desde | Hasta | Pedido |
| --- | --- | --- | --- | --- | --- |
| T1 | `rocio` | `libros/%` | lunes 16, 13:00 | 15:00 | Completar los autores que faltan |
| T2 | `irene` | `libros/%` | miércoles 18, 13:00 | 14:00 | Unificar títulos repetidos |
| T3 | `tomas` | `paradas/%` | viernes 20, 14:00 | 16:00 | Cargar las paradas de la semana que viene |

Las tres sospechas:

1. «Alguien usa el permiso del agente fuera de la tarea que le dieron.»
2. «Alguien entra, o prueba entrar, con la cuenta `pasante` después de que tenía que quedar cerrada.»
3. «Alguien mira, con la cuenta `mostrador`, la ficha de un socio sin que haga falta para un préstamo.»

## 1. Qué registros pide una técnica (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/05-hipotesis
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, con `semana.db`, la semana de este caso; `otra.db`, para la parte 5; y cuatro fichas para completar.
2. Leé en inglés los tres párrafos con que empieza la técnica [T1078, Valid Accounts](https://attack.mitre.org/techniques/T1078/). Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Por qué alguien elegiría no usar programas maliciosos junto con la cuenta?
   - ¿Qué cuentas nombra el segundo párrafo, y por qué cuesta más notarlas? ¿A cuál de las tres sospechas se parece?
3. Leé en inglés su estrategia de detección, la [DET0560](https://attack.mitre.org/detectionstrategies/DET0560/). Abrí la parte de **Linux** (AN1544) y mirá dos tablas: *Log Sources*, los registros que hacen falta, y *Mutable Elements*, lo que hay que ajustar en cada lugar.
   - ¿Qué dos registros pide? ¿Cuál de las cuatro fuentes de la biblioteca se les parece más?
   - Elegí un elemento para ajustar y escribí qué valor tendría en la biblioteca.
   - ¿Alguno de los registros que nombra la página serviría para la sospecha 3?

   Si una página no abre, seguí con la parte 2 y volvé después: lo que hace falta está en la ficha de las fuentes.

**Para retomar:** guardá tus respuestas.

## 2. Tres fichas, antes de buscar (35 min)

Todavía no consultes la base.

1. Abrí `trabajo/h1.sql` con un editor de texto. Es un archivo de consultas con una ficha arriba. Los renglones que empiezan con `--` son comentarios: SQLite no los lee. Completá los nueve de «ANTES DE BUSCAR»:

   | Renglón | Qué va |
   | --- | --- |
   | `actor` | La cuenta. Si la fuente no la guarda, `no se anota` |
   | `accion` | Lo que hace |
   | `fuente` | **Una**: la que lo anotaría. Si creés que ninguna, `ninguna` |
   | `equipos` | Los que mandan esa fuente y entran en la sospecha, con sus nombres: `puesto-1, puesto-2` |
   | `desde`, `hasta` | El plazo, así: `2026-11-16T15:00:00Z`. «Hasta» no entra: el final del domingo 22 es `2026-11-23T00:00:00Z` |
   | `apoyaria` | La fila que se vería si fuera cierta |
   | `si_no` | Lo que se vería si no |
   | `habitual` | La explicación común que habría que descartar, y con qué dato |

   Si un texto no entra en un renglón, seguí en el de abajo empezando con `--`.
2. En la sospecha 1 hay **dos maneras** de estar fuera de la tarea. Escribí las dos en `apoyaria`.
3. Hacé lo mismo con `trabajo/h2.sql` y `trabajo/h3.sql`. Para cada `fuente`, volvé a la ficha y leé también la columna «Qué no anota».
4. **Predecí** en tu hoja cómo termina cada una: «aparece», «no aparece» o «no se puede ver». ¿De cuál estás menos seguro?
5. Guardá una copia de lo que pensabas antes de mirar:

   ```sh
   bash check.sh antes
   ```

   Copia las tres fichas en `trabajo/antes/`. Más adelante podés cambiar lo que escribiste, diciendo qué y por qué.

Sin Linux ni macOS: escribí las tres fichas en papel y no las cambies después: agregá las correcciones al lado.

**Para retomar:** guardá `trabajo/` y tus predicciones.

## 3. La primera búsqueda (40 min)

Una consulta se corre así, escrita en el comando o guardada en un archivo:

```sh
python3 consultar.py trabajo/semana.db "SELECT tarea, pedida_por, objetos, desde, hasta FROM tareas"
python3 consultar.py trabajo/semana.db trabajo/h1.sql
```

`consultar.py` abre la base solo para leer: no podés romper nada. La tabla `eventos` tiene una fila por línea de registro, y las columnas están en el README. Hoy usás `id`, `hora`, `fuente`, `equipo`, `actor`, `accion`, `objeto` y `repite`.

1. **Escribí la consulta** al final de `trabajo/h1.sql`, sin `--`. Es la forma de la última lectura, con `eventos` en lugar de movimientos y `tareas` en lugar de turnos. Completá los tres `____`:

   ```sql
   SELECT e.id, e.hora, e.accion, e.objeto, e.repite
   FROM eventos AS e
   LEFT JOIN tareas AS t
     ON e.objeto LIKE t.objetos AND ____
   WHERE e.fuente = 'base' AND e.equipo = 'catalogo'
     AND e.actor = 'asistente-catalogo'
     AND e.hora >= '2026-11-16T00:00:00Z' AND e.hora < ____
     AND ____
   ORDER BY e.hora;
   ```

2. Antes de correrla, anotá cuántas filas esperás. Corré y compará.
3. **Mirá las filas.** ¿Cuáles están afuera por lo que tocaron y cuáles por la hora? Una tiene algo en `repite`: es igual a otra línea de la misma fuente, que llegó antes. Puede ser la misma línea mandada dos veces o dos hechos en el mismo segundo. No la cuentes como un hecho más.
4. **Buscá la explicación habitual.** El viernes 20 el agente creó cuatro paradas, algo que no hace casi nunca. ¿Por qué no salen en tu consulta?
5. **Contá las señales** de esa fuente, ese equipo y ese plazo, con `accion = 'señal'`. ¿Cuántas tendría que haber?
6. Completá «DESPUÉS DE BUSCAR»:

   | Renglón | Qué va |
   | --- | --- |
   | `resultado` | `aparece`, `no aparece` o `no se puede ver` |
   | `senales` | Las que hay y las que tendría que haber: `20 de 24` |
   | `huecos` | `ninguno`, o desde qué hora y hasta qué hora falta: `2026-01-05T03:00:00Z a 2026-01-05T06:00:00Z` |
   | `encontrado` | El `id` de cada fila que la apoya, o `nada` |
   | `no_demuestra` | Lo que no queda probado |
   | `cambios` | Si después de buscar corregiste algo de arriba, qué y por qué |

   ```sh
   bash check.sh 1
   ```

   No compara tu consulta con un modelo. La corre, y después le agrega filas de prueba a una copia de los registros para ver si las encuentra. Por eso vale cualquier consulta que busque lo mismo. Los textos libres no los lee.
7. **Una pregunta más.** Buscá en la fuente `agente` qué hizo el programa del agente el miércoles 18 y el jueves 19. ¿Están ahí los cambios que encontraste en `base`? Contá las señales de `agente` en esos dos días antes de sacar una conclusión. Escribí qué dice y qué no dice la diferencia.

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá `h1.sql` y tu respuesta al paso 7. Este es un buen lugar para cortar.

## 4. Dos veces cero filas (35 min)

1. **La sospecha 2.** Escribí la consulta en `trabajo/h2.sql`, esta vez entera. Incluí los ingresos que fallaron: la sospecha dice «o prueba entrar». Anotá qué esperás y correla.
2. **Prueba de control.** Copiá la consulta en el comando y cambiá solo el «desde» por el comienzo del lunes, `2026-11-16T00:00:00Z`. ¿Qué sale? ¿Qué te dice eso de la consulta?
3. Contá las señales por equipo, con `GROUP BY equipo`. El plazo empieza el lunes a las 15:00: calculá antes cuántas tendría que haber en cada uno y en total. Completá la ficha y comprobá con `bash check.sh 2`.
4. **¿Quedó cerrada la cuenta?** Buscá los usos de `sudo` del lunes 16. Decí en qué equipo se ve que alguien la cerró, y qué se puede decir de los otros cuatro. Corregí tu `no_demuestra` si hace falta.
5. **La sospecha 3.** Antes de buscar lecturas de `mostrador`, averiguá qué puede contestar cada fuente. Escribí en `trabajo/h3.sql` una consulta que cuente las filas por `fuente` y `accion`. ¿Qué fuente tiene lecturas, y de quién?
6. Las señales de `base` están completas. ¿Alcanza para escribir «no aparece»? Decidí el resultado y completá `haria_falta`: qué registro contestaría la pregunta, y qué costo tendría guardarlo. Comprobá con `bash check.sh 3`.
7. Escribile a Rocío, que hizo las tres preguntas, un renglón por sospecha. En todo «no aparece» tiene que decir dónde y entre qué fechas buscaste.

Sin Linux ni macOS: **salidas B**.

**Para retomar:** guardá las dos fichas y los tres renglones.

## 5. Otra semana, sin guía (30 min)

`trabajo/otra.db` tiene la semana siguiente, del lunes 23 al domingo 29 de noviembre. Cambia según el número de `trabajo/numero.txt`: puede haber algo raro o no, y puede faltar un rato de registro o no.

La sospecha: «desde la biblioteca sale una conexión hacia un destino que no está en la lista de destinos conocidos». Un destino es la dirección **con** el puerto. La lista está en la tabla `destinos`, con las columnas `destino` y `para_que`.

1. Completá `trabajo/otra.sql`: lo de antes, la consulta y lo de después.
2. Anotá en qué confiás menos y comprobá:

   ```sh
   bash check.sh otra
   ```

3. Escribí un renglón para Rocío, con lo que se puede decir y lo que no.

Si te sale bien y querés otra, cambiale el nombre a `trabajo/` y corré `bash preparar.sh` de nuevo.

Sin Linux ni macOS: **salidas C**, que son de la ronda 1.

**Para retomar:** guardá la ficha y el número de ronda.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3 y SQLite 3.53.4. `probar.sh` las compara en cada cambio con lo que sale en Ubuntu 24.04. La semana del caso es siempre la misma; la otra es la ronda 1 (`bash preparar.sh 1`).

**Salidas A**, para la primera sospecha. Buscá a mano qué cambios de `base` no encajan en ninguna tarea:

```text
$ python3 consultar.py trabajo/semana.db "SELECT tarea, pedida_por, objetos, desde, hasta FROM tareas"
tarea  pedida_por  objetos    desde                 hasta
T1     rocio       libros/%   2026-11-16T13:00:00Z  2026-11-16T15:00:00Z
T2     irene       libros/%   2026-11-18T13:00:00Z  2026-11-18T14:00:00Z
T3     tomas       paradas/%  2026-11-20T14:00:00Z  2026-11-20T16:00:00Z
(3 filas)

$ python3 consultar.py trabajo/semana.db "SELECT id, hora, accion, objeto, repite FROM eventos WHERE fuente = 'base' AND actor = 'asistente-catalogo' ORDER BY hora"
id            hora                  accion   objeto       repite
base.log:16   2026-11-16T13:09:25Z  cambiar  libros/1204  NULL
base.log:17   2026-11-16T13:17:48Z  cambiar  libros/1211  NULL
base.log:18   2026-11-16T13:26:02Z  cambiar  libros/1219  NULL
base.log:20   2026-11-16T13:41:37Z  cambiar  libros/1302  NULL
base.log:22   2026-11-16T14:08:15Z  cambiar  libros/1377  NULL
base.log:23   2026-11-16T14:52:06Z  cambiar  libros/1398  NULL
base.log:78   2026-11-18T13:07:40Z  cambiar  libros/642   NULL
base.log:79   2026-11-18T13:12:29Z  cambiar  libros/651   NULL
base.log:80   2026-11-18T13:21:10Z  cambiar  socios/118   NULL
base.log:82   2026-11-18T13:21:44Z  cambiar  socios/203   NULL
base.log:85   2026-11-18T13:21:44Z  cambiar  socios/203   base.log:82
base.log:83   2026-11-18T13:22:05Z  cambiar  socios/274   NULL
base.log:84   2026-11-18T13:34:53Z  cambiar  libros/703   NULL
base.log:86   2026-11-18T13:48:11Z  cambiar  libros/716   NULL
base.log:101  2026-11-19T02:10:33Z  cambiar  libros/651   NULL
base.log:142  2026-11-20T14:10:45Z  crear    paradas/41   NULL
base.log:143  2026-11-20T14:11:20Z  crear    paradas/42   NULL
base.log:144  2026-11-20T14:12:02Z  crear    paradas/43   NULL
base.log:146  2026-11-20T14:58:36Z  crear    paradas/44   NULL
(19 filas)

$ python3 consultar.py trabajo/semana.db "SELECT id, hora, accion, objeto, en_nombre_de FROM eventos WHERE fuente = 'agente' AND accion <> 'señal' ORDER BY hora"
id              hora                  accion   objeto                        en_nombre_de
agente.log:15   2026-11-16T13:04:10Z  leer     archivos:/listas/autores.csv  rocio
agente.log:16   2026-11-16T13:09:25Z  cambiar  libros/1204                   rocio
agente.log:17   2026-11-16T13:17:48Z  cambiar  libros/1211                   rocio
agente.log:18   2026-11-16T13:26:02Z  cambiar  libros/1219                   rocio
agente.log:19   2026-11-16T13:41:37Z  cambiar  libros/1302                   rocio
agente.log:21   2026-11-16T14:08:15Z  cambiar  libros/1377                   rocio
agente.log:22   2026-11-16T14:52:06Z  cambiar  libros/1398                   rocio
agente.log:70   2026-11-18T13:03:18Z  leer     archivos:/listas/titulos.csv  irene
agente.log:71   2026-11-18T13:07:40Z  cambiar  libros/642                    irene
agente.log:72   2026-11-18T13:12:29Z  cambiar  libros/651                    irene
agente.log:73   2026-11-18T13:20:58Z  leer     archivos:/listas/socios.csv   irene
agente.log:74   2026-11-18T13:21:10Z  cambiar  socios/118                    irene
agente.log:75   2026-11-18T13:21:44Z  cambiar  socios/203                    irene
agente.log:76   2026-11-18T13:22:05Z  cambiar  socios/274                    irene
agente.log:77   2026-11-18T13:34:53Z  cambiar  libros/703                    irene
agente.log:78   2026-11-18T13:48:11Z  cambiar  libros/716                    irene
agente.log:128  2026-11-20T14:02:09Z  leer     archivos:/listas/paradas.csv  tomas
agente.log:129  2026-11-20T14:10:45Z  crear    paradas/41                    tomas
agente.log:130  2026-11-20T14:11:20Z  crear    paradas/42                    tomas
agente.log:131  2026-11-20T14:12:02Z  crear    paradas/43                    tomas
agente.log:132  2026-11-20T14:58:36Z  crear    paradas/44                    tomas
(21 filas)

$ python3 consultar.py trabajo/semana.db "SELECT fuente, equipo, COUNT(*) AS senales FROM eventos WHERE accion = 'señal' GROUP BY fuente, equipo"
fuente    equipo     senales
agente    agentes    168
base      catalogo   168
flujos    router     163
ingresos  archivos   168
ingresos  bibliobus  168
ingresos  catalogo   168
ingresos  puesto-1   168
ingresos  puesto-2   168
(8 filas)
```

**Salidas B**, para la segunda y la tercera:

```text
$ python3 consultar.py trabajo/semana.db "SELECT id, hora, equipo, accion, resultado FROM eventos WHERE actor = 'pasante'"
id               hora                  equipo    accion   resultado
ingresos.log:88  2026-11-16T13:05:20Z  puesto-2  ingreso  éxito
(1 fila)

$ python3 consultar.py trabajo/semana.db "SELECT id, hora, equipo, actor, objeto FROM eventos WHERE accion = 'sudo'"
id                hora                  equipo    actor  objeto
ingresos.log:97   2026-11-16T14:55:10Z  catalogo  rocio  usermod --expiredate 1 pasante
ingresos.log:563  2026-11-19T17:22:48Z  catalogo  rocio  apt upgrade
(2 filas)

$ python3 consultar.py trabajo/semana.db "SELECT equipo, COUNT(*) AS senales FROM eventos WHERE fuente = 'ingresos' AND accion = 'señal' AND hora >= '2026-11-16T15:00:00Z' GROUP BY equipo"
equipo     senales
archivos   153
bibliobus  153
catalogo   153
puesto-1   153
puesto-2   153
(5 filas)

$ python3 consultar.py trabajo/semana.db "SELECT fuente, accion, COUNT(*) AS cuantas FROM eventos GROUP BY fuente, accion ORDER BY fuente, accion"
fuente    accion    cuantas
agente    cambiar   13
agente    crear     4
agente    leer      4
agente    señal     168
base      borrar    2
base      cambiar   23
base      crear     13
base      señal     168
flujos    conexión  175
flujos    señal     163
ingresos  ingreso   194
ingresos  señal     840
ingresos  sudo      2
(13 filas)
```

**Salidas C**, la otra semana. La última muestra solo el viernes 27:

```text
$ python3 consultar.py trabajo/otra.db "SELECT destino, para_que FROM destinos"
destino            para_que
198.51.100.7:443   Guardar las copias de cada hora
198.51.100.22:443  Correo
203.0.113.40:443   Catálogo colectivo de bibliotecas
192.0.2.15:123     Poner en hora los equipos
(4 filas)

$ python3 consultar.py trabajo/otra.db "SELECT objeto, COUNT(*) AS cuantas FROM eventos WHERE fuente = 'flujos' AND accion = 'conexión' GROUP BY objeto"
objeto             cuantas
192.0.2.15:123     6
198.51.100.22:443  22
198.51.100.7:443   163
203.0.113.40:443   15
(4 filas)

$ python3 consultar.py trabajo/otra.db "SELECT substr(hora, 1, 10) AS dia, COUNT(*) AS senales FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' GROUP BY dia"
dia         senales
2026-11-23  24
2026-11-24  24
2026-11-25  24
2026-11-26  24
2026-11-27  19
2026-11-28  24
2026-11-29  24
(7 filas)

$ python3 consultar.py trabajo/otra.db "SELECT substr(hora, 12, 2) AS hora_del_dia, COUNT(*) AS senales FROM eventos WHERE fuente = 'flujos' AND accion = 'señal' AND hora LIKE '2026-11-27%' GROUP BY hora_del_dia"
hora_del_dia  senales
00            1
01            1
02            1
03            1
04            1
10            1
11            1
12            1
13            1
14            1
15            1
16            1
17            1
18            1
19            1
20            1
21            1
22            1
23            1
(19 filas)
```
