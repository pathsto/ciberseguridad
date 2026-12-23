# De qué intento y de qué tipo

Para comparar con tu tabla de la lectura 2: la segunda no se acepta, por `iss`. La tercera tampoco, por la firma: lo que digan los campos no cuenta. La cuarta se acepta.

## El nonce: ¿es la respuesta a este intento?

Un token puede estar bien firmado, ser para `botes` y seguir vigente, y no ser la respuesta a lo que está pasando ahora. Puede ser el de un ingreso de hace diez minutos, copiado y vuelto a mandar.

Para notarlo, la aplicación inventa un valor al azar en cada intento de ingreso, el **nonce**:

1. Lo guarda en la sesión del navegador.
2. Lo manda al proveedor junto con el pedido.
3. El proveedor lo copia, sin tocarlo, adentro del token de identidad.
4. La aplicación compara el del token con el que guardó. Si falta o es otro, rechaza.

El valor lo pone quien pregunta. Si lo pusiera el proveedor, la aplicación no tendría con qué compararlo.

## El tipo: ¿para qué se hizo?

Muchas veces el destinatario alcanza para separar los dos tokens: el de identidad es para la aplicación y el de acceso, para la API. Pero acá la API de reservas también se llama `botes`. Los dos traen `aud` igual a `botes` y el mismo emisor, y están firmados con la misma clave.

Los distingue la cabecera. Un token de acceso en formato JWT, según el RFC 9068, lleva `typ` en `at+jwt`. El de identidad suele traer `JWT`, o no traer `typ`: el campo es opcional.

Un detalle: esos nombres no distinguen mayúsculas, y la norma admite también la forma larga, `application/at+jwt`. Un programa que busca exactamente `at+jwt` deja pasar `at+JWT`. Es más firme decir qué se acepta (`JWT`, o nada) y rechazar todo lo demás.

## Lo que hace la biblioteca y lo que no

**PyJWT** es una biblioteca de Python que comprueba tokens. Hace lo que se le pide, y se calla lo que no se le pidió:

| Comprobación | ¿La hace PyJWT? |
| --- | --- |
| Firma, con el algoritmo de la lista | Sí |
| `iss` y `aud` | Sí, si se le dice cuáles se esperan |
| `exp` | Sí, **si el token lo trae**. Sin `exp`, pasa, salvo que se lo pida como obligatorio |
| `nonce` | No. No sabe qué mandaste |
| `typ` | No lo compara |

Que la biblioteca no dé un error quiere decir que pasó **lo que se le pidió**.

## Después de aceptar

Con todo en orden, la aplicación sabe quién entró. Quedan tres cosas que el token no resuelve:

- **Qué ficha abrir.** Lo que identifica a una persona es el par `iss` y `sub`. La norma promete que ese par no se le vuelve a dar a otra. Con el correo o el nombre no promete nada: pueden cambiar o pasar a otra persona.
- **Qué puede hacer.** Que Nadia haya entrado no dice que pueda borrar reservas ajenas. Eso lo decide la aplicación.
- **Qué pasó después.** Esta comprobación no le pregunta nada al proveedor. Si a Nadia le cierran la cuenta a las 15:05, un token emitido a las 15:04 se acepta igual en ese intento, mientras no venza.

## Para decidir sin ayuda

Caso ficticio. Un taller de restauración de relojes de torre usa una aplicación, `campanario`, que comprueba firma, algoritmo, emisor, destinatario y vencimiento. No compara el nonce ni el tipo. Su API de planos se llama `planos`, y los tokens de acceso salen con ese destinatario.

Alguien propone en la reunión: «agreguemos solo el tipo; el nonce no suma nada, porque el token vence en cinco minutos».

Antes del chequeo, escribí qué frena hoy a un token de acceso en `campanario`, qué queda abierto durante esos cinco minutos y qué agregarías primero. La lectura no lo resuelve.

## Para llevarte

- El token de identidad dice quién entró. El de acceso permite pedir algo. Uno no reemplaza al otro.
- Aceptar un token es comprobar quién lo firmó, qué organización lo emitió, para quién es, hasta cuándo vale, a qué intento responde y de qué tipo es.
- Lo que se espera sale de la configuración y de la sesión, no del token.
- Una biblioteca comprueba lo que se le pide. Lo que falta lo compara tu programa.

> **Fuente:** el nonce y qué hacer si falta o no coincide, de los §§2 y 3.1.3.7 de [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html); que solo `iss` y `sub` juntos identifican a la persona, de su §5.7. El tipo `at+jwt` y su forma larga, de los §§2.1 y 4 del [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html). Que `typ` es opcional y no distingue mayúsculas, del §5.1 del [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html). Que las reglas para cada clase de token tienen que excluirse entre sí, del §3.12 del [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html). Lo que comprueba PyJWT, de sus [ejemplos de uso](https://pyjwt.readthedocs.io/en/stable/usage.html) y del laboratorio de esta clase. Todas solo se enlazan. Los casos son propios.
