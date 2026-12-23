# Dos tokens para dos preguntas

## Entrar sin una contraseña nueva

Caso ficticio. Una federación de remo tiene una aplicación web, `botes`, para reservar embarcaciones. Nadia toca «Entrar con la cuenta de la federación». Pasa a otra página, pone ahí su contraseña, vuelve a `botes` y ya está adentro. `botes` nunca vio esa contraseña.

A esto se le dice **identidad federada**: una aplicación acepta lo que otro servicio afirma sobre quién sos. Hay tres partes:

| Parte | En el caso | Qué hace |
| --- | --- | --- |
| La persona | Nadia, con su navegador | Quiere entrar |
| La **aplicación** (*client*) | `botes` | Necesita saber quién entró |
| El **proveedor de identidad** (*identity provider*) | `https://entrada.example/remo` | Conoce la cuenta de Nadia y comprueba que sea ella |

Las reglas de esa conversación están en **OpenID Connect**, que se apoya en otra norma, **OAuth 2.0**. Las direcciones que terminan en `.example` están reservadas para ejemplos: no llevan a ningún lado.

## Lo mínimo de HTTP

**HTTP** es la forma en que el navegador y un sitio se hablan. El navegador manda un **pedido** y el sitio contesta con una **respuesta**. Alcanza con saber tres cosas:

- Una respuesta puede ser una **redirección**: «andá a esta otra dirección». El navegador va solo. Así pasa Nadia de `botes` al proveedor y vuelve.
- La dirección puede llevar datos, como `?codigo=8f2c`. Los ve el navegador, y pueden quedar en su historial.
- HTTP no recuerda quién hizo el pedido anterior. Para eso, el sitio le da al navegador una **cookie**, un dato que vuelve en cada pedido. Con ella el sitio reconoce la **sesión**: «este es el navegador de recién».

`botes` y el proveedor también pueden hablarse **directo**, de servidor a servidor, sin pasar por el navegador de Nadia.

## Qué vuelve del proveedor

Un **token** es un texto que el proveedor entrega y que otro programa va a aceptar o rechazar. Por el navegador vuelve solo un **código** de un solo uso, que no dice quién entró. `botes` se lo manda directo al proveedor, y ahí recibe dos tokens:

| | Token de identidad (*ID token*) | Token de acceso (*access token*) |
| --- | --- | --- |
| Pregunta que contesta | ¿Quién entró? | ¿Qué se puede pedir con esto? |
| Quién lo lee y decide | La aplicación | La **API**: el servicio que guarda los datos |
| Para qué lo usa `botes` | Para abrir la sesión de Nadia | Para adjuntarlo cuando le pide reservas a la API |

Los dos vienen del mismo proveedor. A veces los dos tienen la misma forma y llevan casi los mismos campos. Lo que cambia es para qué se hicieron.

## Un caso resuelto

`botes` tiene los dos tokens de Nadia. ¿Cuál va en cada momento?

1. **Mostrar «Hola, Nadia» y abrir su sesión.** Hay que saber quién entró: el de identidad.
2. **Pedirle a la API las reservas de Nadia.** Hay que mostrar un permiso: el de acceso. La API lo comprueba en cada pedido.
3. **Mandarle a la API el de identidad, porque «también dice Nadia».** No. Dice quién entró, y no que alguien haya dado permiso para leer reservas.
4. **Abrir la sesión con un token de acceso.** Tampoco. Muestra que alguien puede pedir ciertos datos. No se hizo para contarle a `botes` quién está del otro lado de la pantalla.

La norma de OAuth dice, además, que el token de acceso suele ser opaco para la aplicación: ella lo lleva, y quien lo interpreta es la API.

Antes del chequeo, tapá la última tabla y decí de memoria qué pregunta contesta cada token y quién decide con él.

> **Fuente:** que el token de acceso representa un permiso con alcance y duración, y que suele ser opaco para la aplicación, del §1.4 del [RFC 6749](https://www.rfc-editor.org/rfc/rfc6749.html). Que la API comprueba en cada pedido si el token era para ella, del §2.3 del [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html). Los pasos y el token de identidad, de los §§2 y 3.1.1 de [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html). Las tres normas solo se enlazan; el texto es propio. Las redirecciones y las cookies, de [Redirections in HTTP](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Redirections) y [Cookies HTTP](https://developer.mozilla.org/es/docs/Web/HTTP/Guides/Cookies), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen con palabras y ejemplo propios.
