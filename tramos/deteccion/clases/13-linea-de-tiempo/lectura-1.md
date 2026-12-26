# Corregir una hora sin borrarla (8 min)

**Caso ficticio.** En un planetario, alguien apagó el proyector en medio de una función. Quedaron dos registros, de dos equipos:

```text
puerta   21:04:10  Delia sale de la sala
consola  21:02:30  la cuenta turno apaga el proyector
```

Leído así, Delia estaba adentro cuando se apagó. Pero cada renglón lleva la hora de **su** reloj, y nadie dijo que los dos anduvieran bien.

La guía del NIST sobre registros lo llama *Inconsistent Timestamps*: cada equipo pone la hora de su propio reloj, y si está mal, está mal en todo lo que anota. Con varios equipos, el orden que muestran las horas puede ser el contrario del que hubo.

## Cuánto se equivoca cada reloj

Para saberlo hay que compararlo con uno de referencia, que se sabe que anda bien. En el planetario hicieron la prueba: cuando la referencia decía 22:00:00, la puerta marcaba 22:03:20 y la consola, 21:59:15.

| Reloj | Marcaba | Marca de más |
| --- | --- | --- |
| puerta | 22:03:20 | 200 segundos: está adelantado |
| consola | 21:59:15 | −45 segundos: está atrasado |

La cuenta es siempre la misma:

> **hora corregida = hora marcada − lo que el reloj marca de más**

- **Puerta:** 21:04:10 menos 200 segundos son las **21:00:50**.
- **Consola:** 21:02:30 menos −45 segundos. Restar un número negativo es sumar: **21:03:15**.

El orden se dio vuelta. Delia salió más de dos minutos antes de que se apagara el proyector.

El error más común es el signo. Para no equivocarte, decilo en palabras: si el reloj **adelanta**, la cosa pasó **antes** de lo que marca.

## La original se queda

La corrección se escribe al lado, en otra columna. La hora marcada no se toca, por dos motivos. Es lo que dice el registro, y alguien tiene que poder volver a esa línea. Y la corrección es una cuenta tuya: si mañana aparece una comparación mejor, se hace de nuevo desde la original.

| Evento | Marcada | Corregida | Margen |
| --- | --- | --- | --- |
| P1, Delia sale | 21:04:10 | 21:00:50 | ±4 |
| C1, se apaga el proyector | 21:02:30 | 21:03:15 | ±3 |

## De dónde sale el margen

Un reloj no se equivoca siempre en lo mismo. En varias comparaciones de esa noche, la puerta adelantaba entre 196 y 204 segundos. Se usa el valor del medio, 200, y se anota cuánto puede fallar para cada lado: **±4 segundos**. P1 pasó entre las 21:00:46 y las 21:00:54.

El margen junta todo lo que no se sabe de esa hora: que el reloj no es parejo, que la comparación no es perfecta y que el registro solo anota segundos enteros. Sin margen, 21:00:50 parece más exacta de lo que es.

## Tres cosas para mirar antes de restar

- **La zona.** Primero todo a UTC. Una diferencia de tres horas justas suele ser la zona, no el reloj.
- **Desde cuándo vale ese error.** Si alguien puso en hora el reloj a las 21:30, lo de antes se corrige con un número y lo de después, con otro. Es como un nombre de cuenta, que vale entre dos fechas. Ojo: si el reloj adelantaba, al ponerlo en hora vuelve atrás y repite unas marcas. Una hora de ese rato puede ser de antes o de después del ajuste; la de llegada ayuda a decidir.
- **La hora de llegada.** La pone el equipo que junta los registros, con su reloj. Si ese anda bien y una línea **llegó antes de la hora que marca**, el reloj que la escribió adelanta.

> **Fuente:** adaptado de «Inconsistent Timestamps», §2.3.1, y de la nota 24 del §3.2, que propone sumar o restar tiempo a lo que anotó un reloj corrido, en la [SP 800-92](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf); por qué una hora puede no ser exacta, del §4.2.3 de la [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf). Las dos son del NIST, dominio público en Estados Unidos. Cambios: resumen en español. El planetario y la cuenta del margen son propios.
