# Solución de referencia

Tus frases y tus decisiones pueden ser otras. Lo que tiene que coincidir son las cuentas y las tres comprobaciones. Las salidas son reales, de macOS con Python 3.14.3, el 23 de diciembre de 2026.

## 1. La lectura y los papeles

- **De dónde sale el 2:** un turno de 12 horas dividido por las 6 que lleva, en promedio, ocuparse de un problema con todo lo que sigue.
- **Si algo suena todos los días:** en algún momento se va a romper además otra cosa, y entonces se pasa el límite. Por eso espera una mediana de cero.
- **Las de poca importancia a cada hora:** cortan el trabajo y cansan, y con ese cansancio las serias se atienden con menos cuidado del que necesitan.
- **Muchas alertas de un solo problema:** agruparlas, silenciar las que repiten y acercarse a una alerta por problema.

Un detalle: en un lugar el capítulo da un máximo de dos por turno y, en otro, pone como ejemplo de meta «menos de dos». Son dos ejemplos, no una regla exacta.

## 2. Tres turnos a mano

| Turno | Interrupciones | Repetidas | Sin acción | Cómo se cuenta |
| --- | --- | --- | --- | --- |
| 10, noche | 1 | 0 | 1 | Solo A032, a las 06:16 del 11 |
| 11, día | 0 | 0 | 0 | No sonó nada entre las 11:00 y las 23:00 |
| 11, noche | 9 | 3 | 9 | De A033, a las 23:25, a A041, a las 07:52 del 12. Son 6 casos |

Por fecha, el 11 tendría 2 alertas y el 12, 11. Se pierden de vista las dos cosas que importan: que una misma persona, Rocío, recibió 9 seguidas de noche, y que el día del 11 estuvo tranquilo.

## 3. La consulta

La línea final decía «47 turnos, 110 interrupciones». Faltaban turnos por dos motivos: los que no tuvieron alertas y las noches que quedaban mezcladas con otra fecha. Una consulta corregida:

```sql
SELECT
    t.dia,
    t.turno,
    t.persona,
    COUNT(a.id) AS interrupciones,
    COUNT(a.id) - COUNT(DISTINCT a.caso) AS repetidas,
    COUNT(CASE WHEN a.cierre = 'sin acción' THEN 1 END) AS sin_accion
FROM turnos AS t
LEFT JOIN alertas AS a
    ON a.hora >= t.desde
    AND a.hora < t.hasta
GROUP BY t.dia, t.turno, t.persona
ORDER BY t.desde;
```

- **Las horas** arreglan las noches. La que tuvo 9 alertas decía 2.
- **`LEFT JOIN`** trae los turnos vacíos, y obliga a cambiar `COUNT(*)` por `COUNT(a.id)`. Si no, un turno sin alertas dice 1.
- **Las dos alertas perdidas** eran A111 y A112, de la madrugada del 30 de noviembre. Son de la noche del 29. Como en `turnos` ninguna fila tiene fecha 30, la unión por fecha no les encontraba pareja.

## 4. El promedio y el límite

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
```

**El límite es 2:** 180 minutos dividido por 90. Coincide con el del libro por casualidad, porque los tiempos son otros. Un límite de 1 sería más cómodo, pero con estas reglas no se puede cumplir: el 26 de noviembre de día sonaron dos asuntos distintos, de «muchas lecturas» y de «permiso nuevo», y las dos reglas tienen que seguir interrumpiendo por C19 y C44.

Contando interrupciones, pasaron el límite **14 turnos de 56**, y el promedio es justo 2. Contando casos serían 3: la noche del 11, la del 24 y el día 26. En los otros 11, lo que sobra repite una causa:

```text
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

**Para Irene:** «En promedio hubo dos interrupciones por turno, que es lo que se puede atender. Pero uno de cada cuatro turnos pasó ese límite, y dos noches tuvieron 9 y 8, mientras que en ocho turnos no sonó nada».

## 5. Ocho decisiones

Una versión que cumple:

| Regla | Decisión | Motivo, y qué se deja de ver | Responsable | Revisión |
| --- | --- | --- | --- | --- |
| ingreso tras fallos | interrumpir | Una de tres fue un ingreso ajeno, y podía esperar 1 hora | Irene Paz | 29/12 |
| permiso nuevo | interrumpir | Suena poco. C44 podía esperar 2 horas | Irene Paz | 29/12 |
| muchas lecturas | agrupar | Cada tarea suena 3 o 4 veces. Si una tarea prevista se desvía, la segunda alerta no suena | Tomás Luna | 15/12 |
| copia demorada | corregir, 120 | Lo normal es de 62 a 78 minutos y el umbral quedó viejo. No se ve una copia con problemas que tarde menos de 2 horas | Irene Paz | 15/12 |
| equipo sin señal | agrupar | Suena cada hora por la misma causa. No se oye cuánto se alarga | Rocío Vera | 15/12 |
| dirección nueva | horario | 14 de 15 casos eran conocidos, y el otro podía esperar 72 horas. Un caso urgente se vería tarde | Tomás Luna | 29/12 |
| poco espacio | horario | El disco se llena en días. No sirve si se llena en una hora | Irene Paz | 15/12 |
| cinco fallos | retirar | Si después entran, avisa «ingreso tras fallos». No se ve a quien prueba claves sin acertar | Tomás Luna | 29/12 |

```text
$ python3 guardia.py pasar
56 turnos, con un límite de 2 interrupciones por turno

                        antes  después
interrupciones          112    25
de noche                46     5
promedio por turno      2,00   0,45
el turno más cargado    9      2
turnos sobre el límite  14     0

Cola de horario: se miró 15 días. El más cargado, 2026-11-09, tuvo 2 casos.

Los casos reales:
caso  se ve más tarde  puede esperar  qué pasó
C12   0 h 03 min       1 h            Alguien de afuera adivinó la clave de mostrador
C19   0 h 00 min       4 h            El agente leyó datos de los socios, fuera de su tarea
C31   18 h 19 min      72 h           tablet-1 guardaba sus notas en un servicio que nadie había aprobado
C33   0 h 00 min       20 h           La copia se trabó y quedó a medias
C36   2 h 59 min       100 h          El disco de catalogo se llena de a poco
C40   0 h 00 min       8 h            archivos dejó de mandar registros
C44   0 h 00 min       2 h            Una cuenta de proveedor dada de baja volvió a tener permisos
```

**Tu versión puede ser otra.** Por ejemplo, dejar «cinco fallos» en horario conserva una lista de quién prueba claves, y corregir «equipo sin señal» a 5 horas calla las rutas del ómnibus: a cambio, C40 se ve casi 4 horas más tarde. Para «dirección nueva», un umbral de 2 también pasa. Es una decisión frágil: funciona porque el único caso real sonó dos veces, y eso se supo después.

**Lo que no se puede hacer.** «Permiso nuevo» no puede ir a horario: C44 se vería 15 horas y media más tarde, y podía esperar 2. Y de las ocho, solo se puede retirar una de las dos que vieron C12: sin cualquiera de las otras seis, un caso real queda sin ningún aviso.

**La idea de Tomás.** Las reglas que se cerraron siempre sin hacer nada son dos, «muchas lecturas» y «dirección nueva». Las dos tenían un caso real adentro, C19 y C31, que ninguna otra regla vio.

**Los tres cambios que tientan:**

- **`copia demorada` a horario:** C33 sonó un sábado a las 08:35 y se vería el lunes, 51 horas más tarde. Podía esperar 20.
- **`muchas lecturas` con umbral 401:** calla las tareas previstas y también a C19, que llegó a 300. El caso real no era más grande que una tarea común: lo que lo hacía grave era qué leyó, y el umbral mira cuánto.
- **`equipo sin señal` con umbral 4:** la noche del 24 suenan los valores 4, 5 y 6, tres interrupciones por un solo caso. Subir el umbral saca las primeras y deja las repetidas.

**Lo que no arregla ninguna de las cinco.** Agrupar deja una interrupción por cada tarea prevista del agente. Para sacarla hay que comparar la alerta con la lista de tareas, y eso es escribir otra regla. La cola tampoco es gratis: acá son 15 días con uno o dos casos cada uno, y alguien los tiene que mirar.

## 6. El cartel

```text
$ python3 guardia.py consultar "SELECT CASE WHEN hora < '2026-11-16T11:00:00Z' THEN '1. antes' ELSE '2. con cartel' END AS cuando, cierre, COUNT(*) AS alertas, ROUND(AVG(minutos), 1) AS minutos FROM alertas GROUP BY cuando, cierre"
cuando         cierre      alertas  minutos
1. antes       con acción  4        50.3
1. antes       sin acción  46       9.7
2. con cartel  con acción  6        52.3
2. con cartel  sin acción  56       1.7
```

- **Los minutos.** Los cierres sin acción pasaron de casi 10 minutos a menos de 2. Los cierres con acción siguieron llevando lo mismo, cerca de 50.
- **Casos reales con alertas cerradas sin acción.** Antes: C19, tres veces. Después: C31, dos veces; C36, siete, y C40, cinco. En C36 no fue grave, porque podía esperar 100 horas y todavía faltaba para llenarse.
- **C40.** La primera alerta sonó a la 01:10 y recién con la de las 06:10 alguien hizo algo: cinco horas, con cinco cierres de un minuto en el medio.
- **C19.** Fue antes del cartel, la noche de las 9 alertas, y también se cerró en uno o dos minutos. O sea que se puede cerrar sin mirar por apuro o por exceso de carga, y la planilla muestra lo mismo.

**Para Irene:** «Desde el cartel, cerrar sin hacer nada pasó de llevar casi 10 minutos a menos de 2. Eso no muestra si se miró: en esas dos semanas hubo tres problemas reales con alertas cerradas así, y uno siguió cinco horas. No está probado que sea por el cartel. Pero el premio paga lo mismo un cierre bien hecho que uno sin mirar, y el segundo es más rápido. Propongo sacarlo y mirar otras cosas: cuántos turnos pasan el límite, y diez alertas cerradas por semana, sorteadas, para revisarlas de nuevo».

## 7. La escuela de música

1. **La carga.** Son 35 en 14 turnos: 2,5 en promedio. Pasaron el límite tres: el martes de día, con 3 (A, B y F); el jueves de noche, con 11 (B y las 10 cámaras); y el viernes de noche, con 5 (B, las tres de C y la A del sábado a las 02:10, que es de ese turno).
2. **La regla D.** Se anotó un caso por cámara, y la causa es una sola: el aparato desenchufado. Si se agrupa por el caso anotado, siguen sonando 10. Primero hay que corregir cómo se agrupa: por el aparato que las conecta, no por la cámara.
3. **Las decisiones:**
   - **A, interrumpir.** El caso real podía esperar una hora.
   - **B, horario.** Falta instalarla, y puede esperar 10 días. También sirve callarla hasta la fecha en que se instale.
   - **C, agrupar.** Tres avisos de la misma causa. Horario no sirve: del viernes a las 23:00 al lunes a las 9:00 hay 58 horas, y podía esperar 24.
   - **D, agrupar por el aparato.** Una interrupción. Diez cámaras sin conexión a la vez merecen que alguien mire.
   - **E, interrumpir, como está.** No gasta atención, y ninguna otra regla vería ese borrado.
   - **F, retirar u horario.** No hay nada para hacer con una equivocación. Si se retira, nadie nota a quien prueba una clave por día.

   Cada una lleva además a Beto o a Lila y una fecha.
4. **La semana otra vez.** Martes de día, 1. Jueves de noche, 1. Viernes de noche, 2: C a las 23:00 y A a las 02:10. El ingreso ajeno y la copia se ven a la misma hora que antes. La actualización, que sonaba el lunes a las 8:00, se ve a las 9:00.
5. **El comentario.** Que E no haya sonado dice que esa semana no se vio ningún borrado, no que la regla sobre. Lo que habría que hacer es probarla con un borrado de mentira. Y los tiempos de Lila y de Beto no dicen quién trabaja mejor: falta saber qué le tocó a cada uno y si, al volver a mirar algunas alertas cerradas, estaban bien cerradas.
6. **Lo que no demuestra.** Que la semana próxima vaya a ser así, porque las decisiones se eligieron con esta. Tampoco que no haya habido otros problemas: solo se puede volver a pasar lo que alguna regla vio.

## El museo de la tercera lectura

Falta saber si el caso que se ve 30 horas más tarde podía esperar tanto, y repetir la cuenta con abril: «funciona» se dijo mirando el mismo mes con el que se eligió el umbral. La frase que no se sostiene es la última. Que el tiempo de cierre baje a la mitad dice que se cierra antes, no que se mire mejor. Que el turno más cargado haya quedado en 2 sí es un dato a favor, porque ese es su límite.
