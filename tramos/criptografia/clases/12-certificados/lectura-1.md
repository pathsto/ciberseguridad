# Quién puede firmar

## El reloj del palomar

Caso ficticio. Una liga organiza carreras de palomas mensajeras. En cada palomar hay un reloj que anota a qué hora volvió cada una y **firma** la planilla. La mesa de la Liga recibe las planillas de cientos de relojes que nunca vio.

Un recordatorio de la clase 11. Una firma digital usa dos claves que se crean juntas: con la **privada** se firma y con la **pública** se comprueba. La privada queda adentro del reloj. La pública se reparte.

Una firma que pasa dice que la hizo quien tiene la privada de esa pareja. No dice de quién es la pareja. Para eso está el **certificado**: un documento corto que une un **nombre** (`reloj-07`) con una **clave pública**, y que lleva la firma de alguien que responde por esa unión. Ese alguien es una **autoridad** (*certificate authority*, CA).

En la clase 11, la clave salía de una lista que el agente ya tenía. Con cientos de relojes, mantener esa lista en cada mesa es mucho trabajo. Con certificados, la mesa necesita confiar en una autoridad y saber comprobar qué firmó.

## Una cadena de tres

La Liga usa tres escalones:

| Certificado | Lo firmó | Para qué está |
| --- | --- | --- |
| `raiz` | `raiz`, a sí misma | Es el punto de partida. Su clave se guarda apagada y se usa pocas veces al año |
| `norte` | `raiz` | Firma los relojes de la zona norte, todas las semanas |
| `reloj-07` | `norte` | Firma planillas |

Como nadie responde por la raíz, la mesa la tiene guardada de antemano y la recibió por otro camino. A eso se le dice **ancla de confianza** (*trust anchor*). `norte` es una autoridad **intermedia**: si algo le pasa a su clave, se la reemplaza sin cambiar la raíz de todas las mesas.

Para aceptar a `reloj-07`, la mesa arma la **cadena**: del reloj a `norte` y de `norte` a la raíz, firma por firma. El reloj tiene que traer el certificado de `norte`. Que venga de afuera no molesta: si no está firmado por la raíz, la cadena no llega.

## Firmar no es tener permiso

`reloj-07` tiene una clave privada. Con ella puede firmar cualquier cosa, también un certificado para `reloj-99`. Esa firma va a estar bien hecha, y la cadena `reloj-99` → `reloj-07` → `norte` → `raiz` llega a la raíz. ¿Entonces cualquiera que reciba un certificado puede repartir otros?

No, porque quien firma escribe también **límites** adentro del certificado. Son tres:

| Límite | En `norte` | En `reloj-07` |
| --- | --- | --- |
| ¿Es una autoridad? | `CA:TRUE` | `CA:FALSE` |
| ¿Cuántas autoridades puede haber debajo? | `pathlen:0`: ninguna | No corresponde |
| ¿Para qué se usa la clave? | Firmar certificados y listas | Firmar datos |

Los dos primeros van en un campo que se llama **basicConstraints**. El tercero, en **keyUsage**. Los escribe la autoridad, no quien pide el certificado, y quedan cubiertos por la firma: si el reloj cambia `FALSE` por `TRUE`, la firma de `norte` deja de pasar.

Estos límites no traban la mano de nadie. El reloj firma igual. Quien los hace valer es **quien verifica**.

## Un caso resuelto

Llega `reloj-99`, firmado por `reloj-07`. La mesa tiene la raíz, y le mandaron los certificados de `norte` y de `reloj-07`.

1. **¿Se llega a la raíz?** Sí, y las tres firmas están bien.
2. **¿Cada uno de los que firmaron podía hacerlo?** `raiz` y `norte` dicen `CA:TRUE`. `reloj-07` dice `CA:FALSE`. **Se rechaza.**
3. **¿Qué cambiaría la decisión?** Que `norte` firmara a `reloj-99`. Una firma más de `reloj-07` no.

## Por qué estas claves son P-384

Para firmar, en este tramo usamos **ML-DSA**, pensado para resistir también a una computadora cuántica grande. En esta clase trabajamos con archivos de OpenSSL, un programa muy usado para hacer certificados. OpenSSL trae ML-DSA desde la versión 3.5, y muchos equipos tienen una anterior: Ubuntu 24.04 viene con la 3.0. Por eso usamos **P-384**, una curva elíptica, **por ahora**.

P-384 **no es poscuántica**: habrá que reemplazarla. El NIST, el organismo de estándares de Estados Unidos, publicó en octubre de 2026 un plazo: desaconseja las firmas de este tipo después de 2030 y deja de permitirlas en sus estándares después de 2035. El 3 de diciembre pidió acelerar el cambio y anunció plazos más exigentes. Al escribir esta clase, el 23 de diciembre, no encontramos que los haya publicado. Las reglas que vas a ver, quién puede firmar y cómo se anula, son las mismas con cualquiera de los dos algoritmos.

Antes del chequeo, tapá las tablas y decí de memoria quién escribe los límites y quién los hace valer.

> **Fuente:** qué dicen `CA`, `pathlen` y el uso de la clave, y que con `CA:FALSE` esa clave no debe usarse para comprobar certificados, de los §§4.2.1.3 y 4.2.1.9 del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html). Cómo se arma la cadena y qué es un ancla, de [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). Desde cuándo OpenSSL trae ML-DSA, de su [registro de cambios](https://github.com/openssl/openssl/blob/master/CHANGES.md). Los tres solo se enlazan. El plazo, del §4.1.1 y la tabla 2 del [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) del NIST, y el pedido de acelerar, de su [comunicado](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security): los dos son de dominio público en Estados Unidos. El caso y las tablas son propios.
