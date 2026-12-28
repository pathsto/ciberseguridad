# Evaluación de Seguridad de redes y monitoreo

Las piezas para comprobar por tu cuenta lo que aprendiste en las quince clases del tramo. Ninguna pide un servicio pago ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 79 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Una red tiene una regla de más, un sensor que no ve una parte y una alerta que no llega; después hay un incidente para reconstruir. Seis preguntas por caso, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la cuenta tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en papel.** No hace falta una máquina virtual, ni `sudo`, ni tocar una red real. El proyecto sí pide una máquina virtual propia.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 15.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** la red de una organización ficticia, protegida y vigilada, con su inventario, su tabla de pruebas, sus reglas, su sensor, sus alertas y su informe. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** encontrar y arreglar una regla de más, un sensor que no ve una parte del tráfico y una alerta que no llega; explicar un incidente, separar lo probado de la sospecha y contestar preguntas de dos tramos anteriores. Son los casos de este kit. Te corregís con la [lista](lista.md).
- **Los desafíos:** el tramo tiene tres. Están en el sitio y son optativos. No entran en la regla ni frenan nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **ocho criterios**, para que el resultado te diga qué repasar:

| Criterio | Prefijo | Clases |
|---|---|---|
| Inventario y segmentación | `vf-inv` | 1 y 2 |
| Red local y revisión de filtros | `vf-loc` | 1, 3 y 4 |
| Salida y acceso remoto | `vf-sal` | 5 y 6 |
| Sensores y flujos | `vf-sen` | 7, 8 y 9 |
| Consultas de nombres y tráfico cifrado | `vf-dns` | 9 y 10 |
| Línea de base y reglas de detección | `vf-lin` | 5, 11, 12 y 14 |
| Ruido y alertas atendibles | `vf-ale` | 13 y 14 |
| Comprobar el monitoreo | `vf-mon` | 4, 8, 9 y 15 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque cuando algo falla nadie te dice de qué clase es:

1. Escribir lo esperado antes de mirar.
2. Ubicar las tres fallas.
3. Arreglar, predecir y volver a probar.
4. Contar el incidente con citas.
5. Separar lo probado de la sospecha.
6. Usar ideas de dos tramos anteriores.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y otro. Si un criterio queda para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá tu confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla vale solo con tu frase copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que dice la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

El examinador sirve para practicar más y para recibir repreguntas, pero no reemplaza la lista ni decide nada.

## Cuándo las quince clases cuentan como aprobadas para vos

Cuando se cumplen las dos cosas a la vez:

- **Los seis criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden calcular una línea de base, comparar respuestas de ARP ni leer la configuración de un túnel. De eso, lo que enseñan las clases que te pide el tramo lo mira solo el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (81 %, los mismos que en Redes de datos), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué hace una regla, qué ve un sensor o qué no alcanza a probar un registro. No mide si podés encontrar una falla nueva: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-inv-…`, `vf-loc-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Por ejemplo, 26 aciertos y 6 «No sé» llegan al total, y también 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, necesitás 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 8 y 12 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, entre el 33 % y el 50 % de las que te tocan, y en el tercero, entre el 56 % y el 75 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 1, 2, 4, 5, 6, 8, 9 y 14, y hay entre 6 y 8 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 50 % y el 67 % de las que te tocan, y en el tercero, entre el 75 % y el 89 %. Por eso conviene que esperes más de un día. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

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

- 41 afirmaciones verdaderas y 38 falsas, con verdaderas y falsas en cada criterio.
- Las verdaderas y las falsas tienen un largo parecido. Ninguna depende de una palabra como «siempre» o «nunca», y hay verdaderas que dicen «prueba», «muestra» o «alcanza», y falsas que dicen «puede» o «no alcanza», para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Las redes, las reglas y los registros son propios. Armamos las redes de la primera parte con `nft`, `tcpdump`, WireGuard y Suricata 7.0.10, y comprobamos qué pasa, qué se captura y qué alerta sale en cada ronda. En el caso B no se corrió la salida de `proxy` hacia `modelo.test`. El script de avisos, el cambio de archivo de la medianoche, los contadores de las reglas y los incidentes no se corrieron: son inventados, y sus cuentas se revisaron a mano. Cómo se comportan las herramientas sale de:

- Que una regla que acepta o descarta termina la revisión, y la política para lo que ninguna decide: [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html).
- `-c`, la expresión del final y qué cuentan los paquetes perdidos: [tcpdump(1)](https://www.tcpdump.org/manpages/tcpdump.1.html). Que `ip` elige los de IPv4: [pcap-filter(7)](https://www.tcpdump.org/manpages/pcap-filter.7.html).
- Las reglas de Suricata: [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html). `suppress`: [Global-Thresholds](https://docs.suricata.io/en/suricata-7.0.10/configuration/global-thresholds.html).
- Que WireGuard manda paquetes IP adentro de UDP: [su página](https://www.wireguard.com/). Que con ECH el nombre de afuera es el público: [RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html), §6.1.
- La consulta de huellas de archivos por DNS, que contesta `NXDOMAIN` si no conoce una: [Team Cymru](https://hash.cymru.com/docs_dns).
- Direcciones y nombres reservados para ejemplos: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html), [RFC 3849](https://www.rfc-editor.org/rfc/rfc3849.html) y [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html), §6.2.

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
