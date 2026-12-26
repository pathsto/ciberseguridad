# Desafío 1 · Contestar con consultas qué pasó en una organización ficticia, sin perder ni repetir filas

Cubre las clases 1 a 5 y se resuelve con lo visto hasta la 5.

**Alcanza con las clases esenciales.** La 1 ayuda, pero es para profundizar: no hace falta.

Recibís cuatro tablas chicas y cuatro preguntas. Escribís las consultas, mostrás con una cuenta que no se perdió ni se repitió nada y corregís la conclusión de otra persona. Validás tu trabajo con un agente o con los resultados para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases y la [documentación de SQLite](https://www.sqlite.org/lang_select.html), en inglés. El asistente entra recién para validar.
- **Dónde se hace.** En SQLite, en tu computadora, con lo mismo que usaste en las clases.
- **Cuánto lleva.** Entre una hora y media y dos horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 6 o con otro tramo aunque no lo hayas terminado.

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

Las cuatro tablas están en [`datos.sql`](datos.sql). Con una copia del camino, desde la carpeta de este desafío:

```sh
sqlite3 taller.db < datos.sql
sqlite3 -box -nullvalue NULL taller.db
```

La segunda orden abre la consola. Si preferís no copiar el repositorio, abrí `datos.sql`, copiá el texto y pegalo en una consola de SQLite recién abierta.

- **No tenés `sqlite3`.** Con Python 3.12 o más nuevo, `python3 -m sqlite3 taller.db` abre otra consola: pegá ahí el texto de `datos.sql`. En Windows, donde dice `python3` probá con `py`.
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

## Qué tenés que lograr

1. **Los usos están todos y una sola vez.** Las consultas 1 y 2 no pierden ni repiten ninguno, y cada uso cae en el grupo que corresponde.
2. **Los resúmenes cuentan lo que se pide.** Las consultas 3 y 4 dan bien también con personas sin usos, nombres repetidos y minutos que faltan.
3. **Sabés qué demuestra cada resultado.** Las cuentas de control cierran con el total de origen, y la conclusión de Fabio queda explicada, corregida y sin afirmar de más.

## Qué entregás

Un solo texto con las seis partes: las consultas, lo que devolvieron con `datos.sql`, las cuentas y la respuesta sobre Fabio.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus seis partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con filas concretas. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede inventar una salida, decir que corrió algo que no corrió o aprobar de más. No le creas sin mirar:

- **Si dice que una consulta falla,** pedile los datos con los que falla y la fila que falta o sobra. Cargalos en otra base y corré tu consulta.
- **Si dice que anda,** probala vos con [`otros-datos.sql`](otros-datos.sql), que trae otra semana del mismo taller. Los resultados están en `comparar.md`.
- **Si discute en qué grupo va un uso,** buscá el llavero, la persona, la máquina y el día en las tablas de esta página.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados con los dos juegos de datos, las fallas más comunes y una solución. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los tres objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **La consulta 1 da menos de catorce filas.** Alguna unión descarta lo que no encuentra pareja. Volvé a la [lectura 2 de la clase 4](../../clases/04-unir-tablas/lectura-2.md).
- **Un uso sale dos veces.** Mirá con cuántas filas de la otra tabla se une. Volvé a la [lectura 3 de la clase 4](../../clases/04-unir-tablas/lectura-3.md).
- **No sabés cómo encontrar los que no estaban habilitados.** Empezá por los que sí. Después pensá qué le pasa a un uso en un `LEFT JOIN` cuando ninguna habilitación cumple la condición, y qué parte de la condición va en `ON`.
- **En la consulta 3 faltan personas, o los minutos crecieron.** Decí en voz alta qué es una fila antes de agrupar. Volvé a la [lectura 3 de la clase 5](../../clases/05-contar-y-resumir/lectura-3.md).
- **La consulta de Fabio no se entiende.** Corré sola la que está entre paréntesis y mirá todos los valores. Volvé a la [lectura 3 de la clase 3](../../clases/03-lo-que-no-se-sabe/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso, los datos y las consultas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
