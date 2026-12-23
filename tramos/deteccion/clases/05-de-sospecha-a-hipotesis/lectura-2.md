# Aparece, no aparece o no se puede ver (8 min)

Una búsqueda termina de una de tres maneras. Las dos últimas dan **cero filas** y quieren decir cosas muy distintas.

| Respuesta | Cuándo se puede escribir |
| --- | --- |
| **Aparece** | Hay al menos una fila como la que dijiste que se vería |
| **No aparece** | No hay ninguna, y la fuente anota esa acción y estuvo completa en todos los equipos y en todo el plazo. Si falta un rato, vale solo para el resto, y se dice |
| **No se puede ver** | Ninguna fuente anota esa acción |

## Dos preguntas antes de creerle al cero

**1. ¿La fuente anota esa acción?** Un registro de cambios no anota lecturas. Que no haya ninguna lectura ahí no dice nada: tampoco la habría si todo el mundo leyera todo el día. Se contesta con la **ficha de la fuente**, que dice qué guarda y qué no.

**2. ¿La fuente estuvo funcionando?** En este tramo, cada fuente de cada equipo manda una **señal** por hora, aunque no pase nada. Se guarda como una fila más, con `accion` «señal». Si están todas, hubo registro. Si falta alguna, de ese rato no hay datos.

Contarlas es una cuenta corta. Con dos equipos y un plazo de tres días tendría que haber 2 × 3 × 24 = 144. Si contás 144, la fuente está completa. Si contás 139, faltan cinco horas, y hay que buscar cuáles.

Tiene un límite. La señal dice que la fuente andaba **a esa hora**. Una falla de diez minutos entre dos señales no se nota.

## Si falta una parte

La respuesta se parte en dos: «no aparece» donde hay registro, y «no se puede saber» en el hueco. Las dos van con sus fechas. Lo que no va es estirar el «no aparece» por encima del hueco, ni tirar todo lo demás porque falta un rato. En la ficha de la práctica eso se escribe `no aparece`, con el rato que falta en `huecos`. «No se puede ver» queda para cuando ninguna fuente anota la acción.

Un hueco importa si es **de la fuente, del equipo y del plazo** que estás buscando. El de otra fuente no cambia tu respuesta.

## ¿Y si la que falla es la consulta?

Cero filas también es lo que da una consulta mal escrita: `'nadai'` en lugar de `'nadia'`, o un equipo que no existe. No avisa ningún error.

Se descarta con una **prueba de control**: hacer que la misma consulta encuentre algo que sabés que está. Por ejemplo, correrla con un plazo más largo, que incluya un ingreso conocido de esa cuenta. Si lo trae, sabe reconocerlo. Si no, lo que hay que arreglar es la consulta.

## Para completar

**Caso ficticio.** El club de astronomía busca si la cuenta de Omar, que dejó el club, movió el telescopio entre el 3 y el 9 de agosto. La consulta da cero filas. La ficha de `control` dice que anota cada movimiento. De las 168 señales de esa semana están las 168.

Falta la prueba de control. Omar usó el telescopio por última vez el 20 de julio. Escribí qué cambiarías en la consulta para hacerla y qué tendría que salir.

Después completá la respuesta: «No aparece ningún movimiento de la cuenta `omar` en el registro `control` de `cupula`, entre … y …, con … señales de …». La respuesta está al final de la solución de la práctica.

## La regla

**Todo «no aparece» dice dónde y entre qué fechas se buscó.** Sin eso, quien lo lee entiende «no pasó», y es otra frase.

> **Fuente:** el caso, la tabla y la regla son propios. La idea de vigilar que un registro siga llegando está en el paso D de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis y ejemplo propio.
