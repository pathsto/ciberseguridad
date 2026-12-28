**`otros-datos.sql` es para el final.** Trae otra semana del mismo taller, para probar tus consultas cuando las termines. Para resolver alcanza con `datos.sql`.

Recibís cuatro tablas chicas y cuatro preguntas. Escribís las consultas, mostrás con una cuenta que no se perdió ni se repitió nada y corregís la conclusión de otra persona.

<!-- con-niveles
**Alcanza con las clases esenciales.** La 1 ayuda, pero es para profundizar: no hace falta.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la [documentación de SQLite](https://www.sqlite.org/lang_select.html), en inglés. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En SQLite, en tu computadora, con lo mismo que usaste en las clases.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. Un taller comparte máquinas. Cada máquina arranca cuando alguien apoya un llavero, y la base anota el uso. Para usar una máquina hay que estar habilitado en esa máquina. Los datos son de una semana.

**`personas`**: `legajo` identifica a la persona. Hay dos que se llaman Inés.

| legajo | nombre |
| --- | --- |
| 1 | Ema |
| 2 | Fabio |
| 3 | Inés |
| 4 | Inés |
| 5 | Tadeo |
| 6 | Zulma |

**`llaveros`**: de quién es cada llavero. Una persona puede tener más de uno. `NULL` quiere decir que nadie anotó a quién se le dio.

| numero | legajo |
| --- | --- |
| L1 | 1 |
| L2 | 2 |
| L3 | 3 |
| L4 | 4 |
| L5 | 1 |
| L6 | NULL |
| L7 | 5 |

**`habilitaciones`**: desde qué día puede usar cada persona una máquina. Vale desde ese mismo día y no vence. A veces se renueva y queda otra fila de la misma persona y la misma máquina.

| legajo | maquina | desde |
| --- | --- | --- |
| 1 | torno | 2027-03-01 |
| 1 | torno | 2027-08-20 |
| 1 | sierra | 2027-09-07 |
| 2 | sierra | 2027-05-10 |
| 3 | torno | 2027-06-02 |
| 4 | láser | 2027-04-15 |
| 5 | torno | 2027-01-20 |
| 6 | sierra | 2027-02-11 |

**`usos`**: cada fila es una vez que alguien arrancó una máquina. `minutos` es `NULL` si no se anotó cuánto duró. Puede aparecer un llavero que no está en la tabla `llaveros`.

| id | dia | llavero | maquina | minutos |
| --- | --- | --- | --- | --- |
| 1 | 2027-09-06 | L1 | torno | 50 |
| 2 | 2027-09-06 | L1 | sierra | 20 |
| 3 | 2027-09-06 | L2 | sierra | 45 |
| 4 | 2027-09-06 | L6 | sierra | 35 |
| 5 | 2027-09-07 | L3 | torno | 40 |
| 6 | 2027-09-07 | L4 | torno | 30 |
| 7 | 2027-09-07 | L5 | torno | NULL |
| 8 | 2027-09-07 | L5 | sierra | 25 |
| 9 | 2027-09-08 | L9 | láser | 60 |
| 10 | 2027-09-08 | L4 | láser | 55 |
| 11 | 2027-09-08 | L2 | láser | 15 |
| 12 | 2027-09-08 | L6 | torno | NULL |
| 13 | 2027-09-09 | L1 | torno | 50 |
| 14 | 2027-09-09 | L3 | torno | 70 |

## Preparar la base

Las cuatro tablas están en [`datos.sql`](datos.sql). Bajalo a una carpeta nueva, desde acá o desde «Archivos de trabajo», y abrí la terminal ahí:

```sh
sqlite3 taller.db < datos.sql
sqlite3 -box -nullvalue NULL taller.db
```

La segunda orden abre la consola. Si preferís no usar el archivo desde la terminal, abrilo con un editor de texto, copiá todo y pegalo en una consola de SQLite recién abierta.

- **No tenés `sqlite3`.** Con Python 3.12 o más nuevo, `python3 -m sqlite3 taller.db` abre otra consola: pegá ahí el texto de `datos.sql`. En Windows, donde dice `python3` probá con `py`.
- **Usás PowerShell.** Ahí `<` no funciona. La primera orden es `sqlite3 taller.db ".read datos.sql"`.
- **`table personas already exists`.** Ya la habías cargado. Seguí, o borrá `taller.db` y empezá de nuevo.

## Qué hay que hacer

**1. Cada uso con su persona.** Una fila por cada uso, con `id`, `maquina`, `legajo` y `nombre`. Cuando no se sabe quién fue, el uso sale igual, con esos dos datos vacíos.

**2. ¿Quien usó la máquina estaba habilitado ese día?** Repartí los usos en tres grupos, con una consulta para cada uno o como prefieras. Alcanza con mostrar el `id`:

- la persona estaba habilitada en esa máquina ese día;
- se sabe quién era y no estaba habilitada ese día;
- no se sabe, porque no se puede decir de quién es el llavero.

**3. Un renglón por persona.** Para las seis, también las que no usaron nada: `legajo`, `nombre`, cantidad de usos, suma de los minutos anotados y cuántos de sus usos quedaron sin minutos.

**4. Las máquinas más cargadas.** Qué máquina sumó, en un mismo día, **más de 100** minutos anotados: `dia`, `maquina` y minutos. Cuentan todos los usos, se sepa o no quién fue.

**5. Una cuenta para cada consulta.** Para 1, 2, 3 y 4 escribí dos cosas: qué representa una fila del resultado, y una cuenta con números que avisaría si se perdió o se repitió algo.

**6. La conclusión de Fabio.** Fabio quiso saber quién no tiene llavero y corrió esto:

```sql
SELECT legajo, nombre FROM personas
WHERE legajo NOT IN (SELECT legajo FROM llaveros);
```

No salió ninguna fila. Escribió: «Todas las personas tienen llavero». Explicá por qué la consulta no trae nada, escribí una que conteste lo que quería saber y decí qué se puede afirmar, y qué no, sobre la persona o las personas que salen.

Tus consultas tienen que dar bien **con cualquier otra semana del taller**, no solo con esta. Las reglas son las del caso: el `numero` de un llavero no se repite, todo `legajo` que figura en otra tabla existe en `personas`, y en `usos` solo pueden faltar los minutos.

## Qué entregás

Un solo texto con las seis partes: las consultas, lo que devolvieron con `datos.sql`, las cuentas y la respuesta sobre Fabio.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae los resultados con los dos juegos de datos, las fallas más comunes y una solución.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va primero con los datos que recibiste, después con los de otra semana y al final con las cuentas y la respuesta a Fabio. Dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Un uso en un grupo:** buscá el llavero, la persona, la máquina y el día en las tablas de esta página.
   - **Un renglón de un resumen:** elegí una persona o una máquina y sumá a mano sus minutos en la tabla `usos`.
   - **Una cuenta de control:** comparala con el total de la tabla de origen.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los tres objetivos quedan en «logrado»** y comprobaste un dato de cada uno. Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus seis partes en un solo mensaje, sin datos personales.
- **Por cada objetivo contesta** «logrado» o «todavía no», con filas concretas. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede inventar una salida, decir que corrió algo que no corrió o dar por logrado algo que no lo está. No le creas sin mirar:

- **Si dice que una consulta falla,** pedile los datos con los que falla y la fila que falta o sobra. Cargalos en otra base y corré tu consulta.
- **Si dice que anda,** probala vos con [`otros-datos.sql`](otros-datos.sql). Los resultados están en «Compará tu solución», parte 2.
- **Si discute en qué grupo va un uso,** buscalo en las tablas, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **La consulta 1 da menos de catorce filas.** Alguna unión descarta lo que no encuentra pareja. Volvé a la [lectura 2 de la clase 4](../../clases/04-unir-tablas/lectura-2.md).
- **Un uso sale dos veces.** Mirá con cuántas filas de la otra tabla se une. Volvé a la [lectura 3 de la clase 4](../../clases/04-unir-tablas/lectura-3.md).
- **No sabés cómo encontrar los que no estaban habilitados.** Empezá por los que sí. Después pensá qué le pasa a un uso en un `LEFT JOIN` cuando ninguna habilitación cumple la condición, y qué parte de la condición va en `ON`.
- **En la consulta 3 faltan personas, o los minutos crecieron.** Decí en voz alta qué es una fila antes de agrupar. Volvé a la [lectura 3 de la clase 5](../../clases/05-contar-y-resumir/lectura-3.md).
- **La consulta de Fabio no se entiende.** Corré sola la que está entre paréntesis y mirá todos los valores. Volvé a la [lectura 3 de la clase 3](../../clases/03-lo-que-no-se-sabe/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte 1.

> **Fuente:** el caso, los datos y las consultas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
