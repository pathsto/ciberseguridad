# Seis preguntas y una semana con huecos

La práctica suma 175 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio, la documentación de SQLite y la guía del NCSC. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. En Windows sirve una máquina virtual con Linux o WSL, el Linux que se instala dentro de Windows.
- **Sin eso:** hacés el mismo trabajo en papel y usás las salidas guardadas del final. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Nada usa la red después de bajar el laboratorio.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## El caso

**Caso ficticio.** La Biblioteca Rodante Amancay presta libros en una sede y en un ómnibus. Trabajan Irene Paz, Tomás Luna y Rocío Vera. Hay además una cuenta que comparten, `mostrador`; un servicio que copia archivos todas las horas, `copias`; y un agente de IA que ordena el catálogo, `asistente-catalogo`.

Los registros son de la semana del lunes 9 al domingo 15 de noviembre de 2026. Todas las horas están en UTC, y «el martes» quiere decir el martes en UTC. Esta es la ficha de cada fuente:

| Fuente | Equipos que tendrían que mandar | Desde | Qué anota | Qué no anota |
| --- | --- | --- | --- | --- |
| `ingresos` | `archivos`, `bibliobus`, `catalogo`, `puesto-1`, `puesto-2` | lunes 9 | Cada ingreso, con su cuenta, y cada uso de `sudo`, que ejecuta un comando con permisos de administrador | Qué archivos se abren después de entrar |
| `flujos` | `router` | lunes 9 | Cada conexión que sale a internet: a qué dirección y puerto | Desde qué equipo salió, y lo que pasa dentro de la biblioteca |
| `base` | `catalogo` | miércoles 11 | Cada cambio en las tablas de la base: qué cuenta y qué ficha | Las consultas que solo leen |
| `agente` | `agentes` | lunes 9 | Cada archivo que lee `asistente-catalogo`: cuál y a pedido de quién | Los cambios que hace en la base, ni lo que hacen las personas |

`archivos` guarda los documentos compartidos y `catalogo`, la base de libros. `bibliobus` es la computadora del ómnibus.

Las **seis preguntas**:

1. ¿Quién leyó `archivos:/listas/socios.csv` el martes 10?
2. ¿Qué cuentas entraron a `archivos` el miércoles 11, entre las 02:00 y las 07:00?
3. ¿Qué cuentas entraron a `archivos` el jueves 12, entre las 02:00 y las 07:00?
4. ¿Qué cuentas usaron `sudo` en `puesto-1`, `puesto-2` y `bibliobus` en toda la semana?
5. ¿Qué cuentas cambiaron la ficha `libros/1482` entre el lunes 9 y el jueves 12?
6. ¿Cuántas conexiones salieron hacia `198.51.100.7:443` el viernes 13?

En todos los horarios, la primera hora entra y la última no: de 02:00 a 07:00 son cinco horas.

## 1. Partir de las preguntas (20 min)

1. Leé en inglés los pasos **A** y **D** de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), del NCSC. Se abren con «Show». En las tablas del paso A leé la columna de preguntas y elegí tres filas. Contestá con tus palabras y copiá la frase corta en la que te apoyás:
   - ¿Con qué empieza el paso A: con las preguntas o con las herramientas?
   - ¿Qué fuentes propone para «Who has viewed or downloaded a specific document?»?
   - ¿Qué dos formas da el paso D para enterarse de que un registro dejó de llegar?
2. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/01-que-puede-contestar
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, con dos bases SQLite: `semana.db`, la de este caso, y `otra.db`, para la parte 6.

**Para retomar:** guardá tus tres respuestas.

## 2. Antes de contar (25 min)

Todavía no consultes la base. Con la ficha de las fuentes, armá una tabla con una fila por pregunta:

| | Fuente y campo que la contestan | Equipos de la pregunta | ¿Desde qué día hay registros? | Mi predicción | Qué tendría que comprobar |
| --- | --- | --- | --- | --- | --- |

- En la predicción va «se puede», «en parte» o «no se puede».
- En la última columna, qué cuenta te haría cambiar de idea.
- Hay dos preguntas que ya se pueden decidir en parte solo con la ficha. ¿Cuáles, y qué parte queda afuera?
- Las preguntas 2 y 3 son iguales, salvo el día. ¿Qué tendría que pasar para que sus respuestas fueran distintas?

**Para retomar:** guardá la tabla. No la cambies después: en la parte 5 la comparás.

## 3. Lo que tendría que estar (40 min)

La base tiene tres tablas:

- `eventos`: una fila por línea recibida. En esta parte usás `fuente`, `equipo`, `hora`, `accion` y `repite`. La señal es una fila más, con `accion` «señal». Si una línea es igual a una anterior, sin contar la hora de llegada, `repite` guarda el `id` de la primera; si no, está vacía (`NULL`).
- `esperados`: las ocho parejas de fuente y equipo de la ficha, con `desde`, su primera hora.
- `horas`: las 168 horas de la semana, escritas como `2026-11-09T00`.

`consultar.py` recibe una base y una consulta, o un archivo `.sql`, y muestra el resultado. Abre la base solo para leer, así que no podés romper nada.

1. **Contá lo que llegó.** Una semana tiene 168 horas. **Predecí** cuántas señales tendría que haber de cada pareja y corré la consulta que ya viene hecha:

   ```sh
   cat consultas/cuenta.sql
   python3 consultar.py trabajo/semana.db consultas/cuenta.sql
   ```

   ¿Cuántas filas salen y cuántas esperabas? ¿Qué números no son 168? No los expliques todavía: anotalos.
2. **Buscá quién falta.** `EXCEPT` devuelve las filas de la primera consulta que no están en la segunda:

   ```sh
   python3 consultar.py trabajo/semana.db "SELECT fuente, equipo FROM esperados EXCEPT SELECT fuente, equipo FROM eventos"
   ```

   ¿Por qué el paso 1 no lo mostraba?
3. **Buscá las horas que faltan.** Abrí `trabajo/huecos.sql` con un editor de texto y completá los tres `____`:
   - desde qué hora se le pide datos a cada pareja (acordate de `base`);
   - con qué se compara la hora de cada evento, `substr(v.hora, 1, 13)`, que se queda con los primeros 13 caracteres: `2026-11-09T14`;
   - qué filas querés ver: las que no tienen señal. Sumale `AND e.equipo <> '…'` con el equipo del paso 2, para que sus 168 horas no tapen el resto.

   ```sh
   python3 consultar.py trabajo/semana.db trabajo/huecos.sql
   ```

   Tienen que salir cinco filas, seguidas. Si salen 53, el primer `____` no está mirando desde cuándo se espera cada fuente.
4. **Buscá las horas tranquilas.** En `archivos`, el servicio `copias` entra todas las horas. Copiá el archivo, `cp trabajo/huecos.sql trabajo/tranquilas.sql`, y trabajá en la copia. Cambiá solo el `HAVING` para ver las horas de `archivos` que **tienen señal y no tienen eventos**. ¿Cuántas son?
5. Poné lado a lado las cinco horas del paso 3 y las del paso 4. Si no hubiera señales, ¿qué verías en cada caso?
6. Anotá en `trabajo/respuestas.txt` los renglones `nunca`, `sin-datos` y `tranquilas`. El comienzo del archivo muestra el formato. «Desde» es la primera hora del problema y «hasta», la primera que ya no lo tiene.

Sin Linux ni macOS: **salidas A**.

**Para retomar:** guardá `respuestas.txt`, `huecos.sql` y `tranquilas.sql`. Este es un buen lugar para cortar.

## 4. Lo que llegó tarde y lo que llegó dos veces (25 min)

1. **Medí la demora.** `julianday()` convierte una hora en un número de días: la resta de dos, por 24, da horas.

   ```sh
   cat consultas/demora.sql
   python3 consultar.py trabajo/semana.db consultas/demora.sql
   ```

2. Una de las parejas se destaca. Escribí una consulta que muestre **qué horas del hecho** tienen líneas con más de dos horas de demora, y cuándo llegaron la primera y la última. Podés partir de `demora.sql`: agrupá por `substr(hora, 1, 13)`, dejá afuera las repetidas y agregá en el `WHERE` que la demora sea mayor que 2.
3. **Volvé al viernes.** Imaginá que hacés la búsqueda de huecos el viernes 13 a las 18:30. En `huecos.sql`, agregá al `JOIN` de `horas` la condición `AND h.hora < '2026-11-13T18'`, y al `LEFT JOIN`, `AND v.hora_llegada <= '2026-11-13T18:30:00Z'`. **Predecí** qué filas nuevas aparecen, y correla. ¿Qué habrías contestado ese día sobre `puesto-2`? Al terminar, sacá esas dos condiciones de `huecos.sql`: en la parte 6 lo vas a usar con otra semana.
4. **Buscá lo repetido.** Contá las filas con `repite IS NOT NULL` por fuente, equipo y hora. Después mirá esa hora completa:

   ```sh
   python3 consultar.py trabajo/semana.db "SELECT id, hora, hora_llegada, accion, objeto, repite FROM eventos WHERE fuente = 'flujos' AND hora LIKE '2026-11-13T15%' ORDER BY hora, hora_llegada"
   ```

   ¿Son hechos nuevos o el mismo lote otra vez? Decí qué línea te hace decidir.
5. Completá `tarde` y `repetido` en `respuestas.txt`. Antes de comprobar, anotá en qué renglón confiás menos:

   ```sh
   bash check.sh semana
   ```

   Dice qué dato revisar, no la respuesta.

Sin Linux ni macOS: **salidas B**.

**Para retomar:** guardá lo que corregiste.

## 5. Las seis respuestas (25 min)

Para cada pregunta escribí:

- la **respuesta**: «se puede», «se puede en parte», con la parte, o «no se puede»;
- lo que **contestan** los registros, si contestan algo;
- la **cuenta que la sostiene**: la consulta, y cuántas señales y cuántos eventos dio;
- una cosa que esa cuenta **no** demuestra.

Las consultas las escribís vos. Por ejemplo, para la pregunta 1:

```sh
python3 consultar.py trabajo/semana.db "SELECT hora, actor, en_nombre_de, accion, objeto FROM eventos WHERE objeto LIKE '%socios.csv' AND hora LIKE '2026-11-10%'"
```

`actor` es la cuenta que hizo la acción y `en_nombre_de`, quien se la pidió al agente.

Una consulta que devuelve cero filas es evidencia solo si al lado va la cuenta de señales de esa fuente, ese equipo y esas horas. Al terminar, compará con tu tabla de la parte 2: ¿qué predicción cambió, y qué cuenta la cambió?

Sin Linux ni macOS: **salidas C**.

**Para retomar:** guardá las seis respuestas antes de abrir la solución.

## 6. Otra semana (20 min)

`trabajo/otra.db` es otra semana de la misma biblioteca, con otros problemas. En cada ronda cambian los equipos, los días y cuántas horas duran. **Puede faltar alguno de los cinco.**

1. Usá tus consultas de las partes 3 y 4 con `trabajo/otra.db`. Fijate qué nombres escritos a mano tenés que cambiar. `catalogo` manda en dos fuentes: si la pareja que falta es una de esas, dejala afuera por `fuente` y por `equipo`, para no tapar la otra.
2. Completá `trabajo/otra.txt`. Donde no haya nada, escribí `ninguno`. «Tranquilas» son siempre las de `archivos`, y «tarde» quiere decir más de dos horas.
3. Anotá qué esperás y corré `bash check.sh otra`.

Sin Linux ni macOS: **salidas D**, que traen la ronda 3.

**Para retomar:** guardá `otra.txt` y el número de ronda, que está en `trabajo/numero.txt`.

## 7. La noche del refugio (20 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

Un refugio de aves tiene puertas con lector de tarjeta, dos servidores de fotos y un sensor de movimiento. Cada equipo manda una señal por hora. Miraste los registros el domingo a las 10:00 UTC, y la noche que importa va de las 20:00 del sábado a las 02:00 del domingo: seis horas. La tabla se escribió para la clase; no es la salida de un programa.

| Fuente | Equipo | Qué anota | Señales | Eventos |
| --- | --- | --- | --- | --- |
| puertas | `lector-1` | Cada apertura, con la tarjeta | 6 | 21:10 y 21:25, tarjeta T-07 |
| puertas | `lector-2` | Cada apertura, con la tarjeta | 4: faltan las 23 y las 00 | 22:40, tarjeta T-12 |
| descargas | `fotos` | Cada descarga, con la cuenta | 6 | Ninguno |
| descargas | `fotos-viejo` | Cada descarga, con la cuenta | 0 en toda la semana | Ninguno |
| movimiento | `pasillo` | Cada movimiento, sin decir quién | 7 | 20:14, 22:41 y 22:41 |

Las líneas de `pasillo` de las 22:

```text
hora                  hora_llegada          accion
2026-11-14T22:00:03Z  2026-11-14T22:00:09Z  señal
2026-11-14T22:41:30Z  2026-11-14T22:41:36Z  movimiento
2026-11-14T22:00:03Z  2026-11-14T23:15:02Z  señal
2026-11-14T22:41:30Z  2026-11-14T23:15:02Z  movimiento
```

Alguien escribió este resumen: «Noche tranquila. A las 23:30 nadie abrió la puerta 2, no se descargaron fotos, hubo tres movimientos en el pasillo y Bruno, que tiene la tarjeta T-07, entró dos veces».

Entregá:

- una respuesta para cada una de estas preguntas, con su parte, su motivo y su cuenta: qué tarjetas abrieron la puerta 1; si alguien abrió la puerta 2 a las 23:30; si se descargaron fotos esa noche; cuántos movimientos anotó `pasillo`;
- el resumen, corregido frase por frase;
- el primer arreglo que pedirías en los registros, y a qué pregunta ayuda.

**Para retomar:** guardá tu trabajo antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido con Python 3.14.3 y SQLite 3.53.4 en macOS el 23 de diciembre de 2026. `probar.sh` comprueba en Ubuntu que sigan saliendo iguales.

**Salidas A.** La cuenta por fuente y equipo; quién falta; las horas sin señal, con `bibliobus` afuera, y las horas tranquilas de `archivos`:

```text
fuente    equipo    senales  eventos  repetidas
agente    agentes   168      32       0
base      catalogo  120      25       0
flujos    router    169      222      5
ingresos  archivos  163      159      0
ingresos  catalogo  168      6        0
ingresos  puesto-1  168      29       0
ingresos  puesto-2  168      31       0
(7 filas)
```

```text
fuente    equipo
ingresos  bibliobus
(1 fila)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-12T02  0        0
ingresos  archivos  2026-11-12T03  0        0
ingresos  archivos  2026-11-12T04  0        0
ingresos  archivos  2026-11-12T05  0        0
ingresos  archivos  2026-11-12T06  0        0
(5 filas)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-11T02  1        0
ingresos  archivos  2026-11-11T03  1        0
ingresos  archivos  2026-11-11T04  1        0
ingresos  archivos  2026-11-11T05  1        0
ingresos  archivos  2026-11-11T06  1        0
(5 filas)
```

**Salidas B.** La demora; las horas del hecho de las líneas tardías; los huecos vistos el viernes a las 18:30, y las líneas de `router` de las 15:

```text
fuente    equipo    demora_maxima
ingresos  puesto-2  19.5
agente    agentes   0.0
base      catalogo  0.0
flujos    router    0.0
ingresos  archivos  0.0
ingresos  catalogo  0.0
ingresos  puesto-1  0.0
(7 filas)
```

```text
hora_reloj     lineas  primera               ultima
2026-11-13T14  2       2026-11-14T09:30:12Z  2026-11-14T09:30:19Z
2026-11-13T15  3       2026-11-14T09:30:16Z  2026-11-14T09:30:20Z
2026-11-13T16  1       2026-11-14T09:30:07Z  2026-11-14T09:30:07Z
2026-11-13T17  2       2026-11-14T09:30:11Z  2026-11-14T09:30:13Z
(4 filas)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-12T02  0        0
ingresos  archivos  2026-11-12T03  0        0
ingresos  archivos  2026-11-12T04  0        0
ingresos  archivos  2026-11-12T05  0        0
ingresos  archivos  2026-11-12T06  0        0
ingresos  puesto-2  2026-11-13T14  0        0
ingresos  puesto-2  2026-11-13T15  0        0
ingresos  puesto-2  2026-11-13T16  0        0
ingresos  puesto-2  2026-11-13T17  0        0
(9 filas)
```

```text
id              hora                  hora_llegada          accion    objeto             repite
flujos.log:271  2026-11-13T15:00:07Z  2026-11-13T15:00:39Z  señal     NULL               NULL
flujos.log:281  2026-11-13T15:00:07Z  2026-11-13T16:20:04Z  señal     NULL               flujos.log:271
flujos.log:272  2026-11-13T15:37:04Z  2026-11-13T15:37:20Z  conexión  198.51.100.22:443  NULL
flujos.log:280  2026-11-13T15:37:04Z  2026-11-13T16:20:01Z  conexión  198.51.100.22:443  flujos.log:272
flujos.log:273  2026-11-13T15:40:27Z  2026-11-13T15:40:59Z  conexión  192.0.2.15:123     NULL
flujos.log:282  2026-11-13T15:40:27Z  2026-11-13T16:20:04Z  conexión  192.0.2.15:123     flujos.log:273
flujos.log:274  2026-11-13T15:55:03Z  2026-11-13T15:55:21Z  conexión  198.51.100.7:443   NULL
flujos.log:283  2026-11-13T15:55:03Z  2026-11-13T16:20:04Z  conexión  198.51.100.7:443   flujos.log:274
flujos.log:275  2026-11-13T15:56:28Z  2026-11-13T15:56:32Z  conexión  198.51.100.7:443   NULL
flujos.log:279  2026-11-13T15:56:28Z  2026-11-13T16:20:00Z  conexión  198.51.100.7:443   flujos.log:275
(10 filas)
```

**Salidas C.** Las consultas de las preguntas 1, 4, 5 y 6. Las de la 2 y la 3 están en las salidas A.

Pregunta 1: las lecturas de ese archivo el martes, y todo lo que se anotó ese día, por fuente:

```text
hora                  actor               en_nombre_de  accion  objeto
2026-11-10T13:04:11Z  asistente-catalogo  irene         leer    archivos:/listas/socios.csv
2026-11-10T17:41:50Z  asistente-catalogo  irene         leer    archivos:/listas/socios.csv
(2 filas)
```

```text
fuente    accion    lineas
agente    leer      9
agente    señal     24
flujos    conexión  39
flujos    señal     24
ingresos  ingreso   34
ingresos  señal     96
(6 filas)
```

Pregunta 4:

```text
hora                  hora_llegada          equipo    actor  objeto
2026-11-09T15:22:40Z  2026-11-09T15:22:54Z  puesto-1  tomas  systemctl restart cups
2026-11-12T18:09:27Z  2026-11-12T18:09:39Z  puesto-1  tomas  systemctl restart cups
2026-11-13T15:12:33Z  2026-11-14T09:30:17Z  puesto-2  rocio  apt upgrade
(3 filas)
```

Pregunta 5: los cambios de la ficha, y desde cuándo hay registro de `base`, con sus señales hasta el jueves:

```text
hora                  actor               en_nombre_de  accion
2026-11-11T14:20:16Z  mostrador           NULL          cambiar
2026-11-12T13:05:52Z  asistente-catalogo  tomas         cambiar
(2 filas)
```

```text
primera               senales
2026-11-11T00:00:08Z  48
(1 fila)
```

Pregunta 6:

```text
objeto             lineas  repetidas
NULL               25      1
192.0.2.15:123     5       1
198.51.100.22:443  13      1
198.51.100.7:443   9       2
203.0.113.40:443   4       0
(5 filas)
```

**Salidas D.** La ronda 3 de la otra semana: la cuenta; quién falta; las horas sin señal, con ese equipo afuera; las horas tranquilas de `archivos`; la demora, y las repetidas. En esta base, la única pareja con un `desde` distinto también es `base`:

```text
fuente    equipo     senales  eventos  repetidas
agente    agentes    168      32       0
base      catalogo   120      19       0
flujos    router     169      205      2
ingresos  archivos   162      160      0
ingresos  bibliobus  168      22       0
ingresos  catalogo   168      8        0
ingresos  puesto-2   168      29       0
(7 filas)
```

```text
fuente    equipo
ingresos  puesto-1
(1 fila)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-12T16  0        0
ingresos  archivos  2026-11-12T17  0        0
ingresos  archivos  2026-11-12T18  0        0
ingresos  archivos  2026-11-12T19  0        0
ingresos  archivos  2026-11-12T20  0        0
ingresos  archivos  2026-11-12T21  0        0
(6 filas)
```

```text
fuente    equipo    hora           senales  eventos
ingresos  archivos  2026-11-11T16  1        0
ingresos  archivos  2026-11-11T17  1        0
(2 filas)
```

```text
fuente    equipo     demora_maxima
agente    agentes    0.0
base      catalogo   0.0
flujos    router     0.0
ingresos  archivos   0.0
ingresos  bibliobus  0.0
ingresos  catalogo   0.0
ingresos  puesto-2   0.0
(7 filas)
```

```text
fuente  equipo  hora_reloj     lineas
flujos  router  2026-11-15T14  2
(1 fila)
```
