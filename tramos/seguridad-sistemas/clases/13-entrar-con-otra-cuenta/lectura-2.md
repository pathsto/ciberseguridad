# Quién lo hizo y para quién

## Un token por dentro

El token de identidad es un **JWT** (*JSON Web Token*): tres partes separadas por puntos.

```text
eyJhbGciOiJFUzM4NCIs… . eyJpc3MiOiJodHRwczov… . 6rRl4zCTfbnF…
      cabecera                  campos               firma
```

Las dos primeras parecen cifradas y no lo están. Es texto escrito con otro alfabeto, **base64url**, y cualquiera lo da vuelta sin ninguna clave. Adentro dice esto:

```text
cabecera   alg    ES384
           typ    JWT
campos     iss    https://entrada.example/remo
           sub    r-2071
           aud    botes
           exp    2027-01-22 18:52 UTC
           nonce  4T3G0Ym8-IFn3cyc
```

En inglés, a cada campo se le dice *claim*, «afirmación». Es un buen nombre: el token **afirma** algo, y falta saber si creerle.

## La firma

El proveedor firma la cabecera y los campos con su **clave privada**, que tiene solo él. La aplicación comprueba con la **clave pública**, que puede ver cualquiera. Si alguien cambia una letra, la firma no pasa. Si alguien arma un token idéntico y lo firma con otra clave, tampoco.

La clave pública y el emisor que se espera salen de la **configuración** de la aplicación. Si salieran del token, quien lo escribe elegiría también con qué se lo comprueba.

`ES384` es el algoritmo: una firma con la curva P-384. Es la que usamos **por ahora**, porque la biblioteca de Debian 13 para tokens no trae una firma poscuántica. P-384 no lo es, y habrá que reemplazarla. La aplicación fija qué algoritmo acepta: no usa el que diga la cabecera.

## Los cuatro campos que siguen

Que la firma pase dice qué clave lo firmó. Falta esto:

| Campo | Pregunta | Qué frena |
| --- | --- | --- |
| `iss`, emisor (*issuer*) | ¿Lo emitió la organización que espero? | Un token de otra organización |
| `aud`, destinatario (*audience*) | ¿Se hizo para mí? | Un token que recibió otra aplicación |
| `exp`, vencimiento (*expiration*) | ¿Todavía vale? | Un token viejo |
| `sub`, sujeto (*subject*) | ¿De quién habla? | No frena nada: es la respuesta |

El **emisor** hace falta aunque la firma pase. Un mismo proveedor puede atender a varias organizaciones y firmar para todas con la misma clave. Se compara completo: `https://entrada.example/remo` no es `https://entrada.example/remo-juvenil`.

El **destinatario** puede venir como texto, `"botes"`, o como lista, `["botes"]`. Las dos formas valen. Si la lista nombra también a una aplicación en la que `botes` no confía, OpenID Connect manda rechazarlo.

## Un caso resuelto

A `botes` le llega este token. La firma pasa con la clave del proveedor.

```text
iss  https://entrada.example/remo
sub  r-2071
aud  regatas
exp  dentro de 20 minutos
```

1. **¿Quién lo hizo?** El proveedor: la firma pasa y el emisor es el esperado.
2. **¿Sigue vigente?** Sí.
3. **¿Para quién es?** Para `regatas`, otra aplicación de la federación. **Se rechaza.**

El token es auténtico, y lo que dice de Nadia puede ser cierto. Pero Nadia entró en `regatas`. Si `botes` lo aceptara, quien maneje `regatas` tendría en la mano un token que `botes` da por bueno por cada persona que pasó por ahí.

## Una excepción que vas a leer en la norma

OpenID Connect permite una cosa que sorprende: si la aplicación recibió el token de identidad **directo del proveedor**, por una conexión TLS, puede apoyarse en esa conexión en lugar de comprobar la firma. En esta clase la comprobamos siempre. Así la comprobación no depende de por dónde llegó el token.

## Para completar

`botes` espera a `https://entrada.example/remo`. Son las 15:00. La primera fila está resuelta. Completá las otras:

| Firma | `iss` termina en | `aud` | `exp` | ¿Se acepta? ¿Qué campo decide? |
| --- | --- | --- | --- | --- |
| Pasa | `/remo` | `botes` | 14:20 | No: `exp`. Venció hace 40 minutos |
| Pasa | `/vela` | `botes` | 15:30 | … |
| No pasa | `/remo` | `botes` | 15:30 | … |
| Pasa | `/remo` | `["botes"]` | 15:10 | … |

> **Fuente:** la lista de comprobaciones, la regla sobre otros destinatarios y la excepción de la conexión directa, del §3.1.3.7 de [OpenID Connect Core 1.0](https://openid.net/specs/openid-connect-core-1_0.html). Que `aud` puede ser un texto o una lista y que desde el momento de `exp` el token no se acepta, de los §§4.1.3 y 4.1.4 del [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html). Que la clave tiene que ser del emisor, del §3.8 del [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html). Las tres solo se enlazan. Que hay que apurar el paso a la criptografía poscuántica, del [aviso del NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) del 3 de diciembre de 2026, dominio público en Estados Unidos; elegir P-384 mientras tanto es decisión de este tramo. El caso y los ejemplos son propios.
