# Evaluación de Seguridad de sistemas e identidad

Las piezas para comprobar por tu cuenta lo que aprendiste en las quince clases del tramo. Ninguna pide un servicio pago ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 74 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Un equipo se apartó en tres puntos de su tabla de accesos; después hay un registro, dos tokens y una decisión de permisos. Seis preguntas por caso, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en papel.** No hace falta una máquina virtual ni `sudo`. El proyecto sí pide una máquina virtual propia. Si además querés practicar en ella, el script de la clase 15 hace cambios al azar para que los encuentres. Es opcional y no entra en la regla.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 15.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** una máquina virtual endurecida para una organización ficticia, con su tabla de quién puede hacer qué, sus scripts, el script que vuelve a comprobar y su informe. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** encontrar y reparar un equipo que se apartó de su tabla en más de un punto, y decir antes qué se espera de cada cambio; leer un registro, decidir si se aceptan dos tokens, explicar una decisión de permisos y contestar preguntas de dos tramos anteriores. Son los casos de este kit. Te corregís con la [lista](lista.md).
- **Los desafíos:** el tramo tiene tres. Están en el sitio y son optativos. No entran en la regla ni frenan nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **ocho criterios**, para que el resultado te diga qué repasar:

| Criterio | Prefijo | Clases |
|---|---|---|
| Cuentas y PAM | `vf-cue` | 1, 2 y 4 |
| Segundo factor y claves de SSH | `vf-seg` | 3 y 4 |
| Permisos prestados y servicios | `vf-sud` | 5 y 6 |
| AppArmor y permisos en Windows | `vf-apa` | 7 y 8 |
| Versiones y secretos | `vf-ver` | 9 y 10 |
| Registros, directorio y Kerberos | `vf-reg` | 11 y 12 |
| Identidad federada, servicios y agentes | `vf-tok` | 13 y 14 |
| Volver a comprobar | `vf-com` | 1, 5, 9, 11 y 15 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque cuando algo falla nadie te dice de qué clase es:

1. Encontrar qué se apartó.
2. Reparar, predecir y volver a probar.
3. Leer lo que demuestra un registro.
4. Decidir si se acepta un token.
5. Explicar una decisión de permisos.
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
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden ordenar un archivo de PAM, decir qué comprueba una passkey ni seguir la firma de un repositorio. De eso, lo que enseñan las clases que te pide el tramo lo mira solo el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (81 %, los mismos que en Redes de datos), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué hace una opción, qué cierra una baja o qué no alcanza a probar un registro. No mide si podés revisar un equipo nuevo: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-cue-…`, `vf-seg-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Por ejemplo, 26 aciertos y 6 «No sé» llegan al total, y también 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, necesitás 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 8 y 11 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, entre el 36 % y el 50 % de las que te tocan, y en el tercero, entre el 60 % y el 75 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 1, 3, 4, 5, 6, 8, 9, 10, 11 y 14, y hay entre 6 y 8 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 50 % y el 67 % de las que te tocan, y en el tercero, entre el 75 % y el 89 %. Por eso conviene que esperes más de un día. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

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

- 37 afirmaciones verdaderas y 37 falsas, con verdaderas y falsas en cada criterio.
- Las verdaderas y las falsas tienen un largo parecido. Ninguna depende de una palabra como «siempre» o «nunca», y hay verdaderas que dicen «prueba», «muestra» o «alcanza», y falsas que dicen «puede» o «no alcanza», para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Los equipos, las personas y las salidas son propios. Armamos los puntos que siguen en un Debian 13 descartable, con systemd, OpenSSH y sudo, y dieron lo que dicen los casos: la cuenta vencida y la clave que seguía entrando; la regla con `*`; lo que lee la sonda y lo que ve el proceso antes y después de reiniciar; el grupo `sudo` y la sesión vieja que lo conserva; la clave en el registro; las contraseñas y los reenvíos, antes y después de recargar `sshd`; `limpiar` con la `s` y sin ella; los permisos de las preguntas 5 y 6. **No corrimos** AppArmor, Windows, Kerberos, la auditoría ni la puerta del agente para estos casos. Lo que dicen de eso sale de las clases 7, 8, 11, 12 y 14 y de sus laboratorios. Los tokens se revisaron a mano. Cómo se comportan las herramientas sale de:

- Que en `sshd` vale el primer valor leído: [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). Qué quitan `restrict` y `command=`: [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html).
- Que `*` acepta también espacios y que `""` quiere decir sin argumentos: [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html). Que `less` corre órdenes con `!`: [less(1)](https://manpages.debian.org/trixie/less/less.1.en.html).
- `ProtectSystem=`, `InaccessiblePaths=` y `SupplementaryGroups=`: [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html). El vencimiento de una cuenta: [usermod(8)](https://manpages.debian.org/trixie/passwd/usermod.8.en.html).
- Que un proceso que ya corre sin perfil sigue sin él: [apparmor(7)](https://manpages.debian.org/trixie/apparmor/apparmor.7.en.html).
- Que los campos con guion bajo los agrega el journal: [systemd.journal-fields(7)](https://manpages.debian.org/trixie/systemd/systemd.journal-fields.7.en.html). Los campos del 4624 de Windows: [evento 4624](https://learn.microsoft.com/en-us/previous-versions/windows/it-pro/windows-10/security/threat-protection/auditing/event-4624).
- El orden de una lista de permisos de Windows: [Order of ACEs in a DACL](https://learn.microsoft.com/en-us/windows/win32/secauthz/order-of-aces-in-a-dacl).
- El nonce: [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html), §3.1.3.7. El vencimiento, `exp`: [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html), §4.1.4. Quién actúa, `act`: [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html), §4.1.
- Qué hace `-allow_tix`: [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html).
- Direcciones y nombres reservados para ejemplos: [RFC 5737](https://www.rfc-editor.org/rfc/rfc5737.html) y [RFC 6761](https://www.rfc-editor.org/rfc/rfc6761.html), §6.2.

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
