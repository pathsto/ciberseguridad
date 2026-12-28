# Compararse con la respuesta (8 min)

En la práctica vas a tener algo que un incidente de verdad no tiene: una respuesta guardada. Sirve para una cosa, saber **cómo trabajaste**. Para eso no alcanza con contar aciertos.

## Cuatro lugares

Cada renglón de tu expediente va en uno:

| Lugar | Cuándo va ahí |
| --- | --- |
| **Encontrado** | Coincide, y podés señalar el renglón que lo muestra |
| **Se me escapó** | La respuesta lo tiene, estaba en lo que recibiste y no lo escribiste |
| **Afirmado sin evidencia** | Lo escribiste como un hecho y nada lo muestra. **Aunque hayas acertado** |
| **No se podía saber, y lo dije** | Con lo que había no se podía contestar, y escribiste qué haría falta |

El tercero pesa más que el segundo. A quien se le escapa algo, le falta un dato. Quien afirma sin evidencia le da a Marta un dato que puede no ser cierto, y con eso se decide.

## «No se sabe» también se sostiene

Hay dos «no se sabe» muy distintos:

- **«Busqué y no hay de dónde sacarlo.»** Dice qué miraste y qué haría falta.
- **«No lo busqué.»** No es un resultado: es una tarea pendiente.

Escritos igual, no se distinguen. Por eso va siempre con su motivo: «No se sabe por dónde entraron: el registro de accesos empieza a las 9:25, y a las 2:16 ya había rastros. Haría falta el registro de otro equipo».

El NIST avisa lo que pasa si esta parte se hace por arriba: se cree que el incidente es más chico de lo que es, y puede seguir en otro lado sin que nadie lo sepa.

## Un caso para clasificar

**Caso ficticio.** En un taller de escenografía, Ariel terminó su expediente y abrió la respuesta:

| Lo que escribió Ariel | Su evidencia | La respuesta |
| --- | --- | --- |
| Entraron con la cuenta `taller` | `auth.log`, el 4 a las 3:12Z | Con la cuenta `taller` |
| Copiaron los planos | «Tuvieron tiempo» | No se sabe qué copiaron |
| El presupuesto cambió el 4 | La copia del 4 a las 6:00 tiene el viejo, y la del 5 a las 6:00, el nuevo | Entre esas dos copias |
| No se sabe quién fue. La dirección sola no alcanza | `auth.log` | No se sabe |
| (nada) | | Dejaron una tarea programada |

**Decidí dónde va cada uno** antes de seguir leyendo la práctica. Hay uno que parece encontrado y no lo es del todo: mirá qué dicen las dos copias y qué escribió Ariel. Las respuestas están al final de la solución de la práctica.

## Qué hacer con el resultado

No busques un puntaje. Buscá **el paso que hubiera cambiado el resultado**: un comando que no corriste, una hora que no pasaste a UTC, una pregunta que cerraste antes de tiempo. Anotá uno solo. Es lo que vas a mirar la próxima vez, con otro número.

La respuesta tampoco es la única manera de hacerlo bien. Dice qué pasó y qué se podía saber. Si anotaste primero y cortaste después, o al revés, eso lo sostiene tu bitácora.

## Para llevarte

- Preguntale a cada paso qué sigue pasando, qué se pierde si espera y qué necesita ya hecho.
- Una decisión se juzga con lo que se sabía a esa hora. Lo que llega después se agrega; no reemplaza.
- Si no podés seguir leyendo solo tu bitácora, le falta algo.
- Acertar sin evidencia no es haberlo encontrado, y «no se sabe» va con lo que haría falta.

> **Fuente:** que hacer esta parte por arriba puede subestimar la magnitud y dejar que siga en otros equipos, de RS.AN-08 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. Los cuatro lugares y el taller de escenografía son propios.
