# Tres comprobaciones, y las tres tienen que pasar

## Lo que hace el cliente

El servidor manda su certificado. Antes de mandar un solo byte del pedido, el cliente se hace tres preguntas:

| Comprobación | Pregunta | Con qué la contesta |
| --- | --- | --- |
| **Autoridad** | ¿Lo firmó alguien en quien confío? | Su propia lista de autoridades |
| **Fecha** | ¿Vale hoy? | Las dos fechas del certificado y **su propio reloj** |
| **Nombre** | ¿Es para el nombre que pedí? | El nombre que **pidió** y los que trae el certificado |

Mirá la última columna. Buena parte de la respuesta no está en el certificado: está en el cliente. Por eso el mismo servidor puede ser aceptado por un cliente y rechazado por otro.

Hay una comprobación más que esta clase no practica: si la autoridad **revocó** el certificado, es decir, si lo anuló antes de su fecha, por ejemplo porque alguien obtuvo la clave privada. El cliente del laboratorio no la hace. Por eso acá «acepta» quiere decir que pasaron estas tres, no que nadie haya anulado el certificado.

## Autoridad: armar una cadena

Cada cliente trae una lista de autoridades de partida, sus **anclas de confianza** (*trust anchors*). La lista viene con el sistema, con el navegador o con el programa. El cliente tiene que llegar desde el certificado hasta una de ellas, firma por firma. Esa es la **cadena**.

Muchas veces hay un paso intermedio: la autoridad de la lista firmó a otra, y esa otra firmó al servidor. Entonces el servidor tiene que mandar también el certificado del medio. Si se olvida, la cadena queda cortada, y el cliente da el mismo error que con una autoridad desconocida.

## Nombre: qué cubre y qué no

El cliente compara **el nombre que pidió** con los del campo `subjectAltName`. No usa la dirección que le dio DNS ni otro nombre que aparezca en el medio.

- Se compara parte por parte, entre puntos, y no importan las mayúsculas.
- Un **comodín** (*wildcard*) como `*.remo.test` cubre **una sola parte**, la primera. Cubre `turnos.remo.test`. No cubre `remo.test` ni `hoy.turnos.remo.test`.
- Si pediste una dirección IP, tiene que estar escrita en el certificado como dirección. Un nombre no la cubre, aunque lleve a esa dirección.

## Un caso resuelto

El cliente pide `fotos.remo.test`. Confía solo en la «Autoridad de prueba del club» y su reloj dice 23 de diciembre de 2026. El servidor presenta este certificado:

```text
subject=CN = servidor de prueba
issuer=CN = Otra autoridad de prueba
notBefore=May  1 00:00:00 2024 GMT
notAfter=Jul 31 23:59:59 2024 GMT
    DNS:fotos.remo.test
```

1. **Autoridad.** `issuer` dice quién lo firmó: «Otra autoridad de prueba», que no está en la lista. **Falla.** (Si nombrara a la del club, tampoco alcanzaría: `issuer` es solo un texto, y el cliente comprueba además la firma.)
2. **Fecha.** Venció el 31 de julio de 2024. **Falla.**
3. **Nombre.** Se pidió `fotos.remo.test`, y está. Pasa. Lo que dice `subject` no cuenta para esto.

Fallan dos. ¿Qué muestra el cliente?

```text
RECHAZADO: error 20, unable to get local issuer certificate
```

**Una sola.** Este cliente informa la primera falla que encuentra y corta. El mensaje dice qué comprobación falló; no dice que las otras hayan pasado. Cuál aparece primero no está garantizado: otro programa, u otra versión de este, puede nombrar la fecha.

Si arreglás solo la autoridad, y el club firma otro con las mismas fechas, aparece la que faltaba:

```text
RECHAZADO: error 10, certificate has expired
```

**Comprobación:** antes de pedir un certificado nuevo, revisá las tres cosas, no solo la que dice el error.

## Para completar

En todas, el cliente confía solo en la autoridad del club. La primera fila está resuelta. Completá las otras con **todas** las comprobaciones que fallan, o «acepta»:

| Pide | El certificado nombra a | Lo firmó | Hoy | Vence | Decisión y por qué |
| --- | --- | --- | --- | --- | --- |
| `fotos.remo.test` | `mareas.remo.test` | club | 5 de mayo | 9 de mayo | Nombre: el pedido no está en el certificado |
| `fotos.remo.test` | `*.remo.test` | club | 5 de mayo | 9 de mayo | … |
| `fotos.sur.remo.test` | `*.remo.test` | otra | 5 de mayo | 9 de mayo | … |
| `FOTOS.remo.test` | `fotos.remo.test` | club | 5 de mayo | 4 de mayo | … |

> **Fuente:** las comprobaciones de firma y fecha, de los §§4.1.2.5 y 6.1.3 del [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html); la revocación, de sus §§3.3 y 6.1.3. Que el cliente del laboratorio no la mira, de `VERIFY_DEFAULT` en la documentación del módulo [ssl](https://docs.python.org/es/3/library/ssl.html) de Python. La comparación de nombres, de los §§2, 6.1.1, 6.2 y 6.3 del [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html). La cadena que manda el servidor, del §4.5.1 del [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html); las anclas de confianza, del manual [openssl-verification-options](https://docs.openssl.org/3.5/man1/openssl-verification-options/). Todos solo se enlazan. El certificado y los errores son salidas del laboratorio de esta clase, en Ubuntu 24.04; la tabla es propia.
