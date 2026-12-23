# Qué demuestra un código

## Un código para un panel

Caso ficticio. En un centro de anillado de aves, las personas atrapan pájaros con redes, les ponen un anillo numerado y los sueltan. Los registros se cargan en un panel web. Nadia entra con su contraseña y con un segundo factor: un código de seis cifras que muestra una aplicación de su teléfono y que cambia cada 30 segundos.

¿Cómo sabe el panel qué código tiene que esperar, si el teléfono no le avisa nada? Los dos hacen la misma cuenta. El método se llama **TOTP** (*time-based one-time password*) y usa dos datos:

- **Un secreto compartido.** El panel lo creó cuando Nadia activó el segundo factor y se lo pasó al teléfono, casi siempre con un código QR. Lo tienen los dos.
- **El número de paso.** Es la cantidad de períodos de 30 segundos que pasaron desde el comienzo de 1970. Sale del reloj.

Con el secreto y el paso se calcula un **HMAC**, una cuenta que mezcla una clave con un mensaje: sin la clave, nadie obtiene el mismo resultado. De ahí se sacan seis cifras. En la práctica vas a ver cómo.

## Un caso resuelto

El panel acepta el código del **paso actual** y el del **anterior**. El anterior hace falta porque una persona tarda en escribir y la red tarda en llevar. El teléfono de Nadia mostró `482913` desde las 10:00:00 hasta las 10:00:29. Los relojes coinciden.

| Qué llega | A qué hora | ¿Se acepta? | Por qué |
| --- | --- | --- | --- |
| `482913` | 10:00:12 | Sí | Es el del paso actual y nadie lo usó |
| `482913`, desde otra computadora | 10:00:20 | No | Ya se aceptó una vez |

Ahora otro día, con otro código, que el teléfono mostró desde las 11:00:00 hasta las 11:00:29. Nadie lo había usado:

| Qué llega | A qué hora | ¿Se acepta? | Por qué |
| --- | --- | --- | --- |
| Ese código | 11:00:41 | Sí | Es el del paso anterior |
| El código que mostró otro teléfono a esa misma hora, sin usar | 11:01:05 | No | Quedó dos pasos atrás |

La norma recomienda aceptar un solo paso de demora. Una ventana más larga perdona más demoras y también le da más tiempo a quien consiguió un código ajeno. Y prohíbe aceptar dos veces el mismo código.

## Qué queda demostrado

Cuando el panel acepta un código, sabe una cosa: **quien lo mandó tenía el secreto, o consiguió el código hace menos de un minuto.** También pudo acertarlo de casualidad. Con seis cifras hay un millón de códigos, así que el panel tiene que limitar los intentos fallidos.

| Afirmación | ¿La demuestra el código? | Por qué |
| --- | --- | --- |
| Lo calculó algo que tiene el secreto | Sí, salvo que alguien acierte de casualidad | Sin el secreto no se puede calcular |
| Lo mandó Nadia | No | Son seis cifras: se pueden leer, dictar y volver a escribir |
| Nadia lo escribió en el panel verdadero | No | El código no dice dónde se escribió |

La última fila es la importante de esta clase. Nada en `482913` dice «esto es para el panel de anillado».

## Lo que guarda el panel

Para hacer la cuenta, el panel necesita el secreto de cada persona. Quien copie esa lista puede calcular los códigos de todas las cuentas. Por eso hay que limitar qué personas y qué programas pueden leerla.

Antes del chequeo, tapá las tablas y decí de memoria qué demuestra un código aceptado y qué no.

> **Fuente:** el cálculo del paso, la recomendación de aceptar como mucho uno de demora, el riesgo de una ventana más larga y la prohibición de aceptar dos veces un código, de los §§4.2 y 5.2 del [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), de M’Raihi, Machani, Pei y Rydell. Que hay que limitar los intentos y proteger las claves guardadas, de los §§3.1.4.2 y 3.2.2 de la [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), del NIST, el organismo de estándares de Estados Unidos. Los dos solo se enlazan. El caso, los códigos y las horas son inventados.
