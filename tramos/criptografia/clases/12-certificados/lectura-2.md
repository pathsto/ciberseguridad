# Retirar la confianza

## El reloj robado

Caso ficticio, sigue la Liga. El certificado de `reloj-07` vale un año. En el segundo mes, alguien abre el palomar y se lleva el reloj. Con él se puede firmar una planilla con cualquier hora.

El certificado sigue diciendo lo mismo: la firma de `norte` está bien y la fecha no venció. Tampoco se puede ir a buscar. Hay copias en todas las mesas que lo recibieron, y quien tiene el reloj tiene una.

Lo que `norte` puede hacer es avisar. **Revocar** es anular un certificado antes de su fecha.

## Una lista firmada

La forma clásica de avisar es la **lista de revocación** (*certificate revocation list*, CRL). Esta es real, del laboratorio, recortada:

```text
Issuer: CN = norte
Last Update: Dec 23 18:21:41 2026 GMT
Next Update: Dec 30 18:21:41 2026 GMT
Revoked Certificates:
    Serial Number: 0886493B2C4B56AE0622B5C985CA7F468AE267C6
        Revocation Date: Dec 23 18:21:41 2026 GMT
            X509v3 CRL Reason Code:
                Key Compromise
```

- **Quién la firma:** la misma autoridad que firmó el certificado. Por eso la lista puede llegar por un camino que no es de confianza. Si alguien borra un renglón, la firma no pasa.
- **Qué nombra:** el **número de serie** del certificado. No nombra el reloj ni la clave.
- **Cuándo:** la fecha en que se hizo y la fecha para la que promete la próxima.
- **Por qué:** el motivo. `Key Compromise` dice que la clave privada pudo quedar en otras manos.

## El certificado no se entera

Nada de esto cambia el archivo `reloj-07.crt`. El aviso está en otro archivo, y **solo sirve si quien verifica lo mira**. `openssl verify` no lo mira si no se lo piden. La opción es `-crl_check`, y la lista se le da con `-CRLfile`.

| La mesa | Qué contesta sobre `reloj-07`, ya revocado |
| --- | --- |
| No pide mirar listas | `OK` |
| Pide, y tiene la lista nueva | Error 23, `certificate revoked` |
| Pide, y no tiene ninguna lista | Error 3, `unable to get certificate CRL` |

La primera fila no es una falla del programa. Contestó lo que se le preguntó: si la cadena llega a la raíz, con los límites y las fechas en orden.

## Un caso resuelto: la lista falta

La mesa pide mirar la lista, el archivo no está y aparece el error 3. ¿Está revocado el reloj?

1. **Qué dice el error:** que no se encontró una lista para mirar.
2. **Qué no dice:** nada sobre el reloj. Uno en regla da el mismo error.
3. **Qué se hace:** con `-crl_check`, OpenSSL **rechaza**. Ante la duda, no deja pasar. La Liga paga un precio: el día que nadie pueda conseguir la lista, no se acepta ninguna planilla.

La otra política es dejar pasar si la lista falta. También tiene su precio: quien robó el reloj solo necesita que la mesa no consiga la lista. Hay que elegir una de las dos a propósito, y no descubrirla el día de la carrera.

## La lista de ayer

Queda un hueco que ninguna opción cierra. `norte` publicó una lista el lunes, que vale hasta el lunes siguiente. El martes roban el reloj, y `norte` publica otra. Una mesa que se quedó con la del lunes tiene una lista **verdadera, firmada y vigente**, que no nombra a `reloj-07`. Lo acepta.

El RFC 5280 lo dice de frente: con listas, un aviso puede tardar en llegar tanto como el plazo entre una lista y la siguiente. Se achica publicando más seguido, con listas que valgan menos, y haciendo que la mesa busque la nueva antes de que venza la vieja. Hay otros métodos que preguntan en línea por cada certificado. Tardan menos en enterarse y exigen confiar en quien contesta.

## Para completar

Todas las mesas usan `-crl_check` y tienen la raíz y el certificado de `norte`. La primera fila está resuelta. Completá las otras:

| Reloj | Lista de `norte` que tiene la mesa | Resultado y por qué |
| --- | --- | --- |
| `reloj-07`, revocado el martes | La del miércoles, vigente | Se rechaza: su número está en la lista |
| `reloj-12`, en regla | La del miércoles, vigente | … |
| `reloj-12`, en regla | La del mes pasado, vencida | … |
| `reloj-07`, revocado el martes | La del lunes, todavía vigente | … |

> **Fuente:** qué es una lista, que nombra números de serie, que puede viajar por medios que no son de confianza y que el aviso tarda hasta el plazo entre listas, del §3.3 del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html); los motivos, de su §5.3.1. Qué hacen `-crl_check` y `-CRLfile`, de [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/) y [openssl-verify](https://docs.openssl.org/3.5/man1/openssl-verify/). Solo se enlazan. La lista es una salida del laboratorio de esta clase; el caso y las tablas son propios.
