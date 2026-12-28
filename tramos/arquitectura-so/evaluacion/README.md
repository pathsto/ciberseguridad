# Evaluación de Arquitectura de computadoras y sistemas operativos

Cinco piezas para comprobar por tu cuenta lo aprendido en las dieciséis clases del tramo. Ninguna exige un servicio pago. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién corrige |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 76 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si la sabés usar. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. Algo falla, hay salidas preparadas y varias personas proponen arreglos. Cinco preguntas por caso, y al final un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica en casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase o la cuenta tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA (está pensado para que alcance uno gratuito). Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un prompt para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en papel.** Los casos traen salidas preparadas para el caso, que no salen de una máquina que hayamos corrido, y lo dicen. No hace falta máquina virtual, ni Docker, ni `sudo`. El proyecto sí pide una máquina virtual propia.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 16.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si ya podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** un servidor montado con scripts, con su informe de verificación. Validalo con el prompt de [`validar-proyecto.md`](validar-proyecto.md), que le pegás a tu asistente, o con la lista corta de esa misma página. Después decidís vos si está. No entra en la regla.
- **La evaluación final, sin ayuda:** diagnosticar y reparar un sistema que no funciona, explicar una decisión, predecir el efecto de un cambio y comprobarlo. Son los casos de este kit, en papel. En una máquina virtual propia y sin conexión, el [ensayo de la clase 16](../clases/16-repaso-integrador/practica.md) rompe tu servidor al azar y trae preguntas de otros tramos. Te corregís con la [lista](lista.md).
- **Los desafíos:** el tramo tiene tres. Están en el sitio y son optativos. No frenan «aprobado para vos» ni nada de lo que sigue.

## Los criterios

El verdadero o falso tiene **ocho criterios**, para que el resultado diga qué repasar:

| Criterio | Prefijo | Clases |
|---|---|---|
| CPU, caché y memoria virtual | `vf-cpu` | 1, 2 y 4 |
| Máquinas virtuales y contenedores | `vf-vir` | 3 y 10 |
| Procesos e hilos | `vf-pro` | 4 y 5 |
| Windows, Linux y llamadas al sistema | `vf-sis` | 6 y 7 |
| Archivos, enlaces y permisos | `vf-arc` | 8 y 9 |
| Scripts en Bash y PowerShell | `vf-scr` | 11 y 12 |
| El servidor y sus scripts | `vf-srv` | 11, 13 y 14 |
| Otra máquina y diagnóstico | `vf-dia` | 13, 15 y 16 |

La lista y los casos usan **cinco criterios**, todos **esenciales**. No van por clase, porque ante una falla nadie te dice de qué clase es:

1. Leer la evidencia.
2. Separar las causas.
3. Reparar.
4. Explicar el mecanismo.
5. Predecir y comprobar.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y el siguiente. Si un criterio sale marcado para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá cuánta confianza tenés en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla cuenta solo con la frase tuya copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que nombra la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

El examinador sirve para practicar más y para que te repregunten, pero no reemplaza a la lista ni decide nada.

## Cuándo las dieciséis clases cuentan como aprobadas para vos

Cuando se cumplen las dos cosas a la vez:

- **Los cinco criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden cuentas de caché, tablas de páginas, Windows ni PowerShell. De eso, lo que enseñan las clases que te pide el tramo lo mira solo el examen.

No se promedia: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (el 81 %, parecido al de los otros kits), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y el día de espera. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué hace la máquina, qué dice una salida o qué no llega a probar. No mide si sabés diagnosticar una falla nueva: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-cpu-…`, `vf-vir-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos se marca para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Llegan al total, por ejemplo, 26 aciertos y 6 «No sé», o 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, hacen falta 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se cumplen con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestran el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que fallaste o dejaste en «No sé», y nombra la clase para repasar.
- Si no se aprueba, se repasa y se vuelve a intentar con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 8 y 12 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, entre el 33 % y el 50 % de las que te tocan, y en el tercero, entre el 56 % y el 75 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 3, 4, 7, 8, 9, 10, 11 y 13, y hay entre 6 y 8 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 50 % y el 67 % de las que te tocan, y en el tercero, entre el 75 % y el 89 %. Por eso conviene que esperes más de un día. Si intentás enseguida, podés aprobar por recordar lo que viste.

**¿Conviene adivinar o decir «No sé»?** Un acierto suma 1, un error resta 1 y «No sé» suma 0. Adivinar suma 0 en promedio.

- **Si sabés 26 o más, y al menos 2 de cada criterio, te conviene decir «No sé» en el resto:** aprobás seguro. Adivinar puede hacerte perder. Por ejemplo, sabés 30 y las 2 que faltan son del mismo criterio: si errás las dos, sumás 28, pero ese criterio queda en 0 y no aprobás.
- **Si te falta alguna de las dos cosas, con «No sé» no aprobás.** Adivinando podés aprobar por suerte, como mucho la mitad de las veces. Ese resultado no dice que sepas el tema. «No sé» te muestra qué repasar antes de otro intento.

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

El número más bajo vale cuando las que no sabés se juntan en la menor cantidad posible de criterios. El más alto, cuando están repartidas lo más parejo posible entre los ocho. Las cuentas suponen que cada afirmación adivinada sale bien la mitad de las veces y que no errás ninguna de las que sabés. Los valores están redondeados.

**Cómo está escrito el banco.**

- 38 afirmaciones verdaderas y 38 falsas, con verdaderas y falsas en cada criterio.
- Las verdaderas y las falsas tienen un largo parecido. Ninguna depende de una palabra como «siempre» o «nunca», y hay verdaderas que dicen «alcanza», «prueba» o «porque», y falsas que dicen «puede» o «es lo esperable», para que no se respondan por la forma.
- Cuando la respuesta cambia según el sistema, la afirmación lo nombra: Linux, Windows, Debian, Bash o PowerShell.
- El banco no usa las situaciones de [`casos.md`](casos.md) ni adelanta su causa.
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Fuentes

**De los casos.** Todo es ficticio; lo que hacen los programas sale de su documentación:

- Tope de descriptores por proceso y de hilos por cuenta: [getrlimit(2)](https://man7.org/linux/man-pages/man2/getrlimit.2.html), [open(2)](https://man7.org/linux/man-pages/man2/open.2.html), [proc_pid_fd(5)](https://man7.org/linux/man-pages/man5/proc_pid_fd.5.html) y [proc_pid_limits(5)](https://man7.org/linux/man-pages/man5/proc_pid_limits.5.html). Qué pasa cuando un proceso termina: [_exit(2)](https://man7.org/linux/man-pages/man2/_exit.2.html).
- Engancharse a un proceso y cortar uno que tarda: [strace(1)](https://manpages.debian.org/trixie/strace/strace.1.en.html) y [timeout(1)](https://manpages.debian.org/trixie/coreutils/timeout.1.en.html), de Debian 13. Una lectura que espera a un dispositivo: [termios(3)](https://man7.org/linux/man-pages/man3/termios.3.html).
- Nombres, inodes y enlaces: [rename(2)](https://man7.org/linux/man-pages/man2/rename.2.html), [inode(7)](https://man7.org/linux/man-pages/man7/inode.7.html), [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html) y [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html).
- Montajes en contenedores: [mount(2)](https://man7.org/linux/man-pages/man2/mount.2.html), [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) y [Start containers automatically](https://docs.docker.com/engine/containers/start-containers-automatically/), de Docker. Que el montaje de un archivo suelto queda atado a su inode está descrito en [moby/moby, issue 15793](https://github.com/moby/moby/issues/15793). Que `docker restart` vuelva a seguir el enlace simbólico no está en la documentación de Docker que leímos: sale de su código. Guarda la ruta como texto ([linux_parser.go](https://github.com/moby/moby/blob/v28.5.1/volume/mounts/linux_parser.go#L370)) y en cada inicio vuelve a armar los montajes ([start.go](https://github.com/moby/moby/blob/v28.5.1/daemon/start.go#L154-L161)), en la versión 28.5.1. No lo corrimos.

**De la forma de evaluar:**

- Puntaje con descuento por error y la opción de no responder: Burton (2004), [Multiple choice and true/false tests: reliability measures and some implications of negative marking](https://doi.org/10.1080/02602930410001689153); Burton (2005), [Multiple-choice and true/false tests: myths and misapprehensions](https://doi.org/10.1080/0260293042003243904). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests (Correction for Guessing)](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Las rúbricas ayudan a evaluar con más consistencia si tienen criterios claros y ejemplos: Jonsson y Svingby (2007), [The use of scoring rubrics](https://doi.org/10.1016/j.edurev.2007.05.002).
- Recuperar de memoria y espaciar los intentos: Carpenter, Pan y Butler (2022), [The science of effective learning with spacing and retrieval practice](https://www.nature.com/articles/s44159-022-00089-1). Es buena base para practicar, no prueba de que se transfiera a casos lejanos.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The impact of peer assessment on academic performance](https://doi.org/10.1007/s10648-019-09510-3), encontraron que corregirse entre pares ayuda, en promedio, frente a no evaluar, y no encontraron una diferencia significativa frente a la autoevaluación. Una lista propia puede dar falsa seguridad: por eso cada casilla pide su evidencia.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of mastery learning programs](https://doi.org/10.3102/00346543060002265). No prueba el umbral de esta página ni el estudio sin acompañamiento.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
