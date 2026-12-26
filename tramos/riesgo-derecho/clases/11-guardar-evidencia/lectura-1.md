# Que se pueda mostrar que no cambió (9 min)

Cuando algo sale mal, alguien va a preguntar qué pasó. Para contestar hacen falta registros, correos o planillas de ese momento. Todo lo que se guarda para explicar un hecho se llama **evidencia** (*evidence*).

Guardarla bien tiene dos partes. Una es poder mostrar que no cambió desde que la guardaste. La otra es no llevarse datos que no vienen al caso. Esta lectura y la siguiente tratan la primera.

## Un hash, en dos frases

Un **hash** es un número de largo fijo que un programa calcula con todo el contenido de un archivo. El mismo contenido da siempre el mismo número, y cambiar una sola letra da otro muy distinto.

Estos dos salen de un renglón casi igual, con su salto de línea al final, calculados con **SHA-256**, la manera de calcular hashes que se usa en esta clase:

```text
Heladera 2: 4 grados
f31cffd234c53ac1afc3931fed2e87ba3586dc265cca5738f566419036daa933

Heladera 2: 8 grados
f719a967550c7abdcade566341aaf0ea7605a04c0d58c547cd62b6803965328a
```

Son 64 signos en hexadecimal, que usa las cifras del 0 al 9 y las letras de la `a` a la `f`. No hay que entenderlos: hay que compararlos enteros. Dos hashes SHA-256 iguales quieren decir, a los fines prácticos, que el contenido es el mismo.

## Un caso resuelto

**Caso ficticio.** Una heladería perdió la mercadería del fin de semana. Sol, la encargada, quiere conservar el registro de temperaturas. Hace esto, en orden:

1. **Junta el archivo sin abrirlo ni ordenarlo.** Lo baja del programa que lo guarda.
2. **Hace una copia.** Va a leer y marcar la copia. El original no se toca más.
3. **Calcula el hash** del original y de la copia, y ve que coinciden.
4. **Anota** quién, de dónde y cuándo.

| Archivo | Hash | Quién lo juntó | De dónde | Fecha y hora | Huso |
| --- | --- | --- | --- | --- | --- |
| `temperaturas.csv` | `8d0b…` | Sol | Programa de las heladeras, exportar, del 6 al 8 de noviembre | 2026-11-09, 09:15 | UTC−3 |

El hash está recortado para que entre en la página. En la hoja va entero.

**Por qué el huso.** El huso horario dice cuánto difiere esa hora de la hora UTC, que es la de referencia. UTC−3 quiere decir tres horas menos. El programa de las heladeras puede anotar en UTC: su «12:15» y las 09:15 de Sol son el mismo momento. Sin el huso, parecen separados por tres horas.

**Por qué la fecha así.** «11/12» es el 11 de diciembre en un país y el 12 de noviembre en otro. Con año, mes y día no hay duda.

## Cada vez que cambia de manos

La lista de quién tuvo la evidencia y cuándo se llama **cadena de custodia** (*chain of custody*). Cada pase lleva qué, cuándo, de quién, a quién y para qué:

| Qué | Cuándo | De | A | Para qué |
| --- | --- | --- | --- | --- |
| Pendrive con el original | 2026-11-09, 11:00, UTC−3 | Sol | Leandro | Guardarlo en la caja fuerte |
| El mismo pendrive | 2026-11-12, 16:30, UTC−3 | Leandro | Sol | Compararlo con la copia |

Leela como una cadena: quien entrega en un renglón tiene que ser quien recibió en el anterior. Si no coincide, falta un pase, aunque cada renglón esté completo.

El hash y la cadena se ayudan. El hash muestra si cambió. La cadena dice quién lo tenía.

> **Fuente:** qué se anota en la custodia se resume del [RFC 3227](https://www.rfc-editor.org/rfc/rfc3227), §4.1, y del [NIST SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), §3.1.2. Que un cambio mínimo da otro hash, de su §4.2.2. Las dos están en inglés y van solo como enlace. La heladería y las tablas son propias.
