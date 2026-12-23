# Quién pide el plazo y a quién obliga

## Dos palabras que no son lo mismo

El NIST, el organismo de estándares de Estados Unidos, publicó en octubre de 2026 el IR 8547, con un calendario para dejar la clave pública anterior a la poscuántica. Usa dos palabras con un sentido preciso:

- **Desaconsejado** (*deprecated*): se puede usar, pero hay un riesgo. Quien es dueño de los datos lo examina y decide si sigue.
- **Prohibido** (*disallowed*): ya no se permite para ese uso.

El calendario es el mismo para RSA, Diffie-Hellman y las curvas elípticas, sea para acordar claves o para firmar:

| Desde | Qué cambia |
| --- | --- |
| Después de 2030 | Desaconsejado |
| Después de 2035 | Prohibido **en las normas del NIST** |

El algoritmo no deja de funcionar en 2036. Lo que se termina es el permiso de quien sigue esas normas. Y que hoy no esté desaconsejado no quiere decir que no tenga riesgo: ya viste que lo que se graba hoy se puede abrir después.

## Las fechas también envejecen

El 3 de diciembre de 2026 el NIST pidió apurar el cambio y anunció que pronto va a publicar un calendario **más exigente**. Al escribir esta clase, el 23 de diciembre, no encontramos que lo haya publicado. Por eso la práctica empieza por mirar si las fechas cambiaron.

## A quién obliga cada uno

| Quién | Qué pide | A quién obliga |
| --- | --- | --- |
| NIST, IR 8547 | El calendario de arriba | A los organismos federales de Estados Unidos. Sus sistemas más importantes tienen plazos anteriores: fines de 2030 para acordar claves y fines de 2031 para firmar |
| NSA, aviso de diciembre de 2026 | Hacer un inventario y apurar el cambio | Se dirige a los sistemas de seguridad nacional de ese país, a su Departamento de Guerra y a las empresas que lo proveen |
| OWASP, guía poscuántica | Retirar P-256 ya, entre otras cosas | A nadie por sí sola: es la recomendación de una comunidad |

Para el equipo del valle, que no es nada de eso, las tres son una **referencia**. Se vuelven obligación si una ley, un contrato o un cliente las exige.

«No me obliga» no es lo mismo que «no me importa». Si una fuente seria pide un plazo más corto, se anota: qué pide, quién lo pide, a quién obliga y qué decidís vos.

## Un caso resuelto: dos fuentes, un algoritmo

El sitio web del museo local muestra un certificado firmado con ECDSA, sobre la curva P-256. Un certificado es un archivo firmado que dice de quién es la clave pública del sitio. No oculta nada. ¿Qué se escribe?

1. **La regla.** Es clave pública anterior a la poscuántica y no cifra nada: firma. Va a **planificar**.
2. **Quién pide menos plazo.** OWASP pide retirar P-256 ya. No obliga al museo.
3. **La decisión.** El certificado se renueva cada 90 días. El museo pone fecha en la próxima renovación y nombra a quien lo hace.

«Planificar» fija lo **último** que se puede esperar, no lo mínimo. Si cambiar es barato, se adelanta.

¿Cambiarlo por qué? Lo mejor es ML-DSA. Si el programa todavía no lo acepta, un puente es P-384, que OWASP deja como alternativa. Es **por ahora**. P-384 también es una curva elíptica, no es poscuántica y tiene las mismas fechas en el calendario.

## Quién lo dice y cómo lo sabe

Una noticia sobre un algoritmo pasa por muchas manos. Antes de anotarla, preguntá qué hace la fuente:

| La fuente… | Cómo suena | Qué podés escribir |
| --- | --- | --- |
| **Afirma** | «Encontramos», «vamos a publicar» | «X afirma que…». Si no muestra la prueba, decilo |
| **Deduce** | «Esto sugiere», «probablemente» | «X deduce, a partir de Y, que…» |
| **Recomienda** | «Retiren», «no usen» | «X recomienda…». Una recomendación puede ser prudencia: no prueba que algo esté roto |
| **No lo dice** | Lo dijo quien te lo contó | Nada, hasta encontrar quién lo dijo |

Un ejemplo de 2011: el RFC 6151 dice que MD5 ya no sirve donde importan las colisiones, como en una firma, y que sacarlo de HMAC no es urgente. Quien resume «MD5 está roto» pierde la mitad. Quien resume «no hay apuro con MD5», también. El mismo texto agrega que un diseño nuevo no debería usar HMAC-MD5.

## Para completar

La primera fila está resuelta. Completá las otras con la regla de la lectura 1:

| Uso | Decisión | Por qué |
| --- | --- | --- |
| Clave acordada con ECDH P-384, para mandar informes secretos hasta 2040 | Reemplazar ya | Es clave pública anterior a la poscuántica y el secreto pasa de 2030. Que sea P-384 no cambia nada |
| Ed25519 firma el boletín mensual, que es público | … | … |
| Clave acordada con `X25519MLKEM768`, para mandar informes secretos hasta 2040 | … | … |

> **Fuente:** las definiciones, el calendario y los plazos anteriores de los sistemas federales más importantes, de los §§4 y 4.1 y las tablas 2 y 4 del [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), de Dustin Moody y colegas, NIST. El anuncio, del [comunicado del 3 de diciembre](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) del NIST. A quién se dirige el aviso de la NSA, de la nota 1 y la página 7 de la [copia de la American Hospital Association](https://www.aha.org/system/files/media/file/2026/12/national-security-agency-cybersecurity-advisory-immediate-actions-to-push-toward-post-quantum-december-2026.pdf): no pudimos comparar esa copia con el original. Los tres son de dominio público en Estados Unidos. Retirar P-256 y usar P-384 como alternativa clásica, de la etapa 2 de [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). MD5, del comienzo del §2 del [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html), que solo se enlaza. Cambios: paráfrasis en español. El caso y las tablas son propios.
