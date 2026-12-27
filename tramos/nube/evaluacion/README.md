# Evaluación de Seguridad en la nube y contenedores

Las piezas para comprobar por tu cuenta lo que aprendiste en las ocho clases esenciales del tramo. Ninguna pide un servicio pago, una cuenta de nube ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 64 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. La nube de una organización: decidir pedidos de acceso, encontrar lo que cambió, revisar un contenedor, leer el registro y separar lo que le toca al proveedor. Seis preguntas por caso, y los resultados para comprobar lo que anticipaste. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o el dato tuyo que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**Los casos se hacen en papel**, sin abrir una terminal. Las organizaciones, las personas, las políticas y los registros son inventados. La parte en tu computadora usa el laboratorio de la clase 8, que arma una nube en archivos y no se conecta a ningún proveedor.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 8, que son las esenciales. Las clases 9 a 14 son para profundizar y no hacen falta para nada de esta página.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** la nube de una organización ficticia en archivos, con sus políticas, su evaluador y sus pruebas. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** tiene dos partes. En papel, los casos de este kit; te corregís con la [lista](lista.md). En tu computadora, una nube nueva que arma el programa de la clase 8; te corrige ese programa. Los pasos están en [`casos.md`](casos.md), en «Una vez, con las manos».
- **Los desafíos:** todavía no se publicó ninguno. No entran en la regla ni frenan nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **ocho criterios, uno por clase**, para que el resultado te diga qué repasar:

| Criterio | Clase |
|---|---|
| Qué cuida cada parte | 1 |
| Leer una política | 2 |
| Achicar un permiso | 3 |
| Entrar sin clave guardada | 4 |
| Almacenamiento expuesto | 5 |
| Lo que limita un contenedor | 6 |
| Quién cambió qué | 7 |
| Volver a comprobar | 8 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque en una nube de verdad nadie te dice de qué clase es cada cosa:

1. Decidir los pedidos.
2. Volver a lo decidido.
3. El contenedor y el código de un agente.
4. El registro.
5. El proveedor.
6. Usar los tramos anteriores.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y otro. Si un criterio queda para repasar, repasá esa clase antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Si preferís, en dos días. Anotá tu confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla vale solo con tu frase copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que dice la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

La parte en tu computadora va cuando tengas hecha la clase 8, con su `comprobar.py` completo. El examinador sirve para practicar más y para recibir repreguntas, pero no reemplaza la lista ni decide nada.

## Cuándo el tramo cuenta como aprobado para vos

Cuando se cumplen las dos cosas a la vez:

- **Los seis criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no preguntan por los enlaces firmados ni por los pasos para cambiar una clave sin cortar el trabajo; de eso se ocupa el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (81 %, casi lo mismo que en los otros tramos), el mínimo de 2 por criterio, las 4 afirmaciones por criterio, los dos errores que se aceptan al anticipar los ocho pedidos y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué deja pasar una regla, qué límite falta o qué no alcanza a probar un dato. No mide si podés revisar una nube que no viste: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado.
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Por ejemplo, 26 aciertos y 6 «No sé» llegan al total, y también 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, necesitás 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene 8 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, la mitad de las que te tocan, y en el tercero, tres de cada cuatro. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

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

- 32 afirmaciones verdaderas y 32 falsas: 4 y 4 en cada criterio.
- Las verdaderas y las falsas tienen un largo parecido, para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Qué corrimos de verdad

- **Los pedidos de acceso de las preguntas 1 y 2.** Escribimos las políticas de los cuatro casos en archivos y corrimos el evaluador del laboratorio de la clase 8, en Python 3 y Linux: la nube como está, corregida y con el cambio por el que pregunta cada caso. De ahí salen las tablas de «Para comparar». Es un evaluador para estudiar, y no el de AWS: no probamos nada en una cuenta de verdad.
- **La parte en tu computadora.** Corrimos los comandos en una copia del laboratorio, en español y en inglés.
- **Las configuraciones de los contenedores** no se lanzaron con Docker. Se deciden con lo que dicen las clases y sus fuentes.
- **Los registros, los contratos y las unidades de systemd** están escritos para cada caso, con la forma de los que aparecen en las clases. No son salidas copiadas.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Las organizaciones, las políticas y los registros son propios. Las clases traen las fuentes de cada tema. Estas son las que más se usan, todas en inglés salvo la segunda:

- Cómo se juntan los permisos de una identidad y de un depósito, y que un `Deny` gana: [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html), de Amazon Web Services.
- Qué le toca al proveedor y qué a quien contrata: [Responsabilidad compartida en la nube](https://learn.microsoft.com/es-es/azure/security/fundamentals/shared-responsibility), de Microsoft.
- Qué tapa el bloqueo general: [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html), de Amazon Web Services.
- Los nombres de los eventos de S3, y cómo figura un pedido sin cuenta: [Amazon S3 CloudTrail events](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-logging-s3-info.html) e [Identifying Amazon S3 requests using CloudTrail](https://docs.aws.amazon.com/AmazonS3/latest/userguide/cloudtrail-request-identification.html), de Amazon Web Services.
- El socket, la cuenta y las opciones de un contenedor: [Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html), de OWASP. Que el modo privilegiado apaga el filtro: [docker container run](https://docs.docker.com/reference/cli/docker/container/run/), de Docker.
- Qué dice `sub` en un token de GitHub: [OpenID Connect reference](https://docs.github.com/en/actions/reference/security/oidc), de GitHub.
- Que las direcciones de los casos están reservadas para ejemplos: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737).

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
