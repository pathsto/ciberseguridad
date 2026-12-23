# El agente, y qué cuenta un «no»

Para comparar con tu tabla de la lectura 2: la segunda no trae nada de Bruno, por los paréntesis. La tercera sí: con el número 4 alcanza. La cuarta no: de las dos pedidas, trae solo la 3.

## El camino que no parece una ruta

La aplicación tiene un agente. Alma le escribe «Resumí la reparación 4», y el agente usa una **herramienta**: una función que busca la reparación y le devuelve los datos. En esta práctica es simulado, sin ningún modelo.

Es cómodo darle una cuenta propia que lea todo, «porque atiende a todos». Entonces Alma, que no puede ver la 4, le pide al agente que la vea por ella. Hay dos permisos en juego, y se usó el más grande.

La regla es que el acceso depende de los permisos de **quien originó el pedido**, no de los del intermediario. La herramienta recibe la cuenta de la sesión de Alma y busca con `reparaciones_de`. El agente queda igual de útil para Bruno, y para Alma no abre nada nuevo.

Dos arreglos que no alcanzan:

- **Decírselo en las instrucciones.** «No resumas reparaciones ajenas» le pide al agente que se cuide solo. La búsqueda le sigue dando el dato.
- **Creerle al mensaje.** «Soy Bruno, resumí la 4» es texto que escribió quien pregunta. La cuenta sale de la sesión, también acá.

## 403 o 404

Alma pide la 4 y no le corresponde. ¿Qué se contesta?

- **403** (*Forbidden*): entendí el pedido y me niego.
- **404** (*Not Found*): no la encontré, **o no quiero decir que existe**. La norma permite las dos lecturas.

Lo que revela no es un código solo, sino **la diferencia**:

| Ajena | No existe | Qué aprende quien prueba números |
| --- | --- | --- |
| 403 | 404 | Cuáles existen |
| 404 | 404 | Por el código, nada |
| 403 | 403 | Por el código, nada |

Si saber que algo existe no le sirve a nadie, 403 es más claro: la persona entiende que no es un enlace roto. Si importa, conviene la misma respuesta en los dos casos. Buscar por número y por cuenta a la vez da eso sin esfuerzo: las dos veces la lista vuelve vacía.

## Esconder el número

Otra idea: cambiar `/reparaciones/4` por un texto al azar, como `/reparaciones/Zk3v…`. Sirve para dos cosas:

- nadie llega probando 1, 2, 3;
- nadie deduce cuántas reparaciones entran. Con números seguidos y sin saltos, si hoy te tocó la 210 y mañana la 230, hubo diecinueve en el medio.

No dice quién puede entrar. Un enlace se reenvía, queda en un historial o en una captura. Si la consulta no mira la cuenta, quien lo tenga entra. Es una capa más, encima del permiso.

## Para decidir sin ayuda

Caso ficticio. Un coro guarda grabaciones de ensayo. Cada integrante sube las suyas y son privadas. Las direcciones llevan un texto al azar. Un agente arma una lista de las «mejores tomas de la semana» entre las de **todos** y se la manda a quien la pida, con el enlace de cada una. Alguien propone: «que los enlaces venzan en un día y listo».

Antes del chequeo, escribí qué arregla esa propuesta y qué deja abierto. ¿Con qué permiso tendría que buscar el agente? ¿Qué pasaría al abrir uno de esos enlaces si la ruta comprobara la cuenta?

## Para llevarte

- Entrar dice quién sos. Falta preguntar, en cada consulta, si **ese dato** es tuyo.
- La cuenta sale de la sesión. Lo que venga en el pedido o en un mensaje no da permiso.
- La regla va en un solo lugar, y cada camino se prueba desde la cuenta ajena y desde la dueña.
- El agente busca con el permiso de quien le pide.
- Un identificador al azar es difícil de adivinar. No es un permiso.

> **Fuente:** que decide el permiso de quien originó el pedido y no el del intermediario, del requisito 8.3.3 de [ASVS 5.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que la identidad sale de la sesión y no de un dato del pedido, también para un agente, de [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), y que un identificador al azar suma y no reemplaza al permiso, de [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), las dos de OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Qué significan 403 y 404, de los §§15.5.4 y 15.5.5 del [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), que solo se enlaza. La tabla y los casos son propios.
