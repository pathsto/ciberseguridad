# Evaluación de Criptografía aplicada

Las piezas para comprobar por tu cuenta lo que aprendiste en las dieciséis clases del tramo. Ninguna pide un servicio pago ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 76 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Un programa corto protege algo, pasa sus pruebas y tiene más de una falla: la encontrás, escribís la prueba que falta y lo corregís. Seis preguntas por caso, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase, la prueba o la cuenta tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en tu computadora, con lo que instalaste en las clases.** Los casos A y A2 usan solo Python; B y B2, también la biblioteca `cryptography`. Los programas, las claves y los datos son inventados. Si no podés correr Python, los casos se siguen en papel: las salidas están en «Para comparar».

## Qué cubre y qué validás aparte

Cubre las clases 1 a 16.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** un canal de copias para una organización ficticia, con su diseño, su código, su tabla de pruebas y lo que no protege. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** leer un programa corto con más de una falla, decir qué promesa rompe cada una, escribir antes de corregir la prueba que tendría que fallar, elegir herramientas para un caso nuevo, predecir qué pasa con un nonce repetido o una clave expuesta y contestar preguntas de dos tramos anteriores. Son los casos de este kit. Te corregís vos: corrés cada prueba antes y después del arreglo, comparás con lo que escribiste y marcás la [lista](lista.md).
- **Los desafíos:** el tramo tiene cuatro. Están en el sitio y son optativos. No entran en la regla ni frenan nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **ocho criterios**, para que el resultado te diga qué repasar:

| Criterio | Prefijo | Clases |
|---|---|---|
| Elegir la herramienta y el azar | `vf-ele` | 1, 2, 8 y 11 |
| Hash y MAC | `vf-huy` | 1, 3, 4, 6 y 11 |
| Cifrado autenticado y nonces | `vf-cif` | 5 y 6 |
| Contraseñas y claves derivadas | `vf-con` | 7 y 8 |
| Acordar un secreto y cifrar con clave pública | `vf-acu` | 9 y 10 |
| Firmas y certificados | `vf-fir` | 11 y 12 |
| Manejo de claves y cambio de algoritmos | `vf-cla` | 8, 11, 13 y 14 |
| Probar y revisar un diseño | `vf-pru` | 1, 5, 11, 12, 15 y 16 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque un programa con fallas no avisa de qué clase es cada una:

1. Leer el programa y decir qué promesa rompe.
2. Escribir la prueba que tiene que fallar.
3. Corregir y comprobar.
4. Elegir herramientas y decir qué queda sin proteger.
5. Predecir qué pasa con una clave expuesta o un nonce repetido.
6. Usar ideas de dos tramos anteriores.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y otro. Si un criterio queda para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste, también tus pruebas y sus salidas. Anotá tu confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla vale solo con tu frase, tu prueba o tu cuenta copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que dice la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente. Si hacés solo lo esencial, no uses B y B2: pedile a tu asistente un caso nuevo y su variante sobre las clases 1, 5, 6, 7, 8, 9, 11 y 12, con los mismos seis criterios, o esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.

El examinador sirve para practicar más y para recibir repreguntas, pero no reemplaza la lista ni decide nada.

## Cuándo las dieciséis clases cuentan como aprobadas para vos

Cuando se cumplen las dos cosas a la vez:

- **Los seis criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden contar intentos ni bits, comprobar una cadena de certificados ni ordenar el cambio de un algoritmo. De eso, lo que enseñan las clases que te pide el tramo lo mira solo el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (81 %, los mismos que en Arquitectura), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué promete una herramienta, qué dice una salida o qué no alcanza a probar. No mide si podés encontrar una falla en un programa nuevo: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-ele-…`, `vf-huy-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Por ejemplo, 26 aciertos y 6 «No sé» llegan al total, y también 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, necesitás 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 8 y 14 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, entre el 29 % y el 50 % de las que te tocan, y en el tercero, entre el 49 % y el 75 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 1, 5, 6, 7, 8, 9, 11 y 12, y hay entre 6 y 9 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 46 % y el 67 % de las que te tocan, y en el tercero, entre el 70 % y el 89 %. Por eso conviene que esperes más de un día. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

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

- 38 afirmaciones verdaderas y 38 falsas, mitad y mitad en cada criterio.
- Las verdaderas y las falsas tienen un largo parecido. Ninguna depende de una palabra como «siempre» o «nunca», y hay verdaderas que dicen «prueba», «muestra» o «alcanza», y falsas que dicen «puede» o «no alcanza», para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Los programas son propios. Los corrimos en español y en inglés, antes y después del arreglo de «Para comparar», con Python 3.12 y `cryptography` 51.0.1, y las salidas que mostramos vienen de ahí. Lo que afirman sale de:

- Qué pasa si se repite un nonce en AES-GCM: [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), §5.1.1, y [NIST SP 800-38D](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-38d.pdf), apéndice A. Cómo se usan el nonce y los datos asociados: [cifrado autenticado en `cryptography`](https://cryptography.io/en/latest/hazmat/primitives/aead/).
- Por qué un hash rápido no sirve para contraseñas, qué hace el salt y los valores de scrypt: [OWASP, Password Storage](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html). La función y su límite de memoria: [`hashlib`](https://docs.python.org/es/3/library/hashlib.html). `compare_digest`: [`hmac`](https://docs.python.org/es/3/library/hmac.html).
- Una clave para un solo uso, y que de una clave derivada no se saque la maestra ni otra derivada: [NIST SP 800-57, parte 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), §§5.2 y 8.2.4. El texto que separa usos en HKDF: [RFC 5869](https://www.rfc-editor.org/rfc/rfc5869.html), §3.2.
- Qué no da HPKE sobre repeticiones: [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html), §9.7.3. El contexto de una firma: [ML-DSA en `cryptography`](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/mldsa/).

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
