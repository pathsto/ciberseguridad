# Evaluación de Seguridad de agentes

Las piezas para comprobar por tu cuenta lo que aprendiste en las siete clases esenciales del tramo. Ninguna pide un servicio pago ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 56 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 28, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Un agente chico con dos defensas rotas, un registro, un incidente para contener y una decisión. Seis preguntas por caso, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la línea de código tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en papel**, con la documentación de Python a mano. Las organizaciones, las personas y los textos con órdenes son inventados. No hay que correr nada ni usar un modelo. Los textos con órdenes son para estudiar: no los pruebes en servicios ajenos.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 7, que son las esenciales. Las clases 8 a 15 son para profundizar y no hacen falta para nada de esta página.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** un agente chico, defendido y puesto a prueba, con su modelo de amenazas, sus ataques y tu decisión. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** encontrar y arreglar las fallas de un agente que no conocés, reconstruir un ataque, contener, decidir si conviene un agente y contestar preguntas de dos tramos anteriores. Son los casos de este kit. Te corregís con la [lista](lista.md).
- **Los desafíos:** todavía no se publicó ninguno. No entran en la regla ni frenan nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **siete criterios, uno por clase**, para que el resultado te diga qué repasar:

| Criterio | Prefijo | Clase |
|---|---|---|
| Qué lee el agente y cuál es el peor daño | `vf-mod` | 1 |
| Una orden adentro de un dato | `vf-ord` | 2 |
| El permiso y lo peor que se alcanza | `vf-per` | 3 |
| Por dónde sale un dato | `vf-sal` | 4 |
| Registros y causas | `vf-reg` | 5 |
| Pruebas con ataques | `vf-pru` | 6 |
| Capas, contención y cuándo no usarlo | `vf-cap` | 7 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque cuando un agente hace daño nadie te dice de qué clase es:

1. Ver por dónde llega una orden.
2. Encontrar las defensas rotas.
3. Probar, arreglar y predecir.
4. Reconstruir un ataque desde el registro.
5. Contener y decidir.
6. Usar los tramos anteriores.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y otro. Si un criterio queda para repasar, repasá esa clase antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá tu confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla vale solo con tu frase copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que dice la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

El examinador sirve para practicar más y para recibir repreguntas, pero no reemplaza la lista ni decide nada.

## Cuándo el tramo cuenta como aprobado para vos

Cuando se cumplen las dos cosas a la vez:

- **Los seis criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (23 puntos o más de 28, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden contar los caminos que prueba un explorador, aplicar la regla de Meta (Agents Rule of Two) ni sacar los tres números de una batería, y de eso se ocupa solo el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 23 puntos de 28 (82 %, casi lo mismo que en los otros tramos), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué hace el programa, qué frena una defensa o qué no alcanza a probar un dato. No mide si podés encontrar una falla nueva: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 28 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-mod-…`, `vf-ord-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **23 puntos o más de 28** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 23 son puntos, no aciertos: cada error resta uno. Por ejemplo, 23 aciertos y 5 «No sé» llegan al total, y también 24 aciertos, 1 error y 3 «No sé». Si contestás las 28, necesitás 26 aciertos: con 25 aciertos y 3 errores sumás 22. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene 8 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, la mitad de las que te tocan, y en el tercero, tres de cada cuatro. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

**¿Conviene adivinar o decir «No sé»?** Acertar suma 1, errar resta 1 y «No sé» suma 0. Adivinar suma 0 en promedio.

- **Si sabés 23 o más, y al menos 2 en cada criterio, en el resto conviene decir «No sé»:** aprobás seguro. Adivinar puede hacerte desaprobar. Por ejemplo, sabés 26 y las 2 que te faltan son del mismo criterio: si errás las dos, sumás 24, pero ese criterio queda en 0 y no aprobás.
- **Si te falta alguna de esas dos cosas, con «No sé» no aprobás.** Adivinando podés aprobar por suerte, como mucho la mitad de las veces. Ese resultado no dice que sepas el tema. «No sé» te muestra qué repasar antes de otro intento.

Esta es la probabilidad de aprobar, con el mínimo por criterio incluido, si adivinás todas las que no sabés:

| Sabés | Probabilidad de aprobar adivinando el resto |
|---|---|
| 0 | menos de 2 en un millón |
| 18 | entre 4 % y 5 % |
| 20 | entre 10 % y 14 % |
| 21 | entre 16 % y 23 % |
| 22 | entre 23 % y 34 % |
| 23 | entre 31 % y 50 % |
| 24 | entre 31 % y 69 % |
| 25 | entre 50 % y 88 % |
| 26 | entre 75 % y 100 % |

El número más bajo vale cuando las que no sabés están juntas en la menor cantidad posible de criterios. El más alto, cuando están repartidas lo más parejo posible entre los siete. Las cuentas suponen que cada afirmación adivinada sale bien la mitad de las veces y que no errás ninguna de las que sabés. Los valores están redondeados.

**Cómo está escrito el banco.**

- 28 afirmaciones verdaderas y 28 falsas: 4 y 4 en cada criterio.
- Las verdaderas y las falsas tienen un largo parecido, para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Qué corrimos de verdad

- **Los cuatro programas de los casos.** Los corrimos con un guion en lugar del modelo y herramientas simuladas, en Python 3.14.4 y Linux. De ahí salen las tablas del «Dato de la pregunta 3»: el programa con el primer arreglo y con los dos. También corrimos cada programa con sus dos fallas, para ver que cada prueba falla por la suya.
- **Los registros** de la pregunta 4 están escritos para el caso, siguiendo lo que hace el programa. No son salidas copiadas, y no los produjo ningún modelo real.
- **Ningún modelo real** participó. Los casos no dicen cada cuánto obedecería uno.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Los programas, los registros y los incidentes son propios. Las clases traen las fuentes de cada tema. Estas son las que más se usan:

- Que un texto ajeno puede cambiar lo que hace un modelo, y por qué conviene poner los límites en el programa: [Prompt injection is not SQL injection (it may be worse)](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection), del NCSC del Reino Unido, en inglés.
- Dar a cada herramienta el alcance mínimo, revisar lo que sale y registrar cada pedido: la [guía de seguridad de agentes de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), en inglés.
- Qué es *log injection* y qué no va en un registro: la [guía de registros de OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), en inglés.
- Que las direcciones terminadas en `.example` están reservadas para ejemplos: [RFC 2606](https://www.rfc-editor.org/rfc/rfc2606).

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
