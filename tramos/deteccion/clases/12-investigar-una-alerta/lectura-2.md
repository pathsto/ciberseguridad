# La próxima consulta es la que mejor separa (8 min)

Con las explicaciones escritas, se puede consultar cualquier cosa. El tiempo no alcanza para todo, así que conviene elegir. La pregunta no es «¿qué falta saber?», sino **«¿qué respuesta sería distinta según cuál sea cierta?»**.

## Predecir antes de correr

**Caso ficticio.** En una radio, la cuenta `mesa` borró 25 grabaciones el martes. Hay tres explicaciones:

- **R1.** La limpieza programada, que corre a la noche en `servidor` y borra lo que tiene más de un año.
- **R2.** Alguien del equipo se confundió de carpeta, trabajando en `estudio`.
- **R3.** Otra persona usó la clave de `mesa` desde otra computadora.

Antes de correr cada consulta, se anota qué daría en cada caso:

| Consulta | Si es R1 | Si es R2 | Si es R3 | Respuestas distintas |
| --- | --- | --- | --- | --- |
| a. ¿Cuántas borró `mesa` en el mes? | 25 o más | 25 o más | 25 o más | 1 |
| b. ¿Tenían más de un año? | todas | cualquiera | cualquiera | 2 |
| c. ¿Desde qué equipo se borraron? | `servidor` | `estudio` | otro | … |

La consulta **a** suena útil y no cambia nada: da lo mismo en los tres casos. La **b** aparta a R1 de las demás.

**Para completar:** ¿qué número va en la última celda, y cuál correrías primero? Escribí la razón en una frase. La respuesta está al final de la solución de la práctica.

Si dos consultas separan lo mismo, primero va la que mira algo que se puede perder, como un registro que se borra a los pocos días. Después, la más barata.

## Si la respuesta no estaba en la tabla

A veces sale algo que ninguna explicación esperaba. Por ejemplo, que a las grabaciones las borraron desde `servidor`, a las 11 de la mañana. No es la limpieza, que corre a la noche, ni `estudio`.

No se fuerza la respuesta para que entre. Falta una explicación: quizás alguien corrió la limpieza a mano. Se agrega una columna, se anota cuándo y por qué, y se repasan las filas que ya estaban.

## Anotar cada consulta

Cada consulta deja un renglón en la **bitácora**: a qué hora se corrió, qué se consultó y qué dio.

```text
hora                  consulta                                               filas
2026-06-10T14:05:11Z  ingresos de mesa a estudio, 9 de junio, de 0 a 24 UTC  3
2026-06-10T14:09:40Z  corridas de la limpieza, 9 de junio, de 0 a 24 UTC     0
```

Sirve para tres cosas:

- **repetirla.** Otra persona, o vos en un mes, puede correr lo mismo y comparar;
- **no hacer trampa sin querer.** Si corriste ocho consultas y contás solo las dos que te gustaron, se nota;
- **mostrar lo que no dio nada.** Una búsqueda con cero filas también es un resultado, y es fácil olvidarla.

«Revisé la limpieza y no había nada» no sirve: no dice dónde, ni entre qué horas.

El centro de ciberseguridad británico, el NCSC, pide registrar lo que se hace al revisar una alerta o investigar un incidente. Da un motivo práctico: comprobar después que no se cerraron alertas sin una buena razón.

> **Fuente:** registrar las acciones al revisar una alerta, de «Triage quality», en [Incidents (Incident Management)](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. Buscar la evidencia que más separa es del paso 3 de Heuer (solo consulta, en la lectura anterior). La radio, la cuenta de respuestas distintas y la bitácora son propias.
