# Corto, y que se pueda retirar

Para comparar con tu tabla de la lectura 2: la segunda fila no se cumple, por el actor. La tercera sí: a las 10:14 todavía vale. La cuarta no: a las 10:15 ya venció.

## Un permiso por tarea

El permiso de Irupé dura quince minutos y alcanza para un borrador. Mañana, para otra tarea, hace falta otro. Entre una y otra, el agente conserva su **identidad** y no tiene **ningún permiso**. En inglés, a eso se le dice *zero standing privilege*: nada concedido de forma permanente.

Se gana algo concreto. Si a la noche alguien logra manejar al agente, encuentra una credencial que dice quién es y ningún permiso vigente para usar.

## Arrepentirse a mitad de camino

Son las 10:10. Irupé ve algo raro y retira el permiso. ¿Desde cuándo deja de valer?

El token no se entera. Está firmado, y dice que vence a las 10:15. La puerta lo comprueba sin preguntarle a nadie, así que a las 10:11 le sigue pareciendo bueno.

| | Vencimiento corto | Lista de retirados |
| --- | --- | --- |
| Cómo funciona | La puerta compara la hora | La puerta busca el `jti` en una lista |
| Cuándo corta | A la hora escrita en el token | Desde que la puerta ve la lista nueva |
| Qué necesita | Un reloj en hora | Que alguien mantenga la lista y que la puerta la mire |
| Qué pasa si se descuida | El permiso vence igual | El permiso sigue hasta que vence |

No compiten. La lista corta antes; el vencimiento corta aunque nadie haga nada. Y ayuda a la lista: un `jti` que ya venció se puede sacar de ahí.

Una alternativa a la lista es que la puerta le pregunte al emisor en cada pedido si el permiso sigue valiendo. También corta enseguida, y suma una consulta por acción.

## Lo que retirar no deshace

Retirar frena lo que **falta** hacer. Lo que el agente ya leyó, lo leyó. Lo que ya escribió sigue escrito. Por eso el registro importa también acá: dice qué alcanzó a hacer antes del corte, y qué intentó después.

El registro va donde el agente no pueda escribir. Si lo pudiera cambiar, no serviría para saber qué hizo.

## Si la puerta no puede decidir

La lista no se puede leer, o la comprobación se corta con un error. ¿Se cumple el pedido o no? Rechazarlo se llama *fail closed*. El agente queda parado un rato, y se ve. Si se aceptara, el control desaparecería justo cuando algo anda mal, y sin que nadie lo note.

## Para decidir sin ayuda

Caso ficticio. Una fábrica de velas de barco usa un agente que ajusta medidas en los planos. Cada permiso dura ocho horas, «para no interrumpir». La puerta no mira ninguna lista. Alguien propone: «sumemos la lista de retirados y listo». Otra persona dice: «bajemos el permiso a veinte minutos y listo».

Antes del chequeo, escribí qué arregla cada propuesta y qué deja abierto. ¿Qué harías si un permiso se retira a los cinco minutos? ¿Y si nadie se da cuenta de que hay que retirarlo?

## Para llevarte

- Un servicio actúa a su nombre. Un agente actúa a nombre de alguien: los dos nombres van en el permiso y en el registro.
- Prestar un permiso no es prestar la cuenta. Va lo que la tarea necesita, para un destinatario y por un rato.
- Decide una puerta con reglas fijas, no el agente. Mira la firma, el destinatario, el vencimiento, quién llama y qué permiso pide.
- El vencimiento corta solo, a su hora. Para cortar antes hace falta que la puerta se entere.

> **Fuente:** que un agente no conserva permisos cuando no trabaja, y que el permiso es corto, para un destinatario y se puede retirar, de los principios 03 y 04 de [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), del NIST, dominio público en Estados Unidos; que el registro quede fuera del alcance del agente, del principio 10. Que retirar un token que se comprueba solo necesita algo entre el emisor y quien lo recibe, y que uno corto limita la espera, del §3 del [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html), que solo se enlaza. Rechazar cuando la comprobación falla, de [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La tabla y los casos son propios.
