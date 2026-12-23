# Cinco fallos y un ingreso, en diez minutos

La práctica suma 205 minutos en siete partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 y 3 a 6: los textos de la clase, el README del laboratorio y las páginas de SQLite. Sirve para buscar cómo se escribe algo, no para que te den el resultado. En las partes 2 y 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Necesitás** Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. Los comandos `bash check.sh …` son un atajo para Linux, macOS y WSL. En Windows sin Bash, escribí `py taller.py comprobar …` en su lugar, y `py` donde diga `python3`.

Todos los datos son inventados. El programa lee archivos de tu computadora y no usa la red.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README del laboratorio.

## El caso y la regla

**Caso ficticio.** La Biblioteca Rodante Amancay lleva libros en un ómnibus. Trabajan Irene Paz, Tomás Luna y Rocío Vera. Un servicio, `copias`, guarda cada noche una copia del catálogo, y un agente de IA, `asistente-catalogo`, corrige fichas. Los registros vienen de dos fuentes: `ingresos`, con los de cinco equipos, y `base`, con los del catálogo. Todos los relojes coinciden al segundo.

La pregunta es: **¿hubo cinco ingresos fallidos y después uno correcto, de la misma identidad, en diez minutos?** Escrita para que no queden dudas:

- Se mira cada **ingreso correcto** con `repite` vacío, y los 600 segundos anteriores de esa identidad. Un fallo de exactamente 600 segundos antes entra.
- **Fallo seguro:** tiene `repite` vacío y pasó al menos un segundo antes del ingreso.
- **Fallo posible:** cualquier fallo de la ventana, también con `repite` o con la misma hora que el ingreso.
- **avisa:** cinco fallos seguros o más. **dudoso:** no llega con los seguros, y sí con los posibles. **no:** ni así.
- Un ingreso correcto en el medio no vuelve la cuenta a cero.

## 1. Preparar y leer (25 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**; la carpeta se llama entonces `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/04-unir-por-tiempo
   python3 --version
   python3 taller.py preparar
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar` crea `trabajo/`, con dos bases y cuatro archivos para completar.
2. Leé en inglés los §§2.2.1 («Frame Type») y 2.2.2 («Frame Boundaries») de [Window Functions](https://www.sqlite.org/windowfunctions.html), en la documentación de SQLite. Podés saltear lo que dice de `GROUPS`. Contestá con tus palabras y copiá la frase o la condición en la que te apoyás:
   - ¿Qué cuenta `ROWS` y qué compara `RANGE`?
   - ¿Cuántos datos puede tener el `ORDER BY` de una ventana `RANGE` con un número adelante de `PRECEDING`?
   - La fila actual vale 1000 y la ventana empieza en `600 PRECEDING`. ¿Entra una fila que vale 400? Hacé la cuenta con la condición de la tabla, la de `ASC start`.
   - Con `RANGE`, ¿qué pasa con las filas que valen lo mismo que la actual?

   Si la página no abre, seguí con lo que dice la segunda lectura y anotá que este punto quedó sin hacer.

**Para retomar:** guardá las cuatro respuestas.

## 2. A mano, sobre una línea (30 min)

Estos son los veinte ingresos de una mañana, el 17 de noviembre de 2026, en UTC. Están también en la primera base, que se ve con `python3 taller.py mostrar`.

```text
id               hora                  equipo     actor       identidad   resultado  repite
ingresos.log:1   2026-11-17T13:56:10Z  puesto-1   rocio       Rocío Vera  fallo      NULL
ingresos.log:2   2026-11-17T13:57:02Z  puesto-1   rocio       Rocío Vera  fallo      NULL
base.log:1       2026-11-17T13:58:20Z  catalogo   rocio.vera  Rocío Vera  fallo      NULL
base.log:2       2026-11-17T13:59:41Z  catalogo   rocio.vera  Rocío Vera  fallo      NULL
ingresos.log:3   2026-11-17T14:00:05Z  archivos   copias      copias      fallo      NULL
ingresos.log:4   2026-11-17T14:00:30Z  puesto-1   rocio       Rocío Vera  fallo      NULL
ingresos.log:5   2026-11-17T14:00:40Z  archivos   copias      copias      éxito      NULL
ingresos.log:6   2026-11-17T14:01:15Z  puesto-1   rocio       Rocío Vera  éxito      NULL
ingresos.log:7   2026-11-17T14:10:00Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:8   2026-11-17T14:12:05Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:9   2026-11-17T14:14:30Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:10  2026-11-17T14:17:10Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:11  2026-11-17T14:19:05Z  puesto-2   tomas       Tomás Luna  fallo      NULL
ingresos.log:12  2026-11-17T14:20:01Z  puesto-2   tomas       Tomás Luna  éxito      NULL
ingresos.log:13  2026-11-17T14:31:00Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:14  2026-11-17T14:32:15Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:15  2026-11-17T14:33:40Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:17  2026-11-17T14:33:40Z  bibliobus  irene       Irene Paz   fallo      ingresos.log:15
ingresos.log:16  2026-11-17T14:35:05Z  bibliobus  irene       Irene Paz   fallo      NULL
ingresos.log:18  2026-11-17T14:36:20Z  bibliobus  irene       Irene Paz   éxito      NULL
(20 filas)
```

`actor` es el nombre que guardó cada sistema; `identidad`, de quién era ese nombre. El programa ya hizo esa unión con la tabla `identidades`.

`id` es el archivo y el número de línea. Las líneas se numeran a medida que llegan, no por la hora del hecho: `ingresos.log:17` es de las 14:33:40 y `ingresos.log:16`, de las 14:35:05. Por eso el número tampoco sirve para desempatar. En la tabla completa, `eventos`, está también `origen`: la dirección desde la que se actuó, o `NULL` si la línea no la dice.

1. En papel, dibujá una línea de tiempo por identidad, de las 13:55 a las 14:40, y poné los veinte eventos. Marcá distinto los fallidos, los correctos y el que tiene `repite`.
2. Rodeá cada ingreso correcto. Desde ahí, medí diez minutos hacia atrás y contá los fallos seguros y los posibles.
3. Abrí `trabajo/a-mano.txt` con un editor de texto y escribí un renglón por cada ingreso correcto: su `id` y `avisa`, `dudoso` o `no`.
4. Antes de comprobar, anotá cuál te da más dudas. Después:

   ```sh
   bash check.sh a-mano
   ```

   Dice qué renglón revisar, no la respuesta.
5. ¿Qué habrías contestado sobre Rocío Vera si mirabas la columna `actor` en lugar de `identidad`?

**Para retomar:** guardá el dibujo. Es la referencia para las partes 3 y 4.

## 3. Primera forma: por hora de reloj (25 min)

1. Con tu dibujo, predecí qué filas da esta pregunta: ¿qué identidades tienen, en una misma hora de reloj, cinco fallidos o más sin `repite`, y al menos uno correcto?
2. Escribila en `trabajo/por-hora.sql`. Tiene que devolver las columnas `identidad` y `hora_de_reloj` (por ejemplo `2026-11-17 14`); podés sumar otras. La vista `ingresos` tiene las columnas que viste con `mostrar`, y además `fuente` y `hora_llegada`. En SQLite, `SUM(resultado = 'fallo')` suma 1 por cada fila que cumple.

   ```sh
   python3 taller.py correr trabajo/por-hora.sql
   bash check.sh por-hora
   ```

   La comprobación usa estos registros, los de la segunda base y otros hechos al azar. Mira el resultado, no cómo está escrita la consulta.
3. Compará con tu lista a mano. Hay dos diferencias que importan: un caso que se perdió y uno que sobra. Para cada una, escribí las horas que lo explican.
4. ¿Qué le pasaría al caso perdido si toda la secuencia hubiera ocurrido diez minutos más tarde? ¿Qué te dice eso de esta forma de contar?

**Para retomar:** guardá la consulta y las dos explicaciones.

## 4. Segunda forma: una ventana que se mueve (50 min)

1. Escribí la regla en `trabajo/regla.sql`. Tiene que devolver `id`, el del ingreso correcto, y `veredicto`, que dice `avisa` o `dudoso`. Partí del ejemplo del vivero, en la segunda lectura, y cambiá lo que haga falta. Conviene ir por pasos, y correr cada uno:
   - las filas de `ingresos` con la hora en segundos;
   - al lado de cada fila, los fallos **posibles**;
   - al lado, los fallos **seguros**, con otra ventana;
   - solo los ingresos correctos sin `repite`, con su veredicto. `CASE WHEN … THEN 'avisa' ELSE 'dudoso' END` elige entre dos textos.

   ```sh
   python3 taller.py correr trabajo/regla.sql
   ```

2. Compará fila por fila con tu lista a mano. Si no coinciden, no cambies ninguna de las dos todavía: buscá un evento que una cuente y la otra no.
3. En una copia, cambiá `RANGE` por `ROWS` en las dos ventanas y corré de nuevo. ¿Qué caso aparece? ¿Qué quiere decir ahora el 600? Predecilo antes de correrla.
4. Volvé a tu dibujo. ¿Cuántos segundos le sobraron a Tomás Luna para que avisara? ¿Qué escribirías si alguien dice «es un segundo, da igual»?

**Para retomar:** guardá `regla.sql`. Este es un buen lugar para cortar.

## 5. En el borde, empatados y atrasados (30 min)

La segunda base, `bordes`, trae el 18 de noviembre entero. Mirá los ingresos:

```sh
python3 taller.py mostrar --base bordes
```

1. **Sin correr la regla**, completá la tabla para estos ingresos correctos. En la última columna va lo que decide el caso.

   | Ingreso | Seguros | Posibles | Veredicto | Qué lo decide |
   | --- | --- | --- | --- | --- |
   | Irene Paz, 12:00:00 | | | | |
   | Tomás Luna, 12:24:10 | | | | |
   | `copias`, 13:02:00 | | | | |
   | Rocío Vera, 14:37:30 | | | | |
   | `asistente-catalogo`, 16:05:00 | | | | |
   | Tomás Luna, 17:14:00 | | | | |

2. Corré las dos formas y compará. ¿Qué filas de `por-hora` no son un aviso de la regla, y por qué? ¿Qué aviso de la regla no está en `por-hora`?

   ```sh
   python3 taller.py correr trabajo/regla.sql --base bordes
   python3 taller.py correr trabajo/por-hora.sql --base bordes
   bash check.sh regla
   ```

3. **Qué se sabía.** El ómnibus estuvo sin conexión un rato, y uno de los fallos de Rocío Vera llegó tarde. Copiá tu regla en `trabajo/a-tal-hora.sql` y agregale la condición `hora_llegada <= :corte`. `:corte` es un lugar vacío: el programa pone ahí la hora que le des. Predecí qué sale a cada hora y comprobá:

   ```sh
   python3 taller.py correr trabajo/a-tal-hora.sql --base bordes --corte 2026-11-18T14:40:00Z
   python3 taller.py correr trabajo/a-tal-hora.sql --base bordes --corte 2026-11-18T15:40:05Z
   bash check.sh a-tal-hora
   ```

   Lo que llegó justo a la hora del corte se cuenta como llegado.
4. A las 15:10, ¿había manera de darse cuenta de que faltaba algo? Cada fuente de cada equipo manda una **señal** por hora, aunque no pase nada. Guardá esto en `trabajo/senales.sql` y correlo con `--base bordes --corte 2026-11-18T15:10:00Z`:

   ```sql
   SELECT fuente, equipo, MAX(hora) AS ultima_senal
   FROM eventos
   WHERE accion = 'señal' AND hora_llegada <= :corte
   GROUP BY fuente, equipo;
   ```

5. Escribí el mensaje que habrías mandado a las 15:10: qué dio la regla y qué no se podía saber todavía.

**Para retomar:** guardá la tabla y el mensaje.

## 6. Elegir el plazo, y dos cosas que solo están cerca (25 min)

1. Copiá `regla.sql` en `trabajo/plazo.sql`. Correlo sobre `bordes` con 300, 1800 y 3600 en lugar de 600, y anotá qué casos entran y cuáles salen. Cambiá el número en las dos ventanas.
2. Mirá los eventos del caso que aparece recién con 3600. ¿En qué se distinguen de los que aparecen con 1800? ¿Eso prueba que es alguien que se equivoca? ¿Por qué?
3. Elegí un plazo para la biblioteca y escribí tres renglones: cuál, qué deja afuera y qué costo tendría alargarlo.
4. **Un par cercano.** A las 22:00:04 falló un ingreso de Irene Paz, cuatro segundos después de que arrancó la copia. Alguien concluye: «la copia bloquea los ingresos». Guardá esto en `trabajo/cerca.sql` y correlo sobre `bordes`:

   ```sql
   SELECT id, hora, equipo, actor, accion, resultado, original
   FROM eventos
   WHERE accion <> 'señal' AND hora >= '2026-11-18T21:55:00Z'
   ORDER BY hora;
   ```

   ¿Qué dato muestra que la copia no hace falta para explicar ese fallo? Señalá la columna y el valor. ¿Alcanzaba con decir que son equipos distintos?

**Para retomar:** guardá tus tres renglones y el dato del punto 4.

## 7. La puerta del museo (20 min)

**Sin ayuda**, en papel.

**Caso ficticio.** Un museo de faros tiene dos puertas con tarjeta, `norte` y `sur`. Su regla: **tres rechazos y después un pase, de la misma persona, en cinco minutos**. El borde entra, y lo seguro y lo posible se cuentan como en la práctica. Son los registros completos del 2 de diciembre de 2026, en UTC. Todos llegaron en el momento, salvo `g`:

```text
id  hora      puerta  persona  resultado  repite  llegada
a   10:57:30  norte   Lía      rechazo
b   10:58:10  norte   Lía      rechazo
c   10:59:50  norte   Lía      rechazo
d   11:02:30  norte   Lía      pase
e   11:20:00  sur     Bruno    rechazo
f   11:21:00  sur     Bruno    rechazo
g   11:21:00  sur     Bruno    rechazo    f       12:05:00
h   11:23:00  sur     Bruno    pase
i   11:40:00  sur     Nora     rechazo
j   11:41:00  sur     Nora     rechazo
k   11:43:20  norte   Nora     rechazo
l   11:43:20  sur     Nora     pase
m   11:50:00  sur     Omar     pase
n   11:51:00  sur     Omar     rechazo
o   11:52:00  sur     Omar     rechazo
p   11:53:00  sur     Omar     rechazo
q   11:56:10  sur     Omar     pase
```

Alguien resumió: «Bruno, Nora y Omar avisan: los tres tienen tres rechazos y un pase a las 11. Lía no, porque sus rechazos son de las 10». Entregá:

- el veredicto de cada pase, a las 11:30 si ya había ocurrido y a las 12:10, con los ids que lo sostienen;
- el resumen, reescrito para que se sostenga;
- el plazo más corto, en segundos, con el que Omar avisaría.

**Para retomar:** guardá tu entrega antes de abrir la solución.

## Qué entregar

- las respuestas de la parte 1 y la foto o copia de tu dibujo;
- `por-hora.sql`, `regla.sql` y `a-tal-hora.sql`, con lo que dijo `bash check.sh`;
- la tabla de la parte 5, el mensaje de las 15:10 y tu plazo con sus tres renglones;
- el dato del par cercano y la puerta del museo.
