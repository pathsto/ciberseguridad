# La tabla de identidades de Amancay

La práctica suma 180 minutos en seis partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 3.

**Ayuda permitida: documentación** en las partes 1 a 5: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 6, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. En Windows sirve WSL, el Linux que se instala dentro de Windows, o una máquina virtual con Linux.
- **Sin eso:** hacés el mismo trabajo en papel con las salidas guardadas del final, y te corregís con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos de su carpeta: ninguno usa la red.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. La lectura y los papeles (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/03-identidades
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, con la base ya cargada y los archivos que vas a completar.
2. Leé en inglés el punto «DHCP Servers» del §6.4.2.1 de la guía [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf) del NIST. Está en la página que lleva 6-14 al pie, y son dos o tres oraciones. Contestá con tus palabras:
   - ¿Qué tres datos se pueden anotar de cada préstamo?
   - ¿Hasta dónde permiten llegar: a una persona, a una cuenta o a un equipo?
   - ¿Qué cuidado pide tener la guía?

   Si la página no abre, usá el resumen de la primera lectura y anotalo.
3. **El caso, ficticio.** La Biblioteca Rodante Amancay presta libros desde un ómnibus y tiene una sede. Trabajan Irene Paz, Tomás Luna y Rocío Vera. Hay un servicio que hace copias de seguridad, `copias`, y un agente de IA que ordena el catálogo, `asistente-catalogo`. La computadora de la sede es `puesto-1` y la del ómnibus, `bibliobus`; `archivos`, `catalogo` y `agentes` son servidores. Las cuentas y las direcciones son propias de este laboratorio. Estos son los tres papeles que dicen quién tuvo cada nombre:

   ```sh
   python3 amancay.py mostrar datos/altas.csv
   python3 amancay.py mostrar datos/prestamos.csv
   python3 amancay.py mostrar datos/permisos.csv
   ```

   | Archivo | Qué trae | Hora |
   | --- | --- | --- |
   | `altas.csv` | Cuándo se dio de alta o de baja cada cuenta, y de quién es | Local, `-03:00` |
   | `prestamos.csv` | Qué equipo tuvo cada dirección | UTC |
   | `permisos.csv` | Qué permiso recibió el agente, quién lo pidió y hasta cuándo | UTC |

   En la columna `fuente` están los cuatro registros: `ingresos`, `base` (los cambios en la base del catálogo), `flujos` (las conexiones que salen a internet) y `agente`.
4. Mirá los eventos. La tabla `eventos` ya junta los cuatro registros en las mismas columnas. `consultar` corre una consulta de SQL, y no puede cambiar nada:

   ```sh
   python3 amancay.py consultar "SELECT id, hora, fuente, equipo, actor, en_nombre_de, origen, accion, objeto FROM eventos WHERE accion <> 'señal' ORDER BY hora, id"
   python3 amancay.py consultar "SELECT accion = 'señal' AS es_señal, COUNT(*) AS filas FROM eventos GROUP BY es_señal"
   ```

   `origen` es la dirección desde la que se actuó, si la línea la dice. Los flujos no saben de cuentas: ahí `actor` está vacío y el único nombre es esa dirección. En el registro del agente, `en_nombre_de` trae el número de un permiso; en otros registros puede traer directamente a la persona. En la segunda salida, 1 quiere decir que sí y 0, que no. Las 432 señales son de seis pares de fuente y equipo durante 72 horas: 6 × 72.
5. El `id` es el archivo y la línea de donde salió el evento, y `original` guarda esa línea. Pedí una:

   ```sh
   python3 amancay.py consultar "SELECT original FROM eventos WHERE id = 'agente.jsonl:16'"
   ```

6. **Predecí**, sin completar nada todavía: ¿cuántos nombres distintos llevan a Irene, sumando todas las fuentes? ¿Qué nombre significa cosas distintas en dos fuentes?

**Para retomar:** guardá tus respuestas y tus dos predicciones.

## 2. Completar la tabla a mano (45 min)

1. Abrí `trabajo/identidades.csv` con un editor de texto. Tiene el encabezado y tres filas hechas, una por cada papel. Fijate de dónde sale cada dato:

   ```text
   irene-paz,ingresos,ipaz,2026-03-02T12:00:00Z,
   puesto-1,flujos,10.6.1.20,2026-11-30T11:00:00Z,2026-12-01T21:00:00Z
   irene-paz,agente,P-21,2026-12-01T13:00:00Z,2026-12-01T15:00:00Z
   ```

   La primera viene de `altas.csv`: las 09:00 en hora local son las 12:00 UTC, porque se suman tres horas. No hay baja, así que «hasta» queda vacío, y la fila termina en una coma.
2. Agregá las que faltan, una por línea, para todos los nombres de los tres papeles. Las identidades se escriben como en las dos primeras líneas del archivo. La cuenta que usan varias personas va en una sola fila, con la marca `(compartida)`.
3. **Antes de comprobar**, anotá cuántas filas te quedaron y cuál te da más dudas.

   ```sh
   bash check.sh tabla
   ```

   Dice qué nombre revisar y qué parte, no la respuesta. El orden de las filas no importa. «Coinciden con los papeles» no quiere decir que los papeles digan la verdad.
4. Cuando esté bien, cargala en la base:

   ```sh
   python3 amancay.py cargar trabajo/identidades.csv
   python3 amancay.py consultar "SELECT * FROM identidades ORDER BY identidad, fuente"
   ```

   `cargar` reemplaza lo que había en la tabla `identidades`. Un «hasta» vacío se guarda como `NULL`.
5. Contestá: ¿por qué `fichas` tiene dos filas en los ingresos y no va marcada como compartida, si la usaron dos personas?

Sin Linux ni macOS: escribí la tabla en papel con las **salidas A**. Las identidades son `irene-paz`, `tomas-luna`, `rocio-vera`, `copias`, `asistente-catalogo`, `puesto-1`, `bibliobus` y `mostrador (compartida)`.

**Para retomar:** guardá `identidades.csv`.

## 3. Doce predicciones (20 min)

En `trabajo/prediccion.csv` hay doce eventos. Buscá cada uno en la salida de la parte 1 y completá, **solo con tu tabla de identidades**:

- `quien`: la identidad de quien actuó. El nombre que se busca es `actor` y, si está vacío, `origen`. Si no se puede unir con nadie, `ninguna`. Si es la cuenta compartida, `mostrador (compartida)`.
- `a_pedido_de`: la identidad de quien lo pidió, si `en_nombre_de` trae algo. Si no, dejalo vacío.

Al lado, en papel, anotá la fila de la tabla en la que te apoyaste y el grupo: una identidad, sin identidad o dudoso.

**Todavía no corras `check.sh`.** Escribí primero cuántos de los doce van a cada grupo y en cuáles tuviste que mirar la hora con más cuidado. Después:

```sh
bash check.sh prediccion
```

Si alguno no coincide, no cambies la respuesta enseguida. Buscá qué regla de las lecturas no aplicaste, y anotala.

Sin Linux ni macOS: hacé la misma tabla en papel, con las columnas `id`, `quien` y `a_pedido_de`, para estos doce eventos de las **salidas A**: `ingresos.log:41`, `base.csv:15`, `ingresos.log:48`, `agente.jsonl:16`, `base.csv:17`, `flujos.csv:22`, `flujos.csv:24`, `ingresos.log:115`, `ingresos.log:119`, `flujos.csv:42`, `agente.jsonl:44` y `base.csv:64`. Compará con la parte 3 de la solución recién al terminar los doce.

**Para retomar:** guardá `prediccion.csv` y las reglas que anotaste. Este es un buen lugar para cortar.

## 4. La unión en SQL (40 min)

1. Abrí `trabajo/union.sql`. Trae las columnas del resultado y el `CASE`, que elige un texto según la primera condición que se cumple. `LIKE '%(compartida)'` quiere decir «termina en (compartida)». Faltan las condiciones de las dos uniones.
2. Corrido así, sin completar, une cada evento con todas las identidades de su fuente. ¿Cuántas filas va a dar: más, menos o igual que los 20 eventos? Comprobalo. `unidos` es el nombre con el que podés consultar lo que da tu `union.sql`:

   ```sh
   python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos"
   ```

3. Completá la primera unión, la de quien actuó, con las condiciones que faltan. Mirá el resultado y compará los doce eventos con tu predicción:

   ```sh
   python3 amancay.py consultar trabajo/union.sql
   ```

4. Completá la segunda unión, la de quien lo pidió.
5. **La cuenta de control.** Escribí antes qué tienen que dar estas tres consultas para que la cuenta cierre:

   ```sh
   python3 amancay.py consultar "SELECT COUNT(*) AS eventos FROM eventos WHERE accion <> 'señal'"
   python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos"
   python3 amancay.py consultar "SELECT grupo, COUNT(*) AS eventos FROM unidos GROUP BY grupo"
   ```

6. Comprobá la unión:

   ```sh
   bash check.sh union
   ```

   La prueba con los eventos de Amancay y con otras 40 bases inventadas, que traen casos en los bordes. Si falla una, dice qué caso es.
7. Pedí todo lo que lleva a Irene, sin importar cómo la nombró cada fuente:

   ```sh
   python3 amancay.py consultar "SELECT u.id, e.hora, e.fuente, e.actor, u.a_pedido_de FROM unidos AS u JOIN eventos AS e ON e.id = u.id WHERE u.quien = 'irene-paz' OR u.a_pedido_de = 'irene-paz' ORDER BY e.hora"
   ```

   ¿Cuáles de esas filas podés resumir como «lo hizo la cuenta de Irene» y cuál no?
8. **Rompela a propósito.** Guardá una copia con `cp trabajo/union.sql trabajo/union-buena.sql`. Hacé un cambio por vez en la primera unión de `trabajo/union.sql`, **predecí** qué cambia en la cuenta de control y volvé a correr las consultas del punto 5:
   - `e.hora < a.hasta` pasa a ser `e.hora <= a.hasta`;
   - `(a.hasta IS NULL OR e.hora < a.hasta)` pasa a ser `e.hora < a.hasta`;
   - `a.fuente = e.fuente` pasa a ser `1 = 1`, que siempre se cumple. Mirá también qué sale para `base.csv:17`.

   Antes de cada cambio y al terminar, volvé a la buena con `cp trabajo/union-buena.sql trabajo/union.sql`. ¿Cuál de los tres errores **no** se nota comparando filas con eventos?

Sin Linux ni macOS: escribí las dos uniones en papel, y compará con las salidas de la solución.

**Para retomar:** guardá `union.sql`, la cuenta de control y tus tres predicciones.

## 5. Romper la tabla (20 min)

Ahora la consulta queda bien y el error está en los datos.

1. Hacé una copia: `cp trabajo/identidades.csv trabajo/otra.csv`. En `otra.csv`, en las dos filas de `fichas` de los ingresos, cambiá la hora del cambio de dueño, `2026-12-02T13:00:00Z`, por `2026-12-02T10:00:00Z`. Es lo que queda si alguien copia la hora local sin convertirla.
2. **Predecí** qué va a decir la cuenta de control y quién va a figurar en `ingresos.log:115`. Después:

   ```sh
   python3 amancay.py cargar trabajo/otra.csv
   python3 amancay.py consultar "SELECT COUNT(*) AS filas, COUNT(DISTINCT id) AS eventos FROM unidos"
   python3 amancay.py consultar "SELECT id, quien FROM unidos WHERE id IN ('ingresos.log:115', 'ingresos.log:119') ORDER BY id, quien"
   ```

3. Volvé a copiar la tabla buena en `otra.csv`. Esta vez borrá el «hasta» de Rocío en `fichas` de los ingresos, como si nadie hubiera anotado la baja, y corré las mismas tres órdenes.
4. `pisados.sql` compara la tabla de identidades con ella misma y muestra los pares de períodos que se pisan. Abrilo y buscá las dos condiciones de horas. Corrélo con esta tabla:

   ```sh
   python3 amancay.py consultar pisados.sql
   ```

   ¿Lo habría encontrado la cuenta de control si nadie hubiera usado `fichas` después del cambio?
5. Volvé a cargar la tabla buena y comprobá que todo quedó como antes:

   ```sh
   python3 amancay.py cargar trabajo/identidades.csv
   python3 amancay.py consultar pisados.sql
   bash check.sh
   ```

6. Escribí en dos frases qué encuentra la cuenta de control, qué encuentra `pisados.sql` y qué no encuentra ninguno de los dos.

Sin Linux ni macOS: hacé las predicciones con la tabla en papel, y compará con la solución.

**Para retomar:** guardá tus dos frases.

## 6. El observatorio de aves (30 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

En un observatorio de aves trabajan Ada, Bruno y Delia. Es el 21 de septiembre de 2026, y todas las horas están en UTC. Esto se sabe de los nombres:

| Fuente | Nombre | Qué dicen los papeles |
| --- | --- | --- |
| puerta | tarjeta 14 | La tuvo Bruno desde julio. La devolvió el 21 a las 12:00. Ada la recibió el 21 a las 15:00 |
| puerta | tarjeta 30 | Dice «Visitas». Quien la toma firma el cuaderno, y nadie la usa sin firmar. El 21 firmaron Delia, de 10:00 a 11:00; Ada, de 13:00 a 14:30; y Bruno, de 14:00 a 15:00 |
| estación | `bruno` | Se creó para Bruno en marzo. La contraseña está pegada en el monitor: la usan los tres, sin anotar cuándo |
| estación | `delia` | Se creó para Delia en marzo. Solo ella tiene la contraseña |
| agente | `avisador` | Agente de IA que manda avisos, desde mayo |
| agente | permiso K-3 | Lo pidió Delia. Vale el 21, de 9:00 a 13:00 |

Y estos son los eventos del día:

| | Hora | Fuente | Actor | En nombre de | Qué pasó |
| --- | --- | --- | --- | --- | --- |
| 1 | 10:20 | puerta | tarjeta 30 | | Abrió la sala de anillado |
| 2 | 10:41 | estación | `bruno` | | Cambió el conteo 7 |
| 3 | 12:00 | puerta | tarjeta 14 | | Abrió el depósito |
| 4 | 12:30 | agente | `avisador` | K-3 | Mandó el aviso 12 |
| 5 | 14:10 | puerta | tarjeta 30 | | Abrió el depósito |
| 6 | 14:40 | agente | `avisador` | K-3 | Leyó el conteo 7 |
| 7 | 16:05 | estación | `delia` | | Cambió el conteo 9 |

Entregá:

1. las filas de la tabla de identidades para la tarjeta 30 y para la cuenta `bruno`;
2. para cada evento, quién actuó, a pedido de quién y el grupo, con el dato que lo decide;
3. la cuenta de control;
4. qué daría la unión en SQL con el evento 5, qué averiguarías y dónde lo ponés si no se puede averiguar;
5. una frase que se pueda sostener sobre el evento 7. Ese día Delia estaba de licencia;
6. tu respuesta a este comentario: «La tarjeta 30 es compartida, porque dice Visitas. La cuenta `bruno` es de Bruno, porque se creó para él».

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3 y SQLite 3.53.4. `probar.sh` las compara con lo que sale en Ubuntu cada vez que cambia el laboratorio. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salidas A.** Los papeles y los eventos:

```text
$ python3 amancay.py mostrar datos/altas.csv
id   hora                       movimiento  fuente    cuenta              de_quien                   nota
M1   2026-03-02T09:00:00-03:00  alta        ingresos  ipaz                Irene Paz                  -
M2   2026-03-02T09:00:00-03:00  alta        ingresos  tluna               Tomás Luna                 -
M3   2026-03-02T09:00:00-03:00  alta        ingresos  mostrador           Mostrador                  La usan Irene, Tomás y Rocío, sin anotar cuándo
M4   2026-03-02T09:00:00-03:00  alta        ingresos  copias              Servicio de copias         -
M5   2026-03-02T09:00:00-03:00  alta        base      irene               Irene Paz                  -
M6   2026-03-02T09:00:00-03:00  alta        base      rocio               Rocío Vera                 -
M7   2026-08-03T09:00:00-03:00  alta        ingresos  fichas              Rocío Vera                 La usa una sola persona por vez
M8   2026-10-01T09:00:00-03:00  alta        base      fichas              Agente asistente-catalogo  -
M9   2026-10-01T09:00:00-03:00  alta        agente    asistente-catalogo  Agente asistente-catalogo  -
M10  2026-12-02T10:00:00-03:00  baja        ingresos  fichas              Rocío Vera                 Le pasa las fichas a Tomás
M11  2026-12-02T10:00:00-03:00  alta        ingresos  fichas              Tomás Luna                 Con contraseña nueva
M12  2026-12-02T18:00:00-03:00  baja        base      rocio               Rocío Vera                 -
(12 filas)

$ python3 amancay.py mostrar datos/prestamos.csv
id  direccion  mac                equipo     desde                 hasta
D1  10.6.1.20  00:00:5e:00:53:11  puesto-1   2026-11-30T11:00:00Z  2026-12-01T21:00:00Z
D2  10.6.1.20  00:00:5e:00:53:12  bibliobus  2026-12-01T22:30:00Z  2026-12-03T15:00:00Z
D3  10.6.1.21  00:00:5e:00:53:11  puesto-1   2026-12-01T22:40:00Z  -
D4  10.6.1.22  00:00:5e:00:53:12  bibliobus  2026-12-03T15:05:00Z  -
(4 filas)

$ python3 amancay.py mostrar datos/permisos.csv
permiso  agente              pidio             desde                 hasta
P-21     asistente-catalogo  Irene Paz         2026-12-01T13:00:00Z  2026-12-01T15:00:00Z
P-22     asistente-catalogo  Tomás Luna        2026-12-03T13:00:00Z  2026-12-03T14:00:00Z
P-23     asistente-catalogo  Cuenta mostrador  2026-12-02T17:00:00Z  2026-12-02T18:00:00Z
(3 filas)

Los eventos, sin las señales:
id                hora                  fuente    equipo     actor               en_nombre_de  origen     accion    objeto
ingresos.log:19   2026-12-01T05:00:00Z  ingresos  archivos   copias              NULL          NULL       ingreso   NULL
ingresos.log:41   2026-12-01T12:05:10Z  ingresos  puesto-1   ipaz                NULL          NULL       ingreso   NULL
base.csv:15       2026-12-01T13:40:00Z  base      catalogo   irene               NULL          NULL       cambiar   socio 118
ingresos.log:48   2026-12-01T14:20:00Z  ingresos  puesto-1   mostrador           NULL          NULL       ingreso   NULL
agente.jsonl:16   2026-12-01T14:30:00Z  agente    agentes    asistente-catalogo  P-21          NULL       cambiar   ficha 0417
base.csv:17       2026-12-01T14:30:05Z  base      catalogo   fichas              NULL          NULL       cambiar   ficha 0417
flujos.csv:22     2026-12-01T20:50:00Z  flujos    router     NULL                NULL          10.6.1.20  conexión  198.51.100.7:443
flujos.csv:24     2026-12-01T21:40:00Z  flujos    router     NULL                NULL          10.6.1.20  conexión  198.51.100.7:443
ingresos.log:115  2026-12-02T12:41:07Z  ingresos  archivos   fichas              NULL          10.6.1.20  ingreso   NULL
ingresos.log:119  2026-12-02T13:00:00Z  ingresos  bibliobus  fichas              NULL          NULL       ingreso   NULL
flujos.csv:42     2026-12-02T14:10:00Z  flujos    router     NULL                NULL          10.6.1.20  conexión  198.51.100.7:443
agente.jsonl:44   2026-12-02T17:30:00Z  agente    agentes    asistente-catalogo  P-23          NULL       leer      ficha 0555
ingresos.log:168  2026-12-03T05:00:00Z  ingresos  archivos   copias              NULL          NULL       ingreso   NULL
ingresos.log:169  2026-12-03T05:00:00Z  ingresos  archivos   copias              NULL          NULL       ingreso   NULL
base.csv:61       2026-12-03T09:00:00Z  base      catalogo   NULL                NULL          NULL       borrar    temporales
base.csv:64       2026-12-03T11:15:00Z  base      catalogo   rocio               NULL          NULL       borrar    reserva 52
agente.jsonl:65   2026-12-03T13:30:00Z  agente    agentes    asistente-catalogo  P-22          NULL       leer      ficha 0932
agente.jsonl:66   2026-12-03T14:00:00Z  agente    agentes    asistente-catalogo  P-22          NULL       cambiar   ficha 0932
flujos.csv:68     2026-12-03T15:30:00Z  flujos    router     NULL                NULL          10.6.1.21  conexión  198.51.100.7:443
ingresos.log:209  2026-12-03T18:10:30Z  ingresos  bibliobus  mostrador           NULL          NULL       ingreso   NULL
(20 filas)

Las señales y los eventos:
es_señal  filas
0         20
1         432
(2 filas)

La línea original de agente.jsonl:16:
original
{"hora": "2026-12-01T14:30:00Z", "agente": "asistente-catalogo", "permiso": "P-21", "accion": "cambiar", "objeto": "ficha 0417", "resultado": "éxito"}
(1 fila)
```
