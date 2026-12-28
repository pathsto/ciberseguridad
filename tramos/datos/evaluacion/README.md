# Evaluación de Datos y bases de datos

Las piezas para comprobar por tu cuenta lo que aprendiste en las dieciséis clases del tramo. Ninguna pide un servicio pago ni a otra persona. Siguen el kit de validación de la guía: [DESAFIOS.md](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 10.

| Pieza | Qué es | Quién la marca |
|---|---|---|
| [`verdadero-falso.json`](verdadero-falso.json) | Un banco de 76 afirmaciones de verdadero o falso, con «No sé» como opción. Cada intento sortea 32, 4 de cada criterio. Mide si reconocés una idea, no si sabés usarla. | El sitio, solo |
| [`casos.md`](casos.md) | Dos casos nuevos, cada uno con una variante para otro día. En una base chica algo salió mal, hay tablas, permisos y registros preparados, y varias personas proponen arreglos. Seis preguntas por caso y dos cortas de tramos anteriores. Al final, un dato para comprobar tu predicción. | Vos, con la lista |
| [`lista.md`](lista.md) | La rúbrica como casillas que se pueden observar. Cada casilla se marca solo si copiás al lado la frase, la cuenta o la instrucción tuya que la muestra. | Vos |
| [`examinador.md`](examinador.md) | **Opcional.** Un texto para pegar en el chat de tu propio asistente de IA; está escrito para que alcance con uno gratuito. Te toma un oral con un caso nuevo, repregunta y te da una devolución con citas tuyas. No decide si aprobaste. | Tu asistente, como sugerencia |
| [`validar-proyecto.md`](validar-proyecto.md) | Un texto para que tu asistente mire tu proyecto objetivo por objetivo, y una lista corta para hacerlo sin asistente. | Vos, con esa ayuda |

**La evaluación se hace en papel.** Las tablas, los registros y las salidas están armados para el caso, no salen de un servidor que hayamos usado, y lo dicen. No hace falta instalar PostgreSQL ni entrar a una base. El proyecto sí pide una máquina virtual propia.

## Qué cubre y qué validás aparte

Cubre las clases 1 a 16.

**Nadie más tiene que aprobarte.** La regla de más abajo dice si podés seguir, y la cumplís por tu cuenta. El proyecto y la evaluación final de [`tramo.json`](../tramo.json) también los validás vos:

- **El proyecto:** la base de una organización ficticia que presta equipos, armada con scripts, con sus roles, su registro de cambios, su copia restaurada y su informe. Lo validás vos con [`validar-proyecto.md`](validar-proyecto.md), y vos decidís si está. No entra en la regla.
- **La evaluación final, sin ayuda:** tres de seis tareas, elegidas con un dado, sobre una copia restaurada de la base de tu proyecto. Los casos de este kit piden esas seis tareas en papel y con datos ajenos, así que sirven para llegar preparado. Hacerlas en tu base muestra lo que el papel no puede: que tus instrucciones andan.
- **Los desafíos:** el tramo tiene tres. Están en el sitio y son optativos. No frenan «aprobado para vos» ni nada de lo que sigue.

## Los criterios

El examen de verdadero o falso tiene **ocho criterios**, para que el resultado te diga qué repasar:

| Criterio | Prefijo | Clases |
|---|---|---|
| Tablas, claves y consultas | `vf-cla` | 1, 2 y 3 |
| Datos que faltan y uniones | `vf-uni` | 3 y 4 |
| Resumir y cambiar datos | `vf-cam` | 5, 6, 12 y 14 |
| Diseño y restricciones | `vf-dis` | 3, 7, 8, 12 y 14 |
| Transacciones y dos sesiones | `vf-tra` | 9, 10, 12 y 14 |
| Índices y programas | `vf-pro` | 11 y 12 |
| Permisos y copias | `vf-per` | 13 y 14 |
| Registros y reparaciones | `vf-reg` | 3, 14, 15 y 16 |

La lista y los casos usan **seis criterios**, todos **esenciales**. No van por clase, porque cuando algo falla nadie te dice de qué clase es:

1. Consultar sin perder ni repetir filas.
2. Escribir una regla y probarla.
3. Todo o nada.
4. Reconstruir un cambio con el registro.
5. Quitar un permiso y decir qué cambia.
6. Recuperar desde una copia.

## En qué orden

1. **Recuperar.** Hacé el examen de verdadero o falso hasta aprobarlo, con al menos un día entre un intento y otro. Si un criterio queda para repasar, repasá esas clases antes de seguir.
2. **Caso nuevo.** Resolvé un caso de [`casos.md`](casos.md) sin apuntes y guardá lo que escribiste. Anotá tu confianza en cada respuesta (de 1 a 5) antes de comparar.
3. **Cotejar con evidencia.** Leé «Para comparar» y marcá la [lista](lista.md). Una casilla vale solo con tu frase copiada al lado. Después compará lo que marcaste con la confianza que habías anotado.
4. **Variante, otro día.** Al menos un día después, resolvé la variante del mismo caso y volvé a cotejar con una lista nueva.
5. **Si algo quedó en «todavía no».** Repasá las clases que dice la lista y probá con el otro caso, con el examinador o con un caso nuevo que le pidas a tu asistente.

El examinador sirve para practicar más y para recibir repreguntas, pero no reemplaza la lista ni decide nada.

## Cuándo las dieciséis clases cuentan como aprobadas para vos

Cuando se cumplen las dos cosas a la vez:

- **Los seis criterios en «logrado» o «destacado»**, con evidencia copiada en la lista, **en un caso nuevo y en su variante**, resueltos en días distintos.
- **El examen de verdadero o falso aprobado** (26 puntos o más de 32, y al menos 2 en cada criterio), por separado. El mínimo por criterio no sobra: los casos no piden partir una planilla en tablas, elegir un índice, pasar parámetros desde un programa ni armar un `DELETE` a partir de un `SELECT`. De eso, lo que enseñan las clases que te pide el tramo lo mira solo el examen.

No hay promedio: un criterio en «todavía no» no se compensa con otro en «destacado» ni con un buen puntaje en el examen. La devolución del examinador no cuenta para esta regla, ni a favor ni en contra.

**Los umbrales son decisiones de diseño, no resultados de una investigación.** Son los 26 puntos de 32 (81 %, los mismos que en Redes de datos), el mínimo de 2 por criterio, las 4 afirmaciones por criterio y la espera de un día. Se van a ajustar cuando haya datos de quienes cursen.

## El examen de verdadero o falso

**Qué mide.** Si reconocés, en una situación corta, qué filas da una consulta, qué deja pasar una regla o qué no alcanza a probar una salida. No mide si podés resolver un caso nuevo: para eso están los casos y la lista. Por eso no alcanza solo.

**Cómo es un intento.**

- Se sortean 32 afirmaciones del banco: 4 de cada criterio, en orden mezclado. El criterio sale del id (`vf-cla-…`, `vf-uni-…` y así).
- Cada afirmación tiene tres respuestas: **Verdadero**, **Falso** y **No sé**.
- Puntaje: **+1** por acierto, **−1** por error, **0** por «No sé».
- Se aprueba con **26 puntos o más de 32** y con **al menos 2 puntos en cada criterio**. Un criterio con menos de 2 puntos queda para repasar y el intento no aprueba, aunque el total alcance.
- Los 26 son puntos, no aciertos: cada error resta uno. Por ejemplo, 26 aciertos y 6 «No sé» llegan al total, y también 27 aciertos, 1 error y 4 «No sé». Si contestás las 32, necesitás 29 aciertos: con 28 aciertos y 4 errores sumás 24. En cada criterio, los 2 puntos se juntan con 3 aciertos y 1 error, o con 2 aciertos y 2 «No sé».
- Al cerrar el intento se muestra el puntaje por criterio y cada afirmación con su respuesta. La explicación aparece en las que erraste o dejaste en «No sé», y nombra la clase para repasar.
- Si no aprobás, repasá y volvé a intentarlo con otro sorteo. **Esperá al menos un día antes de otro intento.** Cada criterio tiene entre 8 y 12 afirmaciones y se sortean 4: en el segundo intento ya viste, en promedio, entre el 33 % y el 50 % de las que te tocan, y en el tercero, entre el 56 % y el 75 %. Si hacés solo lo esencial, el examen pregunta solo por las clases 2, 3, 4, 5, 12, 14 y 15, y hay entre 6 y 8 afirmaciones por criterio: en el segundo intento ya viste, en promedio, entre el 50 % y el 67 % de las que te tocan, y en el tercero, entre el 75 % y el 89 %. Por eso conviene que esperes más de un día. Si repetís enseguida, podés aprobar por acordarte de lo que viste.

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

- 38 afirmaciones verdaderas y 38 falsas: en cada criterio, mitad y mitad o una de diferencia.
- Las verdaderas y las falsas tienen un largo parecido. Ninguna depende de una palabra como «siempre» o «nunca», y hay verdaderas que dicen «prueba», «muestra» o «alcanza», y falsas que dicen «puede» o «no alcanza», para que no se respondan por la forma.
- El banco no usa las situaciones de [`casos.md`](casos.md).
- Varias afirmaciones retoman una idea de las clases con otros datos: haber hecho las autoevaluaciones ayuda, y acordarse de sus respuestas no alcanza.
- Las situaciones son ficticias. Lo que afirman sale de las clases del tramo y de sus fuentes.

## Fuentes

Todas se enlazan y se explican con palabras propias; no se copió texto de ninguna.

**De los casos.** Las tablas, los registros y las salidas son propios. Cómo se comporta PostgreSQL sale de la documentación de la versión 17, salvo donde se indica:

- Que un rol suma sus permisos, los de los roles que integra y los de `PUBLIC`, y que quitar una columna no achica un permiso dado sobre la tabla entera: [REVOKE](https://www.postgresql.org/docs/17/sql-revoke.html). Cómo se leen los permisos: [§5.8](https://www.postgresql.org/docs/17/ddl-priv.html). Que un `UPDATE` necesita leer las columnas de su condición: [UPDATE](https://www.postgresql.org/docs/17/sql-update.html).
- Que un `CHECK` deja pasar cuando da nulo y no está hecho para mirar otras filas, y que `UNIQUE` no toma dos nulos como iguales: [§5.5](https://www.postgresql.org/docs/17/ddl-constraints.html).
- Que un error deja la transacción abortada: [§3.4](https://www.postgresql.org/docs/17/tutorial-transactions.html). Que un `COMMIT` en ese estado contesta `ROLLBACK`: [`utility.c`](https://github.com/postgres/postgres/blob/REL_17_STABLE/src/backend/tcop/utility.c), del código de PostgreSQL 17.
- Que un segundo `UPDATE` espera y vuelve a evaluar su condición: [§13.2.1](https://www.postgresql.org/docs/17/transaction-iso.html).
- Que un número de secuencia no vuelve atrás con un `ROLLBACK`: [§9.17](https://www.postgresql.org/docs/17/functions-sequence.html). La diferencia entre `current_user` y `session_user`: [§9.27](https://www.postgresql.org/docs/17/functions-info.html).
- Que `psql` sigue después de un error y termina con 0 si no se pide `ON_ERROR_STOP`: [psql](https://www.postgresql.org/docs/17/app-psql.html). Que `pg_dump` no copia los roles: [§25.1](https://www.postgresql.org/docs/17/backup-dump.html).
- Copiar una sola tabla con `-t`: [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html). Los códigos `42501` y `23505`: [apéndice A](https://www.postgresql.org/docs/17/errcodes-appendix.html).

**De la forma de evaluar.** De estos trabajos leímos el resumen, no el texto completo:

- Restar por error puede hacer más confiable un examen de verdadero o falso, porque desalienta adivinar y descuenta lo que se cree saber: Burton (2004), [Multiple choice and true/false tests](https://doi.org/10.1080/02602930410001689153). No hay acuerdo: Frary (1988), [Formula Scoring of Multiple-Choice Tests](https://doi.org/10.1111/j.1745-3992.1988.tb00434.x), lo considera inadecuado para la mayoría de las pruebas de clase. Acá se usa para que «No sé» sea una respuesta útil.
- Corregirse con una lista: Double, McGrane y Hopfenbeck (2020), [The Impact of Peer Assessment on Academic Performance](https://doi.org/10.1007/s10648-019-09510-3). La evaluación entre pares mejoró el desempeño frente a no evaluar, y no se encontró una diferencia significativa frente a la autoevaluación. Eso no prueba que sean equivalentes.
- Avanzar por dominio y reintentar: Kulik, Kulik y Bangert-Drowns (1990), [Effectiveness of Mastery Learning Programs](https://doi.org/10.3102/00346543060002265). Encontraron mejores exámenes, y también que los programas a ritmo propio suelen bajar cuánta gente termina. No prueba el umbral de esta página.
- Un asistente general puede mejorar la práctica y empeorar lo que se hace después sin ayuda: Bastani y colegas (2025), [Generative AI without guardrails can harm learning](https://doi.org/10.1073/pnas.2422633122). Por eso el examinador es opcional y no decide.
