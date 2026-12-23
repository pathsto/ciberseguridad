# Primero la pregunta, después el registro (8 min)

Un **registro** (*log*) es una lista de hechos que un programa anotó, uno por línea y con su hora. Lo primero que uno quiere hacer es buscar en él. Conviene frenar un minuto antes: si el registro no podía anotar lo que buscás, no encontrarlo no significa nada.

La guía del centro de ciberseguridad británico, el NCSC, arranca por ahí. Su primer paso no es elegir una herramienta, sino hacer una lista de preguntas («¿quién vio o descargó este documento?») y anotar al lado qué registro podría contestar cada una.

En este tramo, un lugar de donde salen registros se llama **fuente**. Cada línea que cuenta un hecho es un **evento**.

## Cuatro cosas que se miran antes de buscar

| Qué | Pregunta | Si falla |
| --- | --- | --- |
| **Campo** | ¿Qué dato de la línea contesta mi pregunta? | La fuente no anota eso, y buscar más no ayuda |
| **Equipos** | ¿Todos los equipos de la pregunta mandan registros? | De alguno no sabés nada |
| **Período** | ¿Desde cuándo y hasta cuándo hay líneas? | De esas horas no sabés nada |
| **Llegada** | ¿Ya llegó todo lo que tenía que llegar? | Lo que hoy falta puede aparecer mañana |

Para mirar los equipos hace falta algo que el registro no trae: **la lista de los que tendrían que mandar**. Un equipo que nunca mandó nada no aparece con un cero. No aparece.

## Tres respuestas posibles

- **Se puede:** una fuente anota ese dato, en todos los equipos y en todas las horas de la pregunta. La respuesta puede ser «no hubo eventos registrados».
- **Se puede en parte:** eso vale para algunos equipos, algunas horas o algunos de los que podrían haberlo hecho. Se dice **cuál es la parte**.
- **No se puede:** no hay datos para ninguna parte de la pregunta.

Cada una va con su motivo. «No se puede» también es un resultado: le dice a alguien qué registro hay que activar.

## Un caso resuelto

**Caso ficticio.** Un taller de cerámica tiene dos hornos, `horno-1` y `horno-2`. El programa que los maneja anota cada encendido:

```text
2026-03-03T14:05:20Z horno-1 encender cuenta=lucio programa=1040
```

El registro se activó el 3 de marzo a las 00:00. La `Z` del final quiere decir UTC, la hora de referencia. En la lista del taller figuran los dos hornos, pero `horno-2` nunca mandó una línea.

La pregunta es: **¿con qué cuentas se encendieron los hornos el 2 y el 3 de marzo?**

1. **Campo.** `cuenta`, en las líneas con `encender`. Está.
2. **Equipos.** La pregunta habla de los dos hornos. Hay registros de uno.
3. **Período.** El 2 de marzo el registro todavía no existía. El 3 está entero.
4. **Llegada.** Las líneas del 3 llegaron todas a los pocos segundos.

**Respuesta: se puede en parte.** Se sabe de `horno-1` el 3 de marzo: una vez, con la cuenta `lucio`. No se sabe nada de `horno-2`, ni del 2 de marzo.

Dos cosas que **no** conviene escribir:

- «El horno 2 no se usó.» Nadie lo anotó, que es distinto.
- «Lo encendió Lucio.» La línea dice qué cuenta se usó. Quién estaba sentado ahí es otro dato.

> **Fuente:** la idea de partir de las preguntas y el ejemplo del documento salen del paso A de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), del National Cyber Security Centre (Reino Unido), [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: síntesis en español, las cuatro cosas para mirar, las tres respuestas y el caso son propios.
