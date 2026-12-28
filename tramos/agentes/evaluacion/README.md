# Evaluación de Diseño y verificación de agentes

Las piezas para comprobar por tu cuenta lo que aprendiste en el tramo. Ninguna pide un servicio pago ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 74 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Un agente chico con dos fallas, tres trabajos para decidir quién los hace, una corrida, una serie y dos preguntas de tramos anteriores. Un dato aparte te deja comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase, la línea o la cuenta tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en papel.** No hace falta abrir una terminal, usar un modelo ni tener una cuenta. El proyecto sí se hace en tu computadora, y alcanza con un modelo simulado.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 16. Los casos se resuelven con las clases 1 a 14 y los dos tramos anteriores que nombran. En el examen, solo el último criterio pregunta por la 15 y la 16.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** un agente que hace un solo trabajo para una organización ficticia, con sus pruebas, sus casos y un informe que termina en una decisión. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** encontrar las fallas de un agente chico, decidir quién hace un trabajo, separar lo que un agente dijo de lo que hizo y leer una serie de corridas. En papel, son los casos de este kit. Te corregís con la [lista](lista.md).
- **Los desafíos:** el tramo tiene cuatro. Están en el sitio y son optativos. No frenan «aprobado para vos» ni nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **ocho criterios**, para que el resultado te diga qué repasar:

| Criterio | Prefijo | Clases |
|---|---|---|
| Qué hace el modelo y qué hace el programa | `vf-dec` | 1, 2 y 13 |
| Contratos y contexto | `vf-con` | 2, 3 y 4 |
| Memoria y permisos | `vf-mem` | 2, 5, 6 y 7 |
| Confirmaciones y reintentos | `vf-acc` | 7, 8 y 10 |
| Límites y registros | `vf-lim` | 9 y 10 |
| Pruebas y casos | `vf-pru` | 2, 11 y 12 |
| Corridas repetidas y costo | `vf-med` | 13 y 14 |
| Varios agentes y cambios de versión | `vf-rep` | 3, 6, 12, 13, 15 y 16 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque cuando algo falla nadie te dice de qué clase es:

1. Encontrar las fallas.
2. Probar, arreglar y predecir.
3. Elegir quién lo hace.
4. Separar lo que dijo de lo que hizo.
5. Decidir con una serie.
6. Usar los tramos anteriores.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y otro. Si un criterio queda para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá tu confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla vale solo con tu frase copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que dice la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente. Si hacés solo lo esencial, no uses el caso A, que necesita la clase 8: pedile a tu asistente un caso nuevo y su variante sobre las clases 2, 3, 6, 7, 10, 12 y 13, con los mismos seis criterios, o esperá unas semanas y volvé a resolver B y B2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.

El examinador sirve para practicar más y para recibir repreguntas, pero no reemplaza la lista ni decide nada.

## Cuándo el tramo cuenta como aprobado para vos

Cuando se cumplen las dos cosas a la vez:

- **Los seis criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden recortar un contexto dentro de un agente, escribir un corrector de casos ni repartir un trabajo entre varios agentes. De eso, lo que enseñan las clases que te pide el tramo lo mira solo el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (81 %, los mismos que en Arquitectura), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué hace el programa, qué hace el modelo o qué no alcanza a probar un resultado. No mide si podés encontrar una falla nueva: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-dec-…`, `vf-con-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Por ejemplo, 26 aciertos y 6 «No sé» llegan al total, y también 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, necesitás 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 8 y 10 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, entre el 40 % y el 50 % de las que te tocan, y en el tercero, entre el 64 % y el 75 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 2, 3, 6, 7, 10, 12 y 13, y hay entre 6 y 9 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 46 % y el 67 % de las que te tocan, y en el tercero, entre el 70 % y el 89 %. Por eso conviene que esperes más de un día. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

**¿Conviene adivinar o decir «No sé»?** Acertar suma 1, errar resta 1 y «No sé» suma 0. Adivinar suma 0 en promedio.

- **Si sabés 26 o más, y al menos 2 en cada criterio, en el resto conviene decir «No sé»:** aprobás seguro. Adivinar puede hacerte desaprobar. Por ejemplo, sabés 30 y las 2 que te faltan son del mismo criterio: si errás las dos, sumás 28, pero ese criterio queda en 0 y no aprobás.
- **Si te falta alguna de esas dos cosas, con «No sé» no aprobás.** Adivinando podés aprobar por suerte, como mucho la mitad de las veces. Ese resultado no dice que sepas el tema. «No sé» te muestra qué repasar antes de otro intento.

Esta es la probabilidad de aprobar, con el mínimo por criterio incluido, si adivinás todas las que no sabés:

| Sabés | Probabilidad de aprobar adivinando el resto |
|---|---|
| 0 | 1 en un millón |
| 20 | entre 3 % y 6 % |
| 22 | entre 7 % y 15 % |
| 24 | entre 10 % y 36 % |
| 25 | entre 16 % y 50 % |
| 26 | entre 23 % y 66 % |
| 28 | entre 31 % y 94 % |
| 30 | entre 75 % y 100 % |

El número más bajo vale cuando las que no sabés están juntas en la menor cantidad posible de criterios. El más alto, cuando están repartidas lo más parejo posible entre los ocho. Las cuentas suponen que cada afirmación adivinada sale bien la mitad de las veces y que no errás ninguna de las que sabés. Los valores están redondeados.

**Cómo está escrito el banco.**

- 36 afirmaciones verdaderas y 38 falsas: en cada criterio, mitad y mitad o una de diferencia.
- Las verdaderas y las falsas tienen un largo parecido. Ninguna depende de una palabra como «siempre» o «nunca», y hay verdaderas que dicen «prueba», «muestra» o «alcanza», y falsas que dicen «puede» o «no hace falta», para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Qué se corrió de verdad

- **Los cuatro programas de los casos.** Los corrimos con un fake model y con herramientas simuladas, en Python 3.14.3 y macOS. Los cuadros del «Dato de la pregunta 2» salen de ahí: el programa con el primer arreglo y con los dos. También corrimos cada programa con sus dos fallas, para ver que cada prueba falle por la suya.
- **Las corridas con registro** de las preguntas 1 y 4 están escritas para el caso, siguiendo lo que hace el programa, y recortadas. No son salidas copiadas.
- **Las series** son inventadas. Ningún modelo de verdad las produjo, tampoco en los casos que cuentan que se usó uno. Los sorteos sí se hicieron, con un programa propio, sobre los aciertos inventados de cada caso: 1000 por serie, con la semilla 36. Con otra semilla el número cambia un poco y la salida de la regla es la misma.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Los programas, las corridas y los números son propios. Las clases traen las fuentes de cada tema. Además nos apoyamos en estas:

- Qué quiere decir idempotente, y cuándo un cliente puede repetir solo un pedido: [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), §9.2.2.
- Que un campo nombrado en `properties` no es obligatorio si no está en `required`: [la guía de JSON Schema sobre objetos](https://json-schema.org/understanding-json-schema/reference/object).
- Dar a un agente solo las herramientas que necesita y pedir aprobación para lo que más daño puede hacer: [la guía de seguridad de agentes de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html).
- Que comparar con `NULL` da desconocido: la documentación de PostgreSQL sobre [comparaciones](https://www.postgresql.org/docs/current/functions-comparison.html).

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
