# Cuatro semanas de Amancay

La práctica suma 185 minutos en siete partes. Podés cortar al terminar cualquiera: la nota «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es al final de la parte 4.

**Ayuda permitida: documentación** en las partes 1 a 6: los textos de la clase, el README del laboratorio y las páginas enlazadas. Sirve para buscar cómo se usa algo, no para que te den el resultado. En la parte 7, **sin ayuda**. Todo es gratis y sin cuenta.

**Antes de comprobar** escribí qué esperás ver. **Después** compará y explicá la diferencia. Cerrá cada parte con algo que tu evidencia demuestra y algo que no.

**Elegí una vía** y anotala:

- **Con Linux o macOS:** necesitás Bash y Python 3.9 o posterior, que ya trae SQLite. No se instala nada más. En Windows sirve WSL, el Linux que se instala dentro de Windows, o una máquina virtual con Linux.
- **Sin eso:** hacés el mismo trabajo en papel con las salidas guardadas del final, y te corregís con la solución. Junto a cada resultado anotá «leído», no «ejecutado».

Todos los datos son inventados. Los programas leen archivos de su carpeta: ninguno usa la red.

**Si algo falla, no sigas con el paso siguiente.** Anotá el comando y el mensaje, y mirá «Si algo falla» en el README.

## 1. La lectura y los papeles (30 min)

1. Conseguí el laboratorio, si no lo tenés: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Sin `git`, en esa misma página, **Code** y **Download ZIP**. Si bajaste el ZIP, la primera carpeta se llama `ciberseguridad-main`. Después:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/11-turnos-y-alertas
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` tiene que mostrar 3.9 o un número mayor. `preparar.sh` crea `trabajo/`, con cuatro archivos para completar.
2. Leé en inglés, en el capítulo 11 de *Site Reliability Engineering*, [«Balance in Quality»](https://sre.google/sre-book/being-on-call/#balance-in-quality) y [«Operational Overload»](https://sre.google/sre-book/being-on-call/#xref_oncall_overload). *Page* es la alerta que interrumpe a una persona; *on-call*, estar de guardia; *postmortem*, el informe que se escribe después de un problema; *root cause*, la causa de fondo. Contestá con tus palabras:
   - ¿De qué dos números sale el máximo de dos por turno?
   - ¿Qué dice que va a pasar si un mismo problema hace sonar una alerta todos los días?
   - ¿Qué efecto tienen las alertas de poca importancia que suenan cada hora?
   - ¿Qué propone cuando un solo problema genera muchas alertas?

   Si la página no abre, usá el resumen de las lecturas y anotalo.
3. **El caso, ficticio.** La Biblioteca Rodante Amancay presta libros desde un ómnibus y tiene una sede. Irene Paz, Tomás Luna y Rocío Vera se turnan para atender las alertas. Hay dos turnos: el **día**, de 11:00 a 23:00 UTC, y la **noche**, de 23:00 a 11:00 UTC. En la sede son tres horas menos: de 8 a 20 y de 20 a 8. Hoy es martes 1 de diciembre de 2026, y hay que revisar las cuatro semanas que empezaron el lunes 2 de noviembre.

   ```sh
   python3 guardia.py mostrar datos/reglas.csv
   python3 guardia.py mostrar datos/turnos.csv
   ```

   Hay ocho reglas. Cada una compara un `valor` con su `umbral` y avisa si lo alcanza. Hoy las ocho interrumpen a quien está de turno.
4. Mirá las alertas de dos días. El segundo número no entra:

   ```sh
   python3 guardia.py mostrar datos/alertas.csv 2026-11-10T23:00:00Z 2026-11-12T23:00:00Z
   ```

   Ya vienen agrupadas: `caso` es el mismo en las alertas que tienen la misma causa. `cierre` dice si quien atendió hizo algo, y `minutos`, cuánto tardó en cerrarla.
5. **Predecí**, sin contar: en cuatro semanas hubo 112 alertas en 56 turnos. ¿Cuántas te parece que tuvo el turno más cargado?

**Para retomar:** guardá tus respuestas y tu predicción.

## 2. Tres turnos a mano (20 min)

En `trabajo/mano.csv` hay cuatro turnos. El primero está hecho:

```text
dia,turno,interrupciones,repetidas,sin_accion
2026-11-12,día,3,2,3
```

Entre las 11:00 y las 23:00 UTC del 12 sonaron tres alertas, todas del caso C21: la primera trae la novedad y las otras dos la repiten. Las tres se cerraron sin hacer nada.

1. Con la lista del paso anterior, completá los otros tres. `dia` es la fecha en que **empieza** el turno.
2. Al lado, en papel, anotá la hora de la primera y de la última alerta de cada turno.
3. **Todavía no corras nada.** Escribí de cuál cuenta dudás más. Después:

   ```sh
   bash check.sh mano
   ```

   Dice qué cuenta revisar, no la respuesta.
4. Contestá: si hubieras contado por fecha, ¿cuántas alertas le tocaban al 11 y cuántas al 12? ¿Qué se pierde de vista?

Sin Linux ni macOS: escribí la tabla en papel con la **salida A**.

**Para retomar:** guardá `mano.csv`.

## 3. La consulta, para los 56 turnos (35 min)

`trabajo/por_turno.sql` tendría que hacer lo mismo con las cuatro semanas. Corre sin dar ningún error, y todavía no sirve.

1. Mirá qué da. `ver` corre esa consulta. La última línea cuenta los turnos y suma las interrupciones:

   ```sh
   python3 guardia.py ver
   ```

   Compará esa línea con lo que sabés: son 56 turnos y 112 alertas. Buscá también los turnos que hiciste a mano. Anotá todo lo que no coincide, antes de tocar nada.
2. Abrí `trabajo/por_turno.sql` con un editor de texto. Hay cuatro cosas para hacer. Antes de cada una, anotá qué va a cambiar; después corré `python3 guardia.py ver`:
   - **La unión compara la fecha de la alerta con la del turno.** En `turnos` están las horas `desde` y `hasta`: usalas. «Desde» entra y «hasta» no.
   - **Los turnos sin alertas no aparecen.** Tienen que salir, con 0 en las tres cuentas.
   - **`repetidas` dice siempre 0.** Es la cantidad de alertas del turno menos la cantidad de casos distintos. `COUNT(DISTINCT x)` cuenta los valores distintos de `x`.
   - **`sin_accion` dice siempre 0.** Es cuántas tienen `sin acción` en `cierre`. `COUNT(CASE WHEN … THEN 1 END)` cuenta las filas que cumplen una condición.
3. Con las cuatro hechas:

   ```sh
   bash check.sh turnos
   ```

   Prueba tu consulta con Amancay y con otras 30 listas inventadas, que traen turnos vacíos y alertas en los bordes. Si falla, dice en qué turno mirar.
4. Contestá: ¿por qué se perdían dos alertas, si la consulta no da ningún error? Buscá en `datos/alertas.csv` las últimas.

Sin Linux ni macOS: en la **salida B** está la consulta. Escribí en papel las correcciones y qué da cada una para los turnos que hiciste a mano.

**Para retomar:** guardá `por_turno.sql`.

## 4. El promedio y el límite (20 min)

`consultar` corre otra consulta. Adentro, `por_turno` es el resultado de la tuya.

1. Mirá el promedio y, después, cuántos turnos hubo de cada tamaño:

   ```sh
   python3 guardia.py consultar "SELECT SUM(interrupciones) AS total, AVG(interrupciones) AS promedio, MAX(interrupciones) AS maximo FROM por_turno"
   python3 guardia.py consultar "SELECT interrupciones, COUNT(*) AS turnos FROM por_turno GROUP BY interrupciones"
   ```

   Compará el máximo con tu predicción de la parte 1.
2. Sumá por turno y por persona:

   ```sh
   python3 guardia.py consultar "SELECT turno, SUM(interrupciones) AS interrupciones, SUM(repetidas) AS repetidas, SUM(sin_accion) AS sin_accion FROM por_turno GROUP BY turno"
   python3 guardia.py consultar "SELECT persona, SUM(interrupciones) AS interrupciones, MAX(interrupciones) AS peor_turno FROM por_turno GROUP BY persona"
   ```

3. **Fijá el límite.** En Amancay, un caso que hay que atender lleva 90 minutos, entre mirarlo, arreglarlo y anotarlo. Acordaron que la guardia no ocupe más de 3 horas de cada turno: el resto es trabajo propio, o sueño. Hacé la cuenta, escribí el número en `trabajo/limite.txt` y comprobalo:

   ```sh
   bash check.sh limite
   ```

4. ¿Cuántos turnos pasaron ese límite, contando interrupciones y no casos? Listalos, cambiando el 0 por tu número:

   ```sh
   python3 guardia.py consultar "SELECT dia, turno, persona, interrupciones, repetidas, sin_accion FROM por_turno WHERE interrupciones > 0 ORDER BY interrupciones DESC, dia"
   ```

5. Escribí dos frases para Irene: una con el promedio y otra con lo que el promedio no muestra.

Sin Linux ni macOS: **salidas C**.

**Para retomar:** guardá `limite.txt` y tus frases. Este es un buen lugar para cortar.

## 5. Ocho decisiones (40 min)

1. Mirá, por regla, cuánto sonó y qué terminó siendo:

   ```sh
   python3 guardia.py consultar "SELECT a.regla, c.real, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, SUM(a.cierre = 'sin acción') AS sin_accion, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM alertas AS a JOIN casos AS c ON c.caso = a.caso GROUP BY a.regla, c.real"
   ```

   `real` dice si el caso era un problema de verdad. `menor` y `mayor` son los valores entre los que sonó.
2. Mirá los siete casos reales. `espera_horas` es cuánto podía esperar cada uno sin que empeorara, según lo que anotaron en Amancay al terminar:

   ```sh
   python3 guardia.py consultar "SELECT a.caso, a.regla, a.hora, a.valor, a.cierre, c.espera_horas, c.que_paso FROM alertas AS a JOIN casos AS c ON c.caso = a.caso WHERE c.real = 'sí' ORDER BY a.hora"
   ```

3. Decidí para cada regla y completá `trabajo/decisiones.csv`. Así las interpreta el programa:

   | Decisión | Qué hace |
   | --- | --- |
   | `interrumpir` | Suena siempre, como hoy |
   | `horario` | Va a una cola que se mira de lunes a viernes a las 12:00 UTC, las 9 en la sede |
   | `agrupar` | En cada turno suena la primera alerta de cada caso, y las otras se suman a ella |
   | `corregir` | Se sube el umbral: suena solo si el valor llega al número que pongas en `umbral` |
   | `retirar` | No suena más |

   En `motivo`, escribí qué viste y qué se deja de ver. En `responsable`, una de las tres personas. En `revision`, una fecha después de hoy. Un renglón completo, de otra organización, se ve así:

   ```text
   temperatura alta,corregir,35,"Sonaba con 28 grados, lo normal en verano. No se ve una suba que pare en 34",Abel,2026-12-15
   ```

4. **Predecí**: cuántas interrupciones van a quedar, cuál va a ser el turno más cargado y qué caso real se va a ver más tarde. Después volvé a pasar las cuatro semanas:

   ```sh
   python3 guardia.py pasar
   ```

5. Si un turno se pasa del límite o un caso queda sin aviso, cambiá **una decisión por vez** y anotá qué cambió. Cuando te convenza:

   ```sh
   bash check.sh decisiones
   ```

   Comprueba que ningún turno pase el límite, que cada caso real conserve un aviso y que llegue antes de lo que podía esperar. Hay muchas combinaciones que cumplen. El programa mira que haya motivo, responsable y fecha, pero no los lee: los comparás vos con la solución.
6. Probá tres cambios que tientan, de a uno, volviendo cada vez a tu versión:
   - `copia demorada` a `horario`;
   - `muchas lecturas` con `corregir` y un umbral de 401, que calla todas las tareas previstas;
   - `equipo sin señal` a `corregir`, con el umbral 4.

   Para cada uno, anotá qué comprobación falla y por qué.

Sin Linux ni macOS: con las **salidas D**, completá las ocho decisiones en papel. Después volvé a pasar solo los turnos que superaban el límite, que son los únicos que hay que bajar, y calculá la demora de los siete casos reales.

**Para retomar:** guardá `decisiones.csv` y lo que mostró cada prueba.

## 6. El cartel (15 min)

El lunes 16 de noviembre a las 11:00 UTC, Irene colgó un cartel con quién cerraba las alertas más rápido, y un premio.

1. **Predecí** qué pasó con los minutos. Después:

   ```sh
   python3 guardia.py consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
   ```

2. Volvé a la lista de casos reales de la parte 5. ¿Cuáles tuvieron una alerta cerrada sin hacer nada? Separá los de antes y los de después del cartel.
3. Mirá C40, hora por hora. ¿Cuánto tardó en hacerse algo desde la primera alerta? ¿Y C19, que fue antes del cartel: qué otra cosa pasaba esa noche?
4. Escribí para Irene, en cuatro o cinco frases: qué muestra el número de los minutos, qué no muestra, por qué premiar el cierre rápido invita a cerrar sin mirar y qué mirarías en su lugar.

Sin Linux ni macOS: **salidas A, D y E**.

**Para retomar:** guardá tu texto.

## 7. La escuela de música (25 min)

Las dos vías hacen esta parte igual, en papel y **sin ayuda**. Caso ficticio.

En una escuela de música, Beto y Lila se turnan de 8 a 20 y de 20 a 8. Un caso lleva una hora, y acordaron dedicar a la guardia hasta dos horas por turno: el límite es de 2 interrupciones. La cola de horario se mira de lunes a viernes a las 9:00. Esta es una semana, de lunes a domingo, en 14 turnos:

| Regla | Cuándo sonó | Casos anotados | Cerradas sin hacer nada | Qué era |
| --- | --- | --- | --- | --- |
| **A.** Ingreso desde otro país | Martes 15:00 y sábado 02:10 | 2 | 1 | El martes, una profesora de viaje. El sábado, alguien ajeno: podía esperar 1 hora |
| **B.** Actualización pendiente | Una vez al empezar cada turno | 1 | 14 | Falta instalarla. Puede esperar 10 días |
| **C.** La copia no terminó | Viernes 23:00 y 23:30, y sábado 00:00 | 1 | 2 | El disco de copias estaba lleno. Podía esperar 24 horas |
| **D.** Cámara sin conexión | Jueves, de 21:00 a 21:10: una vez por cada una de las 10 cámaras | 10 | 10 | Alguien desenchufó el aparato que las conecta a todas, y lo volvió a enchufar |
| **E.** Se borraron todas las grabaciones | Nunca | 0 | 0 | |
| **F.** Una contraseña equivocada | Una vez por día, de lunes a sábado, siempre a las 10:00 | 6 | 6 | Gente apurada |

Entregá:

1. el total, el promedio por turno, y qué turnos pasaron el límite, con cuántas;
2. qué está mal en los «10 casos» de la regla D, y qué consecuencia tiene al agrupar;
3. una decisión para cada regla, con motivo, responsable y fecha;
4. la semana vuelta a pasar: cuántas interrupciones quedan en los turnos que habían superado el límite, y cuánto más tarde se ve cada problema real;
5. tu respuesta a este comentario: «E no sonó nunca, así que sobra. Y Lila cierra en 30 segundos lo que a Beto le lleva 9 minutos: que Beto aprenda de Lila»;
6. algo que tu nueva semana no demuestra.

**Para retomar:** guardá tu respuesta antes de abrir la solución.

## Salidas guardadas

Son salidas reales de este laboratorio, corrido el 23 de diciembre de 2026 en macOS con Python 3.14.3 y SQLite 3.53.4. `probar.sh` las compara con lo que sale en Ubuntu cada vez que cambia el laboratorio. Los datos son siempre los mismos, así que en tu máquina tienen que dar igual.

**Salida A.** Las reglas, y las alertas de dos días:

```text
$ python3 guardia.py mostrar datos/reglas.csv
regla                avisa_cuando                                              valor       umbral
ingreso tras fallos  una cuenta entra después de cinco fallos en diez minutos  intentos    6
permiso nuevo        una cuenta recibe permiso para administrar                permisos    1
muchas lecturas      el agente lee otros 100 archivos en la misma tarea        archivos    100
copia demorada       la copia de la noche termina y tardó más de una hora      minutos     60
equipo sin señal     un equipo pasa otra hora sin mandar registros             horas       1
dirección nueva      un equipo usa una dirección que no conocía                veces       1
poco espacio         a las 09:00 un disco pasa el 80 %                         por ciento  81
cinco fallos         una cuenta falla cinco veces en diez minutos              intentos    5

$ python3 guardia.py mostrar datos/alertas.csv 2026-11-10T23:00:00Z 2026-11-12T23:00:00Z
id    hora                  regla             equipo     valor  caso  cierre      minutos
A032  2026-11-11T06:16:19Z  copia demorada    archivos   76     C02   sin acción  9
A033  2026-11-11T23:25:12Z  dirección nueva   agentes    1      C16   sin acción  1
A034  2026-11-12T00:40:07Z  equipo sin señal  bibliobus  1      C17   sin acción  2
A035  2026-11-12T01:40:08Z  equipo sin señal  bibliobus  2      C17   sin acción  1
A036  2026-11-12T02:15:56Z  cinco fallos      archivos   6      C18   sin acción  3
A037  2026-11-12T03:20:04Z  muchas lecturas   archivos   100    C19   sin acción  2
A038  2026-11-12T03:47:01Z  muchas lecturas   archivos   200    C19   sin acción  1
A039  2026-11-12T04:21:54Z  muchas lecturas   archivos   300    C19   sin acción  1
A040  2026-11-12T06:06:05Z  copia demorada    archivos   66     C02   sin acción  1
A041  2026-11-12T07:52:28Z  dirección nueva   archivos   1      C20   sin acción  1
A042  2026-11-12T14:08:05Z  muchas lecturas   catalogo   100    C21   sin acción  9
A043  2026-11-12T14:19:45Z  muchas lecturas   catalogo   200    C21   sin acción  15
A044  2026-11-12T14:31:16Z  muchas lecturas   catalogo   300    C21   sin acción  10
```

**Salida B.** La consulta sin corregir, y la última línea de lo que da:

```sql
SELECT
    t.dia,
    t.turno,
    t.persona,
    COUNT(*) AS interrupciones,
    0 AS repetidas,
    0 AS sin_accion
FROM turnos AS t
JOIN alertas AS a
    ON date(a.hora) = t.dia
    AND t.turno = CASE
        WHEN time(a.hora) >= '11:00:00' AND time(a.hora) < '23:00:00' THEN 'día'
        ELSE 'noche'
    END
GROUP BY t.dia, t.turno, t.persona
ORDER BY t.desde;
```

```text
$ python3 guardia.py ver | tail -n 1
(47 turnos, 110 interrupciones)
```

**Salidas C.** Con la consulta corregida:

```text
$ python3 guardia.py consultar "SELECT SUM(interrupciones) AS total, AVG(interrupciones) AS promedio, MAX(interrupciones) AS maximo FROM por_turno"
total  promedio  maximo
112    2.0       9

$ python3 guardia.py consultar "SELECT interrupciones, COUNT(*) AS turnos FROM por_turno GROUP BY interrupciones"
interrupciones  turnos
0               8
1               23
2               11
3               5
4               2
5               3
6               2
8               1
9               1

$ python3 guardia.py consultar "SELECT turno, SUM(interrupciones) AS interrupciones, SUM(repetidas) AS repetidas, SUM(sin_accion) AS sin_accion FROM por_turno GROUP BY turno"
turno  interrupciones  repetidas  sin_accion
día    66              29         61
noche  46              9          41

$ python3 guardia.py consultar "SELECT persona, SUM(interrupciones) AS interrupciones, MAX(interrupciones) AS peor_turno FROM por_turno GROUP BY persona"
persona     interrupciones  peor_turno
Irene Paz   36              8
Rocío Vera  43              9
Tomás Luna  33              5

$ python3 guardia.py consultar "SELECT dia, turno, persona, interrupciones, repetidas, sin_accion FROM por_turno WHERE interrupciones > 2 ORDER BY interrupciones DESC, dia"
dia         turno  persona     interrupciones  repetidas  sin_accion
2026-11-11  noche  Rocío Vera  9               3          9
2026-11-24  noche  Irene Paz   8               5          7
2026-11-19  día    Rocío Vera  6               4          6
2026-11-26  día    Irene Paz   6               3          5
2026-11-03  día    Tomás Luna  5               3          4
2026-11-10  día    Rocío Vera  5               3          4
2026-11-17  día    Irene Paz   5               3          5
2026-11-05  día    Irene Paz   4               2          4
2026-11-24  día    Tomás Luna  4               2          4
2026-11-04  día    Rocío Vera  3               1          3
2026-11-06  día    Tomás Luna  3               1          3
2026-11-07  noche  Tomás Luna  3               1          1
2026-11-12  día    Tomás Luna  3               2          3
2026-11-18  día    Tomás Luna  3               1          3
```

**Salidas D.** Las reglas y los casos reales:

```text
$ python3 guardia.py consultar "SELECT a.regla, c.real, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, SUM(a.cierre = 'sin acción') AS sin_accion, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM alertas AS a JOIN casos AS c ON c.caso = a.caso GROUP BY a.regla, c.real"
regla                real  alertas  casos  sin_accion  menor  mayor
cinco fallos         no    5        5      5           5      7
cinco fallos         sí    1        1      0           5      5
copia demorada       no    21       1      21          62     78
copia demorada       sí    1        1      0           215    215
dirección nueva      no    14       14     14          1      1
dirección nueva      sí    2        1      2           1      2
equipo sin señal     no    16       8      16          1      2
equipo sin señal     sí    6        1      5           1      6
ingreso tras fallos  no    2        2      0           6      7
ingreso tras fallos  sí    1        1      0           6      6
muchas lecturas      no    29       8      29          100    400
muchas lecturas      sí    3        1      3           100    300
permiso nuevo        no    2        2      0           1      1
permiso nuevo        sí    1        1      0           1      1
poco espacio         sí    8        1      7           81     88

$ python3 guardia.py consultar "SELECT a.caso, a.regla, a.hora, a.valor, a.cierre, c.espera_horas, c.que_paso FROM alertas AS a JOIN casos AS c ON c.caso = a.caso WHERE c.real = 'sí' ORDER BY a.hora"
caso  regla                hora                  valor  cierre      espera_horas  que_paso
C12   cinco fallos         2026-11-08T04:12:25Z  5      con acción  1             Alguien de afuera adivinó la clave de mostrador
C12   ingreso tras fallos  2026-11-08T04:15:54Z  6      con acción  1             Alguien de afuera adivinó la clave de mostrador
C19   muchas lecturas      2026-11-12T03:20:04Z  100    sin acción  4             El agente leyó datos de los socios, fuera de su tarea
C19   muchas lecturas      2026-11-12T03:47:01Z  200    sin acción  4             El agente leyó datos de los socios, fuera de su tarea
C19   muchas lecturas      2026-11-12T04:21:54Z  300    sin acción  4             El agente leyó datos de los socios, fuera de su tarea
C31   dirección nueva      2026-11-19T17:40:24Z  1      sin acción  72            tablet-1 guardaba sus notas en un servicio que nadie había aprobado
C31   dirección nueva      2026-11-19T21:55:07Z  2      sin acción  72            tablet-1 guardaba sus notas en un servicio que nadie había aprobado
C33   copia demorada       2026-11-21T08:35:18Z  215    con acción  20            La copia se trabó y quedó a medias
C36   poco espacio         2026-11-23T09:00:25Z  81     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-24T09:00:26Z  82     sin acción  100           El disco de catalogo se llena de a poco
C40   equipo sin señal     2026-11-25T01:10:15Z  1      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T02:10:45Z  2      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T03:10:06Z  3      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T04:10:00Z  4      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T05:10:03Z  5      sin acción  8             archivos dejó de mandar registros
C40   equipo sin señal     2026-11-25T06:10:29Z  6      con acción  8             archivos dejó de mandar registros
C36   poco espacio         2026-11-25T09:00:13Z  83     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-26T09:00:00Z  84     sin acción  100           El disco de catalogo se llena de a poco
C44   permiso nuevo        2026-11-26T20:30:02Z  1      con acción  2             Una cuenta de proveedor dada de baja volvió a tener permisos
C36   poco espacio         2026-11-27T09:00:17Z  85     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-28T09:00:55Z  86     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-29T09:00:51Z  87     sin acción  100           El disco de catalogo se llena de a poco
C36   poco espacio         2026-11-30T09:00:37Z  88     con acción  100           El disco de catalogo se llena de a poco
```

Los turnos con más de dos interrupciones, regla por regla:

```text
$ python3 guardia.py consultar "SELECT h.dia, h.turno, a.regla, COUNT(*) AS alertas, COUNT(DISTINCT a.caso) AS casos, MIN(a.valor) AS menor, MAX(a.valor) AS mayor FROM por_turno AS t JOIN turnos AS h ON h.dia = t.dia AND h.turno = t.turno JOIN alertas AS a ON a.hora >= h.desde AND a.hora < h.hasta WHERE t.interrupciones > 2 GROUP BY h.desde, a.regla"
dia         turno  regla                alertas  casos  menor  mayor
2026-11-03  día    muchas lecturas      4        1      100    400
2026-11-03  día    permiso nuevo        1        1      1      1
2026-11-04  día    dirección nueva      1        1      1      1
2026-11-04  día    equipo sin señal     2        1      1      2
2026-11-05  día    cinco fallos         1        1      5      5
2026-11-05  día    muchas lecturas      3        1      100    300
2026-11-06  día    dirección nueva      1        1      1      1
2026-11-06  día    equipo sin señal     2        1      1      2
2026-11-07  noche  cinco fallos         1        1      5      5
2026-11-07  noche  copia demorada       1        1      78     78
2026-11-07  noche  ingreso tras fallos  1        1      6      6
2026-11-10  día    ingreso tras fallos  1        1      6      6
2026-11-10  día    muchas lecturas      4        1      100    400
2026-11-11  noche  cinco fallos         1        1      6      6
2026-11-11  noche  copia demorada       1        1      66     66
2026-11-11  noche  dirección nueva      2        2      1      1
2026-11-11  noche  equipo sin señal     2        1      1      2
2026-11-11  noche  muchas lecturas      3        1      100    300
2026-11-12  día    muchas lecturas      3        1      100    300
2026-11-17  día    cinco fallos         1        1      7      7
2026-11-17  día    muchas lecturas      4        1      100    400
2026-11-18  día    dirección nueva      1        1      1      1
2026-11-18  día    equipo sin señal     2        1      1      2
2026-11-19  día    dirección nueva      2        1      1      2
2026-11-19  día    muchas lecturas      4        1      100    400
2026-11-24  día    cinco fallos         1        1      5      5
2026-11-24  día    muchas lecturas      3        1      100    300
2026-11-24  noche  copia demorada       1        1      62     62
2026-11-24  noche  equipo sin señal     6        1      1      6
2026-11-24  noche  poco espacio         1        1      83     83
2026-11-26  día    dirección nueva      1        1      1      1
2026-11-26  día    muchas lecturas      4        1      100    400
2026-11-26  día    permiso nuevo        1        1      1      1
```

**Salida E.** El cartel:

```text
$ python3 guardia.py consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
cuando         cierre      alertas  minutos
1. antes       con acción  4        50.3
1. antes       sin acción  46       9.7
2. con cartel  con acción  6        52.3
2. con cartel  sin acción  56       1.7
```
