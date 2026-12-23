# Cuándo no alcanza para unir (9 min)

Buscar a quién corresponde un evento puede terminar de tres maneras:

| Grupo | Cuándo | Qué se escribe |
| --- | --- | --- |
| Una identidad | Hay una sola fila que vale a esa hora | Esa identidad |
| Sin identidad | No hay ninguna | Nada: queda vacío |
| Dudoso | El nombre lo usaban varias personas | La cuenta, sin elegir a nadie |

Las tres son respuestas. Lo que no vale es pasar un evento del segundo o del tercer grupo al primero para que el resultado quede más prolijo.

## Sin identidad

Pasa si el nombre no está en la tabla, si el evento cae fuera de todos sus períodos o si la fuente no anotó quién fue.

Seguimos en el taller, que es un caso ficticio. La cuenta `barniz` se dio de baja el 1 de junio y aparece en un evento del 5. Su última dueña fue Elsa. Es tentador poner «Elsa», y sería inventar: la tabla dice que ese día no era de nadie. Queda vacío, y hay algo para averiguar. O la baja se anotó mal, o la cuenta siguió funcionando después de la baja. La segunda es un problema de seguridad, y completar la fila lo habría tapado.

## Dudoso

Elsa y Ramiro entran a la computadora del mostrador con la misma cuenta, `caja`. Va en la tabla como **una sola identidad, marcada como compartida**:

| identidad | fuente | nombre | desde | hasta |
| --- | --- | --- | --- | --- |
| caja (compartida) | ingresos | caja | 2026-02-01T12:00:00Z | |

¿Por qué no dos filas, una por persona? Porque cada evento de `caja` saldría dos veces, y un hecho se convertiría en dos.

La planilla de turnos tampoco lo resuelve: dice quién tenía que estar, no quién usó la cuenta. Lo que ayuda es que cada persona se identifique por su lado antes de usar la cuenta compartida. Así queda otro registro, con un nombre propio. Si no lo hubo, el evento queda dudoso, y está bien decirlo.

Lo que decide no es cuántas personas pasaron por un nombre, sino si se puede separar cuándo lo tuvo cada una. A `prensa` la tuvieron dos, una después de la otra y con la hora del cambio anotada: no es dudosa.

Puede pasar también que los papeles le den el mismo nombre a dos personas a la vez, sin que sea compartido. Primero se busca cuál de los papeles está mal y se corrige. Si no se puede saber, el evento va a los dudosos, una sola vez y con los dos candidatos anotados.

## Un agente trae dos nombres

`ayudante` es un agente de IA que acomoda los pedidos. Cuando actúa, su registro anota dos cosas:

```text
hora                  actor     en_nombre_de  qué pasó
2026-06-03T15:10:00Z  ayudante  P-4           cambió el pedido 91
```

`actor` es quien lo hizo. `en_nombre_de` lleva a quien lo pidió: acá, el número de un permiso que Elsa le dio al agente de 15:00 a 16:00. Cada columna se busca en la tabla por separado, con las mismas reglas:

- **Quién actuó:** `ayudante`.
- **A pedido de quién:** `elsa`, porque a las 15:10 `P-4` estaba vigente.

Se escribe: «el agente cambió el pedido 91 con un permiso que pidió Elsa». No se escribe «lo cambió Elsa», y tampoco «Elsa pidió ese cambio»: el permiso dice qué podía hacer el agente, no cada cosa que ella quería.

Tres cuidados:

- **El grupo lo decide quien actuó.** Si el permiso ya terminó, el evento sigue siendo del agente, y lo que queda vacío es a pedido de quién. Si lo pidieron desde `caja`, en esa columna va `caja (compartida)`.
- **Si una fuente no trae el segundo nombre, no se copia de otra.** El sistema de pedidos solo ve la cuenta con la que entró el agente. Que calle no quiere decir que nadie lo haya pedido.
- **Un agente no tendría que usar la cuenta de una persona.** Si lo hace, el registro muestra un solo nombre para los dos, y esa cuenta pasa a ser compartida.

## Para completar

Usá las filas de la lectura anterior, la de `caja` y estas dos: `ayudante` vale en la fuente `agente` desde el 1 de mayo, vigente; `P-4` vale en la fuente `agente`, de 15:00 a 16:00 del 3 de junio. La primera fila está resuelta. Completá las otras en papel:

| Fuente, hora del 3 de junio y nombres | Quién actuó | A pedido de quién | Grupo y por qué |
| --- | --- | --- | --- |
| ingresos, 13:59:59, `prensa` | elsa | (vacío) | Una identidad: todavía era suya |
| red, 20:00:00, `10.8.3.15` | … | … | … |
| ingresos, 16:30:00, `caja` | … | … | … |
| agente, 16:00:00, `ayudante` y `P-4` | … | … | … |

Vas a poder comparar al empezar la próxima lectura.

> **Fuente:** el riesgo de las cuentas compartidas y que cada persona se identifique antes de usarlas, de los controles AC-2(9) e IA-2(5) de la [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf); que a veces todavía no se puede llegar a una conclusión, del §3.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). Las dos son del NIST, dominio público en Estados Unidos. Guardar por separado a quien pide un cambio y la cuenta con la que se hace, de «Privilege changes», en [User fields usage and examples](https://www.elastic.co/docs/reference/ecs/ecs-user-usage), de Elastic, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Cambios: resumen en español. Separar a quien actúa (`act`) de la persona a cuyo nombre actúa (`sub`), del §4.1 del [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html#section-4.1), que solo se enlaza. El taller es inventado.
