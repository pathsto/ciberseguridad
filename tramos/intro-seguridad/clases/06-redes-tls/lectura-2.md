# La huella de un envío (8 min)

La decisión de este bloque es **qué dato podés copiar en un informe como observado**. Vamos a acercarnos a una de esas líneas de números.

Imaginá una balanza que manda una etiqueta a una impresora. En nuestro modelo ficticio dividimos lo que viaja en dos partes: instrucciones para llevarlo y datos que se llevan. Una dirección IP identifica un punto de red en este dibujo. El protocolo TCP organiza una comunicación entre dos extremos; en su cabecera hay dos números, llamados **puertos**, uno de origen y otro de destino. Ayudan a distinguir comunicaciones. No son nombres de personas.

Llamamos **payload de TCP** (la carga) a los datos que siguen a esa cabecera. Un paquete incluye más que el payload. Contar el paquete entero no es contar solo esos datos. En este modelo cada fila contiene un payload completo para una prueba. No adoptes esa equivalencia como regla para otras redes.

> **Referencia:** W. Eddy (ed.), [RFC 9293, §3.1](https://www.rfc-editor.org/rfc/rfc9293.html), [IETF Trust](https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/). Solo enlace, sin reproducción. Esquema y ejemplo propios.

## Leer una fila

Un byte es una unidad de datos. En la tabla, cada grupo de dos signos representa un byte. Por ejemplo, en nuestro código de letras, M vale `4d`, A vale `41` y R vale `52`. La palabra MAR ocupa tres bytes: `4d 41 52`. Cambiar la manera de escribirlos no los oculta.

| Fila | Origen | Destino | Payload completo |
| --- | --- | --- | --- |
| X | 127.0.0.1:51111 | 127.0.0.2:55000 | 4d 41 52 |
| Y | 127.0.0.1:51112 | 127.0.0.2:55000 | 52 41 4d |

Leé cada dirección hasta los dos puntos y el puerto después. En una hoja, copiá las filas sin el payload. Rodeá lo que permite distinguirlas. Después restituí los bytes uno a uno y numeralos desde la izquierda. Marcá la posición de cada letra. Una coincidencia literal pide los mismos bytes, contiguos y en el mismo orden.

Completá de memoria: «El destino y la cantidad coinciden, pero para informar que vi MAR en ambas necesitaría…». Al volver a la tabla, comprobá tu razón con la primera posición que difiere. Separá una segunda cuestión: si el receptor reconstruyó MAR, ¿dónde buscarías la constancia? Guardá tu frase para el chequeo.

> **Fuente:** Electronic Frontier Foundation, [Por qué los metadatos son importantes](https://ssd.eff.org/es/module/por-qu%C3%A9-los-metadatos-son-importantes), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptación: síntesis y casos didácticos propios.
