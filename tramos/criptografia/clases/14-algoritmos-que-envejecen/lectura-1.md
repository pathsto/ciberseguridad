# Dónde está, qué protege y hasta cuándo

## Lo que se graba hoy

Caso ficticio. Un equipo de paleontología trabaja en un valle. Encontró lugares con fósiles que va a desenterrar de a poco, durante casi veinte años. Las coordenadas tienen que seguir secretas hasta 2045: si se conocen, alguien puede llegar antes.

El equipo cifra esas coordenadas. Nadie las puede leer hoy. Pero alguien puede **guardar una copia cifrada** y esperar a que aparezca una manera de abrirla. A eso se le dice «cosechar hoy, descifrar después» (*harvest now, decrypt later*).

La manera que más preocupa es una computadora cuántica grande. Podría romper los algoritmos de **clave pública** que más se usan. Hoy no existe ninguna así, y nadie sabe con certeza cuándo va a haber una. Por eso la pregunta útil no es «¿está roto?», sino «¿cuánto tiempo tiene que aguantar?».

Un algoritmo se elige con fecha.

## Tres familias

| Familia | Nombres que vas a encontrar | Frente a una computadora cuántica grande |
| --- | --- | --- |
| Clave pública **anterior** a la poscuántica | RSA, Diffie-Hellman y las curvas elípticas: ECDH, X25519, ECDSA, Ed25519, P-256, P-384 | La rompería |
| Clave pública **poscuántica** | ML-KEM, para acordar claves; ML-DSA y SLH-DSA, para firmar | Se diseñó para resistirla |
| Sin clave pública | AES, SHA-256, HMAC | Le afecta mucho menos: alcanza con claves y hashes de buen tamaño |

La primera fila es la que hay que reemplazar. **AES-256 no está en esa fila.**

ML-KEM cumple la función de Diffie-Hellman: dos partes terminan con el mismo secreto sin haberlo mandado a la vista. Muchos programas lo combinan con X25519 y lo llaman `X25519MLKEM768`. El secreto queda protegido mientras aguante uno de los dos, así que cuenta como poscuántico.

## Qué se anota

Un **inventario** tiene un renglón por cada **uso**, no por cada programa. Un mismo archivo puede tener dos usos. En cada renglón va:

- **dónde** está y qué **algoritmo** usa;
- **qué protege**: que no se lea, o que se sepa quién lo hizo y que no cambió;
- **hasta cuándo** tiene que durar esa protección;
- **quién** es responsable.

## La regla

Contestá en orden y quedate con el primer sí:

| | Pregunta | Decisión |
| --- | --- | --- |
| 1 | ¿Es clave pública anterior a la poscuántica y protege datos que tienen que seguir secretos después de 2030? | **Reemplazar ya** |
| 2 | ¿Es clave pública anterior a la poscuántica, para cualquier otra cosa? | **Planificar**, con fecha y responsable |
| 3 | ¿Es otra cosa? | **Dejar anotado**, y decir cuándo se vuelve a mirar |

Si falta un dato para contestar, no se adivina: la decisión es **averiguarlo**.

La regla es de esta clase. Ordena un solo cambio, el paso a la poscuántica. Un algoritmo que ya se sabe romper para lo que se usa, como MD5 en una firma, queda fuera de ella: se cambia ya, y el motivo es ese.

## Un caso resuelto

El **archivo de coordenadas** está en un servidor alquilado. Cada archivo va cifrado con AES-256-GCM, con una clave propia. Esa clave viaja junto al archivo, cifrada con la clave pública RSA-2048 de Delfina, que cuida los datos.

Son dos usos:

| Uso | Protege | Hasta | Decisión |
| --- | --- | --- | --- |
| AES-256-GCM cifra las coordenadas | Que no se lean | 2045 | **Dejar anotado**: no es clave pública |
| RSA-2048 cifra la clave de cada archivo | Que no se lean, de manera indirecta: quien abre la clave abre el archivo | 2045 | **Reemplazar ya**: es clave pública anterior a la poscuántica, y lo que protege tiene que seguir secreto después de 2030 |

El segundo renglón es fácil de perder. Quien mira el archivo ve «AES-256» y se queda tranquilo. Pero para leer las coordenadas alcanza con romper el eslabón más débil, y es RSA.

Reemplazarlo protege las copias que se hagan desde ahora. Las que alguien ya se haya llevado siguen con RSA. Por eso conviene hacerlo pronto y anotar qué quedó expuesto.

## La fecha no sale del algoritmo

El mismo RSA-2048 podría proteger el menú del campamento, que no le importa a nadie la semana que viene. Ahí la regla dice «planificar». El algoritmo es igual; cambia cuánto tiene que durar el secreto.

Antes del chequeo, tapá la regla y decí de memoria qué dos cosas tienen que cumplirse para reemplazar ya.

> **Fuente:** que no existe todavía una computadora así, «harvest now, decrypt later» y que cuenta cuánto tiempo tiene que durar el secreto, del §3 del [IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf), de Dustin Moody y colegas, NIST, dominio público en Estados Unidos. Que a los algoritmos simétricos y a los hashes les afecta mucho menos, de la introducción a sus tablas 6 a 8. Qué se anota en un inventario, que las copias ya tomadas no se protegen después y que un secreto híbrido aguanta mientras aguante uno de los dos, adaptado de [Post-Quantum Cryptography](https://cheatsheetseries.owasp.org/cheatsheets/Post_Quantum_Cryptography_Cheat_Sheet.html), etapas 1 y 2, de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Que MD5 no sirve en una firma, del §2 del [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html), que solo se enlaza. Cambios: paráfrasis en español. El caso es propio. La regla también: toma el año 2030 del IR 8547.
