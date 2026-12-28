# Evaluación de Introducción a la seguridad

Cinco piezas para comprobar lo aprendido en las 16 clases del tramo, sin profesor. Ninguna exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 127 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 60, 4 de cada criterio. Mide si reconocés una idea, no si la sabés usar. | El sitio, solo |
| [`casos.md`](casos.md) | Tres casos nuevos, cada uno con una variante para otro día. Cada caso mezcla clases distintas y trae ocho preguntas, una por criterio de la lista. En la quinta hay que elegir qué control aplica. En las tres últimas dibujás el sistema, buscás tres amenazas y defendés cuál va primero. Al final hay dos datos nuevos para comprobar lo que dijiste. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA (uno gratuito también sirve). Te toma un oral con casos nuevos o un ensayo de 30 minutos de la evaluación final, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un prompt para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

## Los criterios

El verdadero o falso tiene **un criterio por cada clase de la 1 a la 14, y uno más para revisar y cerrar un modelo**, para que el resultado diga qué repasar. Algunos preguntan también por una idea de otra clase:

| Criterio | Prefijo | Clases |
|---|---|---|
| Activos, propiedades y permisos de la tarea | `vf-cia` | 1 |
| Motivo, oportunidad y evidencia | `vf-adv` | 2 |
| Riesgo, respuestas y recuperación | `vf-rie` | 1 y 3 |
| Autorización y alcance | `vf-ley` | 4 |
| Contraseñas, factores y recuperación de cuentas | `vf-aut` | 1 y 5 |
| Qué ve cada observador y qué cubre TLS | `vf-red` | 6 |
| Permisos, consultas y salida en la web | `vf-web` | 7 |
| Pedidos engañosos y cómo comprobarlos | `vf-ing` | 8 |
| Malware, ransomware y recuperación | `vf-mal` | 9 |
| Diagrama y límites de confianza | `vf-dia` | 10 |
| Amenazas con STRIDE | `vf-str` | 11 |
| Árboles de ataque y prioridad | `vf-arb` | 12 |
| Agentes, texto ajeno y permisos | `vf-age` | 13 |
| Capas y privilegio mínimo | `vf-cap` | 14 |
| Roles, revisión y cierre de un modelo | `vf-rev` | 11, 12, 14, 15 y 16 |

La lista y los casos usan **ocho criterios**, todos **esenciales**. Los cuatro primeros siguen a las clases 1 a 4. El quinto junta las clases 5 a 8 y la 13, porque en un caso nuevo lo difícil es elegir cuál de sus controles aplica. Los tres últimos son los de la evaluación final del tramo, y juntan las clases 9 a 14:

1. Qué se protege.
2. Quién pudo y qué consta.
3. Riesgo y qué hacer.
4. Dentro del permiso.
5. El control que corresponde.
6. El sistema en un diagrama.
7. Tres amenazas.
8. Cuál primero y con qué capas.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y el siguiente. Si un criterio sale marcado para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar», parando a escribir donde lo pide, y marcá la [lista](lista.md). Una casilla cuenta solo con la frase tuya copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

**Cuánto lleva (estimado, todavía sin medir).** El examen, entre 30 y 40 minutos sin apuro, y unos 10 más para leer las explicaciones. Un caso por escrito, entre dos horas y dos horas y media con la lista. Podés partirlo después de la pregunta 5.

El examinador sirve para practicar más y para que te repregunten, pero no reemplaza a la lista ni decide nada.

Con aprobar un caso y su variante alcanza para la regla de abajo. Si vas a hacer un solo par, elegí el C: es el más parecido a lo que pide la evaluación final.

## Cuándo el tramo cuenta como aprobado para vos

El tramo cuenta como aprobado para vos cuando se cumplen las dos cosas:

- **Los ocho criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (49 puntos o más de 60, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: la lista junta varias clases en los criterios 5, 7 y 8, y cada par de casos pide solo algunos de sus controles. Lo que asegura cada clase por separado es su mínimo en el examen.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

El umbral de 49 puntos sobre 60 (casi el 82 % de los puntos, cerca del piloto de 16 sobre 20) y el mínimo de 2 por criterio son decisiones de diseño de Paths To, no umbrales que la investigación haya fijado. Se van a ajustar cuando haya datos de quienes cursen.

**Si ya habías hecho la evaluación cuando cubría las clases 1 a 7.** Tus intentos guardados siguen ahí. Si el examen que aprobaste no tenía afirmaciones de las clases 8 a 16, hacé uno nuevo: ese no alcanza para esta regla. Los casos A y B y sus variantes son los mismos, con tres preguntas más al final. Para esos tres criterios hace falta un intento nuevo.

## Qué validás aparte

**Nadie más tiene que aprobarte.** La regla de arriba dice si ya podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** el modelo de amenazas de un sistema cotidiano que elegís vos, publicado con su informe de verificación. Validalo con el prompt de [`validar-proyecto.md`](validar-proyecto.md), que le pegás a tu asistente, o con la lista corta de esa misma página. Después decidís vos si está. No entra en la regla de arriba.
- **La evaluación final:** 30 minutos sin ayuda con un sistema que no viste. Dibujás su diagrama, encontrás tres amenazas y defendés cuál atenderías primero. Son las preguntas 6 a 8 de los casos. Las hacés con reloj, en voz alta o por escrito, y te corregís con la [lista](lista.md). Si querés que te repregunten, usá el [examinador](examinador.md).
- **Los desafíos:** problemas sin pasos ni pistas, para practicar. Hoy hay uno, [Auditar el servidor de un taller](../desafios/01-auditar-taller/consigna.md), sobre las clases 1 a 3. También los validás vos. No frenan «aprobado para vos» ni lo que sigue. Mi avance, en el sitio, muestra si marcaste que pasaste sus pruebas, pero no lo pide para dar el tramo por aprobado.

**Cordel Azul no cuenta como tu proyecto.** Es el sistema preparado de la clase 16 y sirve para practicar, pero su referencia está publicada completa. Tampoco cuentan los casos de este kit, por lo mismo. Si no tenés un sistema propio, elegí otro: uno ficticio que inventes vos, o uno descartable, que hayas armado para practicar y puedas borrar.

## El examen de verdadero o falso

**Qué mide.** Si reconocés una propiedad afectada, un permiso que no alcanza, una categoría de STRIDE, un camino cortado o lo que cubre un control cuando lo ves en un caso corto. No mide si sabés defender una decisión en un caso nuevo: para eso están los casos y la lista. Por eso no alcanza solo para aprobar.

**Cómo es un intento.**

- Se sortean 60 afirmaciones del banco: 4 de cada uno de los 15 criterios, en orden mezclado. El criterio sale del id: `vf-cia-01` es del criterio `vf-cia`.
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **49 puntos o más de 60** y **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos se marca para repasar y el intento no aprueba, aunque el total alcance.
- Los 49 son puntos, no aciertos: cada error resta uno. Algunos ejemplos que llegan al total: 49 aciertos y 11 «No sé»; 51 aciertos, 2 errores y 7 «No sé». Si contestás las 60, hacen falta 55 aciertos: con 54 aciertos y 6 errores sumás 48 y no aprobás. En cada criterio, los 2 puntos se cumplen con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé». Son 15 mínimos a la vez: dos errores en el mismo criterio ya lo dejan para repasar.
- Al cerrar el intento se muestran el puntaje por criterio y cada afirmación con su respuesta y su explicación. Las explicaciones nombran la clase para repasar.
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 7 y 12 afirmaciones y se sortean 4, así que en el segundo intento ya viste resueltas, en promedio, entre el 33 % y el 57 % de las que te tocan, y en el tercero, entre el 56 % y el 82 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 1 a 14, y hay entre 6 y 10 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 42 % y el 67 % de las que te tocan, y en el tercero, entre el 65 % y el 89 %. Por eso conviene que esperes más de un día. Si intentás enseguida, aprobás recordando lo que viste y no sabiendo. Esperar un día, además, es espaciar la práctica.

**Por qué no se aprueba adivinando.** Con +1 y −1, adivinar en una afirmación de verdadero o falso suma 0 en promedio, y «No sé» suma 0 siempre. Probabilidad de aprobar, con los 49 puntos y los quince mínimos, según cuántas afirmaciones de las 60 sabés de verdad:

| Sabés | Adivinando el resto | Con «No sé» en el resto |
|---|---|---|
| 0 | menos de 1 en mil millones | 0 |
| 40 | 1,3 % | 0 |
| 44 | 6,7 % | 0 |
| 46 | 13,8 % | 0 |
| 48 | 26,0 % | 0 |
| 49 | 34,2 % | 75,4 % |
| 52 | 64,4 % | 90,9 % |
| 55 | 88,0 % | 98,3 % |

La cuenta es exacta y supone dos cosas: que lo que no sabés está repartido al azar entre los criterios, y que cada adivinanza acierta la mitad de las veces. Si lo que no sabés se junta en un criterio, aprobar es más difícil.

**Cuándo decir «No sé».** Si contestarías al azar, decí «No sé»: si sabés 49 o más, tenés más chance de aprobar que adivinando. Si sabés menos, así no vas a aprobar, y adivinar te salva pocas veces: una de cada siete si sabés 46. Es mejor repasar lo que marque el resultado. Si tenés una razón para elegir una respuesta, aunque tengas dudas, contestá: mientras aciertes más de la mitad de esas veces, en promedio suma.

**Cómo está escrito el banco.**

- 65 afirmaciones verdaderas y 62 falsas; 8 por criterio (7 en `vf-ley`, 10 en `vf-rie` y `vf-aut`, y 12 en `vf-rev`), con verdaderas y falsas en cada uno.
- Cada una se apoya en un caso corto o en una frase de las clases. Ninguna depende de una palabra como «siempre» o «nunca» para ser falsa. Para que no se respondan por la forma, hay verdaderas que dicen «alcanza» o «demuestra» y falsas que niegan o matizan, y algunas de las que repiten una definición de la clase cambian un término y son falsas. También hay falsas por exceso de prudencia y verdaderas que afirman algo sin vueltas.
- El banco no usa las situaciones de [`casos.md`](casos.md), para que los casos no se respondan de memoria. Las ideas sí se repiten, porque son las de las clases.
- Las explicaciones dicen por qué y qué clase repasar. Algunas ayudan con otra afirmación del mismo criterio: es otra razón para esperar un día.
- Todo sale de las clases del tramo y de sus fuentes. Los casos son ficticios, como los de las clases.

## Fuentes

- Puntaje con descuento por error y la opción de no responder en exámenes de verdadero o falso: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904); Lesage, Valcke y Sabbe (2013), [Scoring methods for multiple choice assessment in higher education](https://doi.org/10.1016/j.stueduc.2013.07.001); Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x). Frary advierte que con conocimiento parcial suele convenir contestar, y dice que este puntaje se considera poco adecuado para la mayoría de los exámenes de clase. Acá se usa igual, por decisión de diseño, porque importa separar «no sé» de «creo que sí» y porque se puede repetir.
- Rúbrica analítica, niveles y devolución por criterio: ver «De dónde sale» en la [lista](lista.md). Las rúbricas ayudan a evaluar con más consistencia si tienen ejemplos y criterios claros: Jonsson y Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Recuperar de memoria y espaciar los intentos (por eso la variante va otro día): Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Es buena base para practicar, no prueba de que se transfiera a casos lejanos.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://doi.org/10.1007/s10648-019-09510-3), encontraron que corregirse entre pares ayuda, en promedio, frente a no evaluar, y no encontraron una diferencia significativa frente a la autoevaluación. Una lista propia puede dar falsa seguridad; por eso se pide evidencia y se compara con la confianza anotada.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). Sintetiza programas con acompañamiento; no prueba el umbral concreto ni el autoestudio solo.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda; uno con límites lo atenuó en ese estudio: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
- Comprobar sin ayuda lo que se practicó con ayuda: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 6.
