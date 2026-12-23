# Tres cosas para enterarte (9 min)

Una **regla** es una consulta que corre sola y avisa cuando encuentra algo. Que exista no quiere decir que vayas a recibir el aviso. En un equipo dado, tienen que cumplirse tres cosas:

1. **Llega el registro** donde eso dejaría rastro.
2. **Hay una regla** que lo busca.
3. **La regla ya avisó ahí**, en una prueba hecha a propósito.

Si falta una, no sabés si te enterarías. Y las tres dependen del equipo: el registro puede llegar de uno y no de otro.

Por eso esta clase mide la **cobertura** (*detection coverage*) con una fila por hipótesis y equipo. Una **hipótesis** es algo que podría pasar, escrito de modo que se pueda buscar: «alguien usa una cuenta que no es suya». La lista de equipos donde podría pasar se llama **alcance**.

## Los cuatro estados

Se preguntan en este orden, y te quedás con el primero que corresponda:

| Estado | Cuándo va |
| --- | --- |
| `sin dato` | El registro que hace falta no llegó, o le falta alguna hora del período que mirás |
| `con dato y sin regla` | El registro llegó completo y ninguna regla busca esa hipótesis |
| `con regla sin probar` | Hay regla, pero ninguna prueba donde tenía que avisar y avisó, con la versión que corre hoy |
| `probada` | Hay una prueba así |

El orden importa. Una regla probada en noviembre no avisa de nada si hoy no le llegan datos: va `sin dato`.

El tercer nombre queda corto. Ahí entran también la regla que se probó y falló, y la que cambió después de la prueba.

**Cómo se sabe si el registro llegó.** Cada fuente de cada equipo manda una **señal** por hora, aunque no pase nada. Si la señal está y no hay eventos, esa fuente no registró ninguno. Si falta la señal, no hay datos. En un día completo hay señal en 24 horas distintas. No alcanza con contar 24 filas: una puede ser una línea repetida que tapa la hora que falta.

Con una sola hora perdida la fila va `sin dato`. Es una elección exigente, y se hace por lo que la tabla contesta: «¿me enteraría?». Con un hueco, la respuesta es «no siempre».

## Un caso resuelto

**Caso ficticio.** Una cooperativa que envasa miel tiene tres equipos: `balanza`, `envasado` y `oficina`. La hipótesis es «alguien usa una cuenta que no es suya», y su rastro queda en el registro de ingresos. La regla G1 la busca y va por la versión 3.

| Equipo | Horas con señal ayer | Pruebas de G1 |
| --- | --- | --- |
| `balanza` | 24 | Versión 3: tenía que avisar y avisó |
| `envasado` | 0 | Versión 3: tenía que avisar y avisó |
| `oficina` | 24 | Versión 2: tenía que avisar y avisó. Versión 3: un caso permitido, no tenía que avisar y no avisó |

- **`balanza`: probada.** Hay datos, hay regla y la versión de hoy avisó.
- **`envasado`: sin dato.** La prueba salió bien, pero ayer no llegó nada.
- **`oficina`: con regla sin probar.** La prueba con aviso es de otra versión. La de la versión 3 muestra que la regla se calla cuando corresponde, y eso también lo hace una regla que no anda.

Un informe que cuenta reglas diría «una hipótesis, una regla: 100 %». La tabla dice **uno de tres equipos**.

`probada` tampoco es una garantía. Quiere decir que ahí avisó en una prueba. No dice cuántas veces avisa de más ni que vaya a ver cualquier forma de hacer lo mismo. Eso viene en la próxima lectura.

Antes del chequeo, tapá las explicaciones y volvé a decidir los tres equipos.

> **Fuente:** que una regla asociada a una técnica no alcanza para hablar de cobertura, de [Measuring Detection Coverage](https://center-for-threat-informed-defense.github.io/summiting-the-pyramid/detection-ttv/detectioncoverage/), en Summiting the Pyramid, del Center for Threat-Informed Defense de MITRE, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Que hay que probar las reglas porque un ataque real puede no verse en los registros como uno espera, de [Detection practices](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/detection/detection-practices), y avisar cuando un registro deja de llegar, del paso D de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), los dos del NCSC británico, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. Los cuatro estados, su orden y el caso son propios de este tramo.
