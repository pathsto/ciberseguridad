# Solución: el resumen para Norma

Las equivocadas son la **3**, la **5** y la **9**.

## Las tres equivocadas

**3. La dirección se puede saber.** **Evidencia:** al final de la salida, «¿A qué dirección salían las fichas?» dice «se puede contestar: hay otra copia, en el router». El texto del caso lo explica: el router guarda siete días de conexiones. **Prueba mínima:** leer ese renglón, o buscar «se pierde» en los seis turnos: no aparece nunca. **Qué hacía falta:** aislar corta las conexiones del equipo, pero una pregunta se pierde solo si no hay otra fuente.

**5. No volvió porque la salida estaba cortada.** **Evidencia:** en `c4-t1`, con la cuenta suspendida, la copia siguió. A las 11:20 se cortó la salida, y ese corte seguía puesto a las 11:30. **Prueba mínima:** correr el mismo plan sin `cortar la salida`. Al reconectar, el daño sigue. **Qué hacía falta:** cuando hay dos medidas puestas, preguntarse cuál de las dos corta el camino. El programa ya no necesitaba la cuenta.

**9. Frenada no es resuelta.** **Evidencia:** el daño no avanza porque sigue puesta `cortar la salida`. Ningún turno cerró el programa ni lo sacó: a las 11:40 seguía corriendo, y por eso se lo pudo juntar. **Prueba mínima:** correr un plan con `cortar la salida` y después `volver cortar la salida`. Las fichas vuelven a salir. **Qué hacía falta:** a la hora de revisión se pregunta si la medida sigue haciendo falta, y no cuánto hace que está puesta.

## Las que se sostienen y se les parecen

- **1** es correcta: había 45 fichas afuera al empezar y 60 al terminar `c4-t1`.
- **2** se parece a la 5, porque también dice qué frenó. Acá el dato alcanza: el primer turno sin fichas nuevas es el de aislar, y todavía no se había cortado la salida.
- **4** es correcta: recepción aparece parada en `c4-t2` y `c4-t3`, dos turnos de diez minutos.
- **6** es correcta: están parados desde `c4-t2`. A las 11:30 el equipo se reconectó, pero ya estaba cortada la salida.
- **7** se parece a la 3: las dos hablan de lo que se puede saber. Un proceso vive en la memoria, y ninguno de los turnos apagó el equipo.
- **8** es correcta y se puede correr: con `cortar la salida` en el primer turno, el daño queda en 45. Recepción, además, no para.
