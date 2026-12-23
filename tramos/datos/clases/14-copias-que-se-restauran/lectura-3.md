# Cuánto se pierde y cuánto se tarda

## Dos números para decidir

Una copia es una foto. Lo que cambió después no está. Caso ficticio: el club copia su base todas las noches a las 23. El jueves a las 18 se rompe el disco. La última copia es la del miércoles.

- **Lo que se pierde:** los cambios entre el miércoles a las 23 y el jueves a las 18, diecinueve horas.
- **Lo que se tarda:** conseguir otra máquina, instalar, restaurar, comprobar y volver a abrir.

En el trabajo tienen nombre. El **RPO** (*recovery point objective*) es hasta qué momento hay que poder volver: cuánta pérdida se tolera. El **RTO** (*recovery time objective*) es cuánto tiempo puede estar parado el sistema antes de que el daño sea inaceptable. Los dos son **objetivos** que elige la organización según lo que le cuesta. Lo que medís en un ensayo dice si se cumplen.

Si el club tolera perder dos horas, copiar una vez por día no alcanza, por más perfecta que sea cada copia. Si la restauración dura seis horas y el límite es una, tampoco.

Medí el ensayo entero, no solo el comando. Y con datos de un tamaño parecido al real: restaurar una base de seis filas no dice cuánto tarda una de seis millones.

## La copia más nueva no siempre es la que sirve

Una copia guarda también los errores. Si el martes alguien borró por accidente la lista de socios, la copia del martes a la noche es perfecta y no los tiene. Hay que buscar una **anterior** al error.

Por eso conviene guardar varias y no pisar siempre la misma. Una regla conocida, **3-2-1**, propone tres copias de lo importante (la original y dos más), en dos tipos de medio y una en otro lugar. Una copia en el mismo disco que la base se pierde con él.

Para elegir una copia, tres preguntas, en este orden:

1. ¿Es de **antes** del problema?
2. ¿Es **coherente**? Hay que restaurarla y buscar algo que siempre tenga que cumplirse: un total que cierre, dos cosas que cambian juntas.
3. De las que quedan, ¿cuál es la **más nueva**?

Si se empieza por la tercera, se termina restaurando el problema.

## La copia vale lo mismo que la base

Quien tiene la copia tiene los datos. No necesita un rol ni un permiso de la base: lee el archivo. Una base bien cerrada con una copia en una carpeta que abre cualquiera está abierta.

Mirá al menos quién puede leer el archivo, dónde queda y cuándo se borra. Si sale del equipo, tiene que ir cifrado.

## Decidí vos

Caso ficticio. Un club de remo carga cada tarde las inscripciones y los pagos. Cada inscripción se guarda junto con su pago, en la misma transacción. Hoy es viernes. A las 9 descubrieron que el jueves a las 16 un programa puso a todos los socios la misma categoría. Tienen tres copias:

| Copia | Cómo se hizo | Al restaurarla en una base nueva |
| --- | --- | --- |
| Martes 22 h | `VACUUM INTO` | 80 inscripciones y 80 pagos |
| Miércoles 18 h | `cp`, con el programa abierto | `integrity_check` da `ok`; 91 inscripciones y 88 pagos |
| Jueves 22 h | `VACUUM INTO` | 97 inscripciones y 97 pagos |

Antes de pasar al chequeo, escribí cuál restaurarías, en qué base, y qué harías con la que está en uso.

## Para llevarte

- Copiar el archivo de una base mientras se escribe puede dar una mezcla que se abre sin quejas. Pedile la copia a la base.
- Una copia se prueba restaurándola en una base nueva y comparando filas, restricciones y permisos.
- `pg_dump` no lleva los roles, y `psql` puede terminar con código 0 después de fallar.
- Antes de elegir una copia: que sea anterior al problema, que sea coherente y, recién ahí, que sea la más nueva.

> **Fuente:** RPO y RTO, adaptado del §3.2.1 de [Contingency Planning Guide for Federal Information Systems](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), NIST SP 800-34 Rev. 1, dominio público. Cambios: resumen, traducción y ejemplo propio. La regla 3-2-1, de [Data Backup Options](https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf), de Ruggiero y Heckathorn para US-CERT, que solo se enlaza y se resume. Que la copia tiene que protegerse con cifrado, de [Security-in-a-Box](https://securityinabox.org/es/files/backup/), Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), resumido. Los casos son propios.
