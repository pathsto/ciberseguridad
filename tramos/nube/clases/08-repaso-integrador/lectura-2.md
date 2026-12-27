# Un cambio no es una falla (8 min)

El comando encuentra diferencias. No sabe si están bien: puede que alguien haya pedido el cambio, que se haya aprobado y que lo viejo sea lo que quedó escrito. Volver todo atrás sin mirar corta trabajo que alguien necesitaba. Dar todo por bueno deja entrar cualquier cosa.

## Cuatro preguntas para un pedido

Ante cada diferencia, buscá el pedido escrito y hacele estas preguntas, en orden:

1. **¿Está aprobado?** «En estudio» no es un sí.
2. **¿Sigue vigente?** Si decía «hasta el 28 de febrero» y ya pasó, terminó.
3. **¿Dice exactamente esto?** Un pedido para leer `afiches/` no autoriza a leer la carpeta que la contiene.
4. **¿Rompe otra decisión?** Quien aprobó pudo no ver qué más tocaba.

| Respuestas | Qué hacés |
| --- | --- |
| Las tres primeras sí, y no rompe nada | **Se queda.** Actualizás lo decidido, para que la próxima comprobación no avise |
| Alguna de las tres primeras no | **Vuelve** a lo decidido. Si hace falta, se pide de nuevo |
| Las tres primeras sí, y rompe algo | Se arregla lo que rompe, y le avisás a quien aprobó |

Lo decidido se actualiza **solo** en el primer caso, o cuando alguien acepta por escrito un cambio nuevo. Cambiar la columna «esperado» para que el comando deje de avisar es borrar la decisión.

## Dos piezas que se juntan

La cuarta pregunta es la más difícil. Hay cambios que están bien mirados de a uno, y juntos abren algo.

Un ejemplo con dos barreras. En AWS, el **bloqueo general** de la cuenta (*Block Public Access*) tapa lo que una regla le abra al público. Pero no cambia esa regla: la deja escrita, sin efecto. La documentación lo avisa: si se saca el bloqueo, lo que tenía una regla pública vuelve a ser público.

Entonces puede pasar esto. Alguien dejó una regla abierta en una prueba, y el bloqueo la tapó: nadie notó nada. Meses después se pide apagar el bloqueo por otro motivo. Se prueba, y todo está cerrado. Se aprueba. En ese momento, la regla vieja empieza a valer.

Ninguna de las dos piezas alcanzaba sola. Por eso, además de mirar cada una, preguntá: **esto que voy a cambiar, ¿qué estaba tapando?** Y al arreglar, cerrá la regla que sobra. Si solo volvés a poner la tapa, el problema espera al próximo pedido.

Hay otras parejas parecidas. Una política que alcanza a todos los depósitos si el archivo tiene cierta etiqueta, y alguien que pone esa etiqueta. Una puede leer; la otra decide qué se lee.

Esta es una razón para comprobar el **resultado**, y no cada archivo por separado. La fila «¿a quién de afuera le llega este archivo?» junta todas las reglas, y cambia aunque cada pieza parezca bien.

## Un caso para completar

**Caso ficticio.** Una sala de ensayo tiene el rol `role/reservas`. Se decidió que lea solo la grilla de horarios. La comprobación muestra que también lee `sala-ejemplo-pagos`. Hay un pedido:

> **R-12.** Que `role/reservas` lea `sala-ejemplo-pagos/recibos/`, para mandar los recibos de marzo. Hasta el 31 de marzo de 2027. **Aprobado.**

Hoy es 12 de abril de 2027. Copiá y completá:

1. ¿Está aprobado? Sí, lo dice el pedido.
2. ¿Sigue vigente? …
3. ¿Dice exactamente esto? El pedido nombra `recibos/`, y el permiso alcanza a …
4. Entonces: ¿se queda o vuelve? ¿Se toca la columna «esperado»? …

El chequeo empieza por ahí.

> **Fuente:** que el bloqueo general no modifica las políticas ni las listas de acceso, y que al sacarlo lo público vuelve a serlo, del final de «Block public access settings» en [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), de Amazon Web Services, en inglés, solo enlazada y con palabras propias. Las cuatro preguntas y los casos son propios. La sala es inventada.
