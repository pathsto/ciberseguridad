# Un cambio llega más lejos que la pieza que cambió

## Lo que se daba por cierto

Todo trabajo hecho se apoya en cosas que se dieron por ciertas. El plan supone que el proveedor falla poco. Una regla supone que un número viene en kilómetros. Una prueba supone que quien entra es un socio. Mientras son ciertas, nadie las nota.

Un **supuesto** es eso: algo que tiene que ser cierto para que el trabajo sirva, y que no se comprobó cada vez. Cuando llega una noticia, la primera pregunta no es «qué programa toco». Es **«qué dejó de ser cierto, y qué se apoyaba en eso»**.

La guía SP 800-128 del NIST, el instituto de normas técnicas de Estados Unidos, lo pide para cualquier cambio: entenderlo, ver qué les hace a las defensas que ya hay y recién después decidir. También dice algo útil para una noticia como la tuya: un cambio que nadie planeó se analiza igual, apenas se puede.

## Dónde están escritos

| Dónde | Ejemplo | Cómo se encuentra |
| --- | --- | --- |
| En un papel, dicho como supuesto | «Suponemos que falla dos veces por año» | Se relee la lista |
| En un papel, sin decirlo | «Responde: Marta» supone que Marta sigue ahí | Se busca cada nombre, fecha y cantidad |
| En el programa | `if viento > 40` supone una unidad | Se lee la comparación y se pregunta de dónde sale cada dato |
| En una prueba | La prueba entra con la cuenta de un socio | Se mira con qué cuenta y con qué datos corre |

Los dos últimos son los que más se escapan, porque ningún documento los nombra.

## Un caso resuelto

Caso ficticio. Una escuela de remo suspende las clases cuando hay mucho viento. Cada mañana, un programa le pregunta el viento a un servicio del tiempo y aplica esta regla: `if viento > 40: suspender()`. Hoy el servicio avisa: «Desde el lunes mandamos el viento en metros por segundo».

1. **¿Qué cambió?** La unidad. El dato se llama igual y sigue siendo un número.
2. **¿Qué se apoyaba en eso?** El `40`. Estaba pensado en kilómetros por hora, y en ningún lado lo dice.
3. **¿Qué pasa si nadie hace nada?** Un viento de 54 km/h llega como 15. No pasa de 40: hay clase. No aparece ningún error, porque para el programa es un día tranquilo.
4. **¿Qué no cambió, y cómo lo sé?** El aviso a las familias: recibe «hay clase» o «no hay clase», y nunca ve el viento. Lo muestra el código, no la impresión de que «eso no tiene nada que ver».

| Supuesto | Dónde estaba | Estado |
| --- | --- | --- |
| El viento viene en km/h | `clima.py`: `viento > 40`, sin unidad | cayó |
| El servicio contesta antes de las 7 | El plan, fila 2 | sigue: la noticia no habla del horario |
| Las familias leen el aviso a tiempo | El plan, fila 5 | sigue: el aviso no cambia |

Las filas que siguen también valen. Dicen que se miró, y por qué no hay que tocar nada ahí.

## Ni empezar de cero ni hacer como si nada

Hay dos salidas cómodas. Una es rehacer todo: gasta las horas y borra decisiones que seguían bien. La otra es arreglar lo que se rompió a la vista: si el programa se cortara con un error, se corrige el error y listo. La escuela de remo muestra el problema de la segunda: **lo peor que le pasó no da ningún error**.

En el medio está este trabajo: recorrer lo hecho, marcar qué cayó y dónde, y tocar solo eso.

> **Fuente:** analizar qué efecto tiene un cambio sobre los controles que ya existen, hacerlo antes de cambiar y también con los cambios no planeados, adaptado de las secciones 2.3.9, 3.3.2 y 3.3.3 de [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf), *Guide for Security-Focused Configuration Management of Information Systems*. Resumen y traducción propios. La tabla y el caso son propios.
