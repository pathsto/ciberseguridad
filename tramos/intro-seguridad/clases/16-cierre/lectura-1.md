# ¿Cuándo está terminado?

## Seguir un hilo (10 min)

Esta clase cierra el tramo. Vas a volver sobre lo que más te costó, terminar tu modelo de amenazas y ensayar el oral. Son unas seis horas. Conviene repartirlas en seis sesiones, en días distintos:

| Sesión | Hasta dónde | Tiempo |
|---|---|---|
| 1 | La pregunta previa, el repaso y las tres lecturas con sus chequeos | 1 h 2 |
| 2 | Lo que más te costó | 49 min |
| 3 | El diagrama y las amenazas de tu proyecto | 1 h 17 |
| 4 | El árbol, los controles y el informe | 1 h 8 |
| 5 | El ensayo del oral y el error plantado | 1 h 10 |
| 6 | Los casos nuevos y la entrega | 31 min |

Si ya tenés terminado parte del proyecto, las sesiones 3 y 4 van a ser más cortas.

Completar la clase no aprueba el tramo. Aparte van los desafíos, la revisión del proyecto y el oral. Un desafío es un problema sin pasos ni pistas, que muestra si dominás una unidad (de tres a cinco clases seguidas). Hoy nadie puede aprobar todavía el tramo: hay un solo desafío publicado, sobre las clases 1 a 3, y falta publicar los de las otras unidades.

Un modelo de amenazas se puede agrandar siempre. Por eso «no se me ocurre nada más» no sirve para saber si está terminado. Tampoco sirve contar filas. En este tramo usamos otra regla: **está terminado cuando otra persona puede seguir cada respuesta hasta una constancia, y lo que no se sabe está escrito**. Terminado no quiere decir que estén todas las amenazas. Eso no lo puede prometer nadie.

**Ejemplo resuelto · caso ficticio.** Un edificio tiene un quincho. Los vecinos anotan su reserva en una página, con nombre y departamento, y el encargado la lee en su celular. Tomemos un pedazo del modelo y sigamos un hilo:

| Paso | Qué dice el modelo | Qué compruebo |
|---|---|---|
| Diagrama | F2: de la página al vecino. Fechas ocupadas, con nombre y departamento | Consta: la página muestra eso, sin cuenta |
| Amenaza | Fila 3, F2, Information disclosure: cualquiera ve qué noche no va a estar en su casa cada vecino | Habla de un dato que está en F2 |
| Árbol | Raíz: saber, sin permiso, qué noches queda vacío un departamento. Rama 1: leerlo en la página. Posible | La raíz dice el mismo daño que la fila |
| Control | La página muestra solo «ocupado» | Toca la rama 1 y la fila 3 |
| Prueba | Mirar la página sin cuenta: no aparece ningún nombre. Reservar una fecha de prueba: se puede | Una prueba de cada lado |
| Informe | «No consta quién más recibe la lista del encargado» | Lo que falta está dicho |

El hilo no se corta. Cada paso nombra al anterior.

### Cinco controles para cualquier modelo

1. **Del sistema al dibujo.** Cada flecha sale de una constancia. Cada constancia aparece en el dibujo o al lado, como pregunta.
2. **Del dibujo a las filas.** Cada fila tiene el código de un lugar y habla de un dato o de un servicio que está ahí. Si una amenaza no le hace daño a nada del diagrama, falta algo en el dibujo o la fila supone algo.
3. **De las filas al árbol.** La raíz es un daño que ya está en la lista. Los estados suben con las reglas de AND y OR.
4. **Del árbol a los controles.** Cada control dice qué fila u hoja cambia, y cómo se prueba de los dos lados.
5. **De todo al informe.** Dice qué se comprobó, qué contó alguien y nadie probó, qué no se sabe y qué no demuestra el trabajo.

**Completá una razón.** El modelo del quincho propone también «cambiar la cerradura de la terraza». Terminá esta frase en tu hoja: «Antes de discutir si es buena idea, pregunto qué fila u hoja cambia, porque…».

> **Fuentes:** la pregunta de fondo, «¿hicimos un trabajo lo bastante bueno?», es la cuarta del [Threat Modeling Manifesto](https://www.threatmodelingmanifesto.org/), en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Que el diagrama refleje el sistema y que las medidas se puedan probar está adaptado de [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), sección «Review and Validation», de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, síntesis, la regla para decir «terminado», los cinco controles y el caso, que son propios.
