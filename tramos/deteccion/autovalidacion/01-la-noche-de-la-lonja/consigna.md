# Desafío 1 · Unir registros de varias fuentes y decir qué preguntas no pueden contestar

Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Alcanza con las clases esenciales.** La 4 ayuda, pero es para profundizar: no hace falta. La regla de la parte 3 se puede escribir en pasos.

Una lonja, el lugar donde se subasta el pescado del puerto, tiene tres registros de una misma noche, y cada uno dice las cosas a su manera. Los pasás a una misma forma, averiguás quién estaba detrás de cada nombre, unís dos fuentes por tiempo y decís qué preguntas quedan sin respuesta. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases, la documentación de [Python](https://docs.python.org/es/3/library/sqlite3.html) y la de [SQLite](https://www.sqlite.org/lang_datefunc.html), en inglés. El asistente entra recién para validar.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior, que ya trae SQLite. No se instala nada. Son 60 líneas: también se puede hacer entero en papel o en una planilla.
- **Cuánto lleva.** Alrededor de tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 aunque no lo hayas terminado.

## El caso

Caso ficticio. En la lonja trabajan Ofelia, Ramiro, Silvio y Tadea. Hay también una cuenta compartida, `caja`, y un agente de IA, `pregonero`, que lee archivos y arma la lista de precios de la mañana.

Miramos **seis horas: del 5 de mayo de 2027 a las 22:00 al 6 de mayo a las 04:00, en UTC**. La primera hora entra y la última no. En la lonja, que está tres horas detrás de UTC, son de las 19:00 a la 01:00.

| Fuente | Archivo | Equipos que tendrían que mandar | Qué anota | Qué no anota |
| --- | --- | --- | --- | --- |
| `puerta` | [`puerta.txt`](puerta.txt) | `lector-oficina`, `lector-camara`, `lector-muelle` | Cada apertura, con la tarjeta | Quién sale, ni cuánta gente pasa |
| `ingresos` | [`ingresos.csv`](ingresos.csv) | `balanza`, `facturas` | Cada intento de entrar, con la cuenta | Qué se hace después de entrar |
| `agente` | [`agente.jsonl`](agente.jsonl) | `agentes` | Cada archivo que lee `pregonero` y quién se lo pidió | Lo que escribe o cambia, y lo que leen las personas |

**Cómo leer cada archivo:**

- **`puerta.txt`** tiene la hora local de la lonja, UTC−3, sin decirlo en la línea. Primero va el día y después el mes.
- **`ingresos.csv`** está en UTC. En `resultado`, `ok` es éxito y `error` es fallo. La ficha no nombra otros valores.
- **`agente.jsonl`** trae un JSON por línea, con la zona escrita en la hora.
- **`llego`** es cuándo se guardó la línea en el lugar donde buscás. Está siempre en UTC.
- **La señal.** Cada equipo manda una por hora, aunque no pase nada, apenas empieza la hora. Si está, esa hora tiene datos de ese equipo. Si no está, de esa hora no se sabe nada.

`balanza` y `facturas` están en la oficina, y a la oficina se entra por una sola puerta, la de `lector-oficina`.

[`identidades.csv`](identidades.csv) dice de quién es cada tarjeta y cada cuenta. «Desde» entra y «hasta» no. Un «hasta» vacío quiere decir que sigue vigente. Las tarjetas y las cuentas que no figuran no tienen dueño conocido.

Bajá los cuatro archivos a una misma carpeta.

## Qué hay que hacer

**1. Una misma forma.** Pasá los tres registros a una sola tabla. Guardá por lo menos la hora en UTC, la fuente, el equipo, el nombre que aparece (la tarjeta o la cuenta), la acción, el resultado y de qué archivo y línea salió. Entregá:

- por archivo, cuántas líneas tiene, cuántas son eventos, contando las señales, y cuántas quedaron rechazadas. El renglón de títulos de `ingresos.csv` no cuenta. Una línea que no se puede leer entera con el formato de su archivo va a rechazadas, con el motivo;
- qué líneas repiten otra anterior de su archivo, sin contar `llego`, y si son hechos nuevos o el mismo lote otra vez. Decí qué línea te hace decidir;
- qué guardás en `resultado` para los valores que la ficha no explica;
- la hora en UTC de la última apertura de `lector-oficina` y la de la línea rechazada.

**2. Quién está detrás.** Uní cada evento que no es una señal con su identidad. En la fuente `agente`, el actor es `pregonero`. Acá las líneas repetidas cuentan. Entregá:

- cuántos eventos son de cada identidad, cuántos son de la cuenta compartida y cuántos no tienen dueño conocido, y a cuánto suman;
- de quién fue cada apertura con la tarjeta `T-30`.

**3. ¿Entró a la oficina antes de entrar al equipo?** Tomá cada ingreso con éxito a `balanza` o a `facturas` y poné cada uno en un grupo:

- **con apertura:** en los 20 minutos anteriores, `lector-oficina` anotó por lo menos una apertura de la misma identidad. Los dos bordes entran;
- **sin apertura:** no hay ninguna, se sabe quién es, porque la cuenta es de una sola persona, y `lector-oficina` tiene la señal de todas las horas que tocan esos 20 minutos;
- **no se puede decidir:** cualquier otro caso.

Entregá:

- la lista, con el motivo de cada uno: la apertura que encontraste o lo que falta;
- **la regla con la que los repartiste,** en SQL, en Python o en pasos numerados. Tiene que servir para otra noche, con otros datos;
- qué habrías contestado sobre el ingreso de las 00:25:00 si hubieras mirado a las 00:50 UTC, y por qué;
- una explicación sin nada raro para un ingreso «sin apertura».

**4. Seis preguntas.** Contestá cada una con **se puede**, **se puede en parte** o **no se puede**. Agregá la respuesta, si la hay, con la línea o la cuenta que la sostiene. En las otras dos, decí qué parte falta y por qué. Todas hablan de las seis horas, salvo que digan otra cosa.

1. ¿Cuántas veces se abrió la cámara de frío, la de `lector-camara`?
2. ¿Qué tarjetas abrieron la oficina?
3. ¿Qué tarjetas abrieron el muelle, el de `lector-muelle`?
4. ¿Qué cuentas entraron a `balanza` entre la 01:00 y las 02:00 UTC?
5. ¿Quién le pidió a `pregonero` cada lectura de `reservas/minimos.txt`?
6. ¿`pregonero` cambió algún precio?

## Qué tenés que lograr

1. **No se perdió ninguna línea,** y las horas y los resultados dicen lo que decía el original (parte 1).
2. **Cada evento está con la identidad que valía a esa hora,** o aparte si no se puede saber (parte 2).
3. **Tu regla reparte bien los ingresos,** los de esta noche y los de otra (parte 3).
4. **Cada pregunta tiene la respuesta que los registros permiten,** ni más ni menos (parte 4).

## Qué entregás

Un solo texto con las cuatro partes. Si escribiste un programa, alcanza con pegar la regla de la parte 3.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede contar mal, dar por ocurrido algo que no está o decir que corrió algo que no corrió. No le creas sin mirar:

- **Si discute una cuenta,** pedile las líneas y contalas en el archivo.
- **Si discute un ingreso,** pedile los 20 minutos que miró, desde qué hora hasta cuál, y qué líneas de `lector-oficina` caen ahí.
- **Si dice que tu regla falla,** pedile el caso concreto y seguí tu regla con ese caso.
- **Si discute una pregunta,** buscá en la tabla de fuentes si alguien anota ese dato.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa requisitos, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las cuentas, los once ingresos con su motivo, una regla en SQL y en pasos, y casos nuevos para probar la tuya. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un caso concreto de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar.

## Si te trabás

- **Las cuentas no cierran.** Contá las líneas de cada archivo antes de leerlas y mirá qué hace tu programa con la que no entiende. Volvé a la [lectura 3 de la clase 2](../../clases/02-una-misma-forma/lectura-3.md).
- **Una apertura te da un día antes o después.** A las 21:00 de la lonja ya es el día siguiente en UTC.
- **Un evento te sale dos veces.** Dos períodos de `T-30` encajan con la misma hora, o no miraste las fechas. Volvé a la [lectura 1 de la clase 3](../../clases/03-quien-esta-detras/lectura-1.md).
- **No sabés si es «sin apertura» o «no se puede decidir».** Escribí desde qué hora hasta qué hora van los 20 minutos. ¿Hay señal en las dos puntas? Volvé a la [lectura 2 de la clase 1](../../clases/01-que-puede-contestar/lectura-2.md).
- **No te sale la regla en SQL.** Escribila en pasos numerados: vale igual. Para pasarla a SQL, mirá la [lectura 2 de la clase 4](../../clases/04-unir-por-tiempo/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la primera parte.

> **Fuente:** el caso y los registros son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
