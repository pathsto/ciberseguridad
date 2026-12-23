# Qué se retira, y desde dónde

Para comparar con tu tabla de la lectura 2: `reloj-12` se acepta con la lista vigente, porque su número no está. Con la vencida se rechaza, aunque esté en regla: la mesa ya no sabe. `reloj-07` con la lista del lunes se acepta, y ese es el hueco.

## Revoca quien firmó

Cada autoridad lleva la cuenta de lo que firmó ella. `norte` puede revocar relojes. No puede revocarse a sí misma de un modo que sirva: quien le robó la clave puede firmar con ella una lista limpia, sin ningún renglón.

| Se expuso la clave de | Quién lo retira | Qué más cae |
| --- | --- | --- |
| `reloj-07` | `norte`, en su lista | Nada: los otros relojes siguen |
| `norte` | `raiz`, en la suya | Todos los relojes que firmó `norte`, también los sanos |
| `raiz` | Nadie por encima: hay que sacarla de cada mesa | Todo lo que cuelga de ella |

La segunda fila tiene una trampa. `-crl_check` mira la lista **solo para el certificado final**. Si la raíz revocó a `norte`, una mesa con esa opción no se entera. Para mirar toda la cadena está **`-crl_check_all`**, que necesita una lista de cada autoridad: la de `norte`, para el reloj, y la de `raiz`, para `norte`.

La tabla explica también por qué hay una intermedia. La clave que se usa todas las semanas es la que más riesgo corre, y conviene que la pueda retirar otra.

## En qué piso está la falla

Cuando `openssl verify` rechaza, dice a qué profundidad (*depth*) encontró el problema. El 0 es el certificado que le diste, el 1 es quien lo firmó, el 2 es quien firmó a ese:

```text
CN = norte
error 23 at 1 depth lookup: certificate revoked
error reloj-07.crt: verification failed
```

El nombre del archivo es `reloj-07.crt`, y el revocado es `norte`. Reemplazar el reloj no arregla nada.

## Volver a dar confianza

Revocado `reloj-07`, el palomar recupera el aparato y quiere competir. Hace falta un **par de claves nuevo** y un certificado nuevo. Si `norte` firmara otro certificado para la misma clave, tendría otro número de serie, no estaría en la lista, y quien copió la clave volvería a entrar.

## Lo que ya estaba firmado

El reloj había firmado tres planillas antes del robo. ¿Siguen valiendo? La lista dice desde cuándo está revocado, y la planilla trae una hora. Pero esa hora la escribió el reloj: quien tiene su clave puede escribir la que quiera.

Si la mesa había recibido las planillas antes del robo y anotó cuándo, tiene una prueba que no depende del reloj. Si llegan después, con fecha de antes, la firma sola no alcanza. Con `-crl_check`, OpenSSL no hace esa diferencia: el certificado revocado se rechaza siempre.

## Lo que un certificado no dice

Un certificado en regla dice que `norte` unió ese nombre con esa clave, con esos límites, y que en la lista que miraste no figura como revocado. No dice que la planilla sea cierta, ni que la paloma haya llegado. Tampoco que quien te muestra el certificado sea su dueño: es público y cualquiera lo copia. Eso lo muestra una firma hecha con la clave privada.

## Para decidir sin ayuda

Caso ficticio. Una empresa de excursiones en globo firma con certificados los partes de cada vuelo. La raíz está guardada en una caja. Hay dos intermedias, `valle` y `costa`, y cada una firmó 40 equipos. La computadora de `valle` estuvo una semana en manos de un desconocido. Nadie sabe si copió la clave. Los programas que reciben los partes usan `-crl_check`.

Antes del chequeo, escribí qué revocarías, quién lo firma, qué cambiarías en los programas y qué les pasa a los 80 equipos. La lectura no lo resuelve.

## Para llevarte

- Un certificado vale por quien lo firmó y por los límites que le puso. Los hace valer quien verifica.
- Revocar es publicar un aviso firmado. Quien no lo mira, o mira uno viejo, sigue aceptando.
- Que falte la lista no dice nada del certificado. Qué se hace en ese caso se decide antes.
- Revoca quien firmó: un reloj, la intermedia; la intermedia, la raíz; y la raíz se saca de cada lugar que confía en ella.

> **Fuente:** que `-crl_check` mira el certificado final y `-crl_check_all` toda la cadena, de [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). Cómo se cuenta la profundidad, de «Diagnostics» en [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/). Que se revoca cuando la clave se expuso o se sospecha, y que la lista nombra números de serie, del §3.3 del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). Solo se enlazan. El caso, las tablas y lo que se sigue de quién tiene cada clave son propios; la salida es del laboratorio de esta clase.
