# Revisar lo bajado por sorteo

Para comparar con tus notas de la lectura 2: la primera afirmación está comprobada y habla de T-7. La segunda se rechaza, porque faltan datos de 10:30 a 11:00. Alcanza con una para que T-7 quede en la cola, con el motivo «no se sabe: faltan datos de boletería».

## Por qué una muestra

Si en el turno se bajaron cinco, se miran las cinco. En un mes pueden ser 300, y mirarlas todas quita el tiempo que el agente había ahorrado. Se puede mirar una parte, elegida **por sorteo**: así, cada bajada tiene la misma oportunidad de salir. Las 30 primeras o las que elija el agente no sirven, porque el error puede estar justo en las otras.

La muestra sirve para enterarse de que el agente baja mal. No sirve para encontrar todas las que bajó mal.

## La cuenta, en chico

Hay 5 bajadas y 1 está mal. Sorteás 2, sin repetir. ¿Qué probabilidad hay de **no** ver la mala?

- En la primera, 4 de las 5 están bien: 4/5.
- Si salió una buena, quedan 4 y 3 están bien: 3/4.
- Las dos cosas: 4/5 × 3/4 = 12/20 = **60 %**.

Más de la mitad de las veces mirarías dos, las dos estarían bien, y habría una mala.

## La misma cuenta, en grande

Ahora 300 bajadas, 6 de ellas mal. La primera fracción es 294/300, la segunda 293/299, y así hasta completar la muestra:

| Muestra | No aparece ninguna mala | Aparece al menos una | Con 5 minutos cada una |
| --- | --- | --- | --- |
| 30 | 53 % | 47 % | 2 h 30 min |
| 60 | 26 % | 74 % | 5 h |
| 100 | 9 % | 91 % | 8 h 20 min |
| 150 | 1,5 % | 98,5 % | 12 h 30 min |

Con 30, cero malas en la muestra es lo que más veces pasa, y hay seis. Por eso un «revisamos 30 y estaban bien» dice poco.

El 6 es una suposición: nadie sabe cuántas hay. Se elige antes, preguntando **«¿cuántas mal bajadas quiero notar?»**. Si fuera una sola entre 300, con 100 no la verías el 67 % de las veces. La cuenta supone además que quien revisa reconoce una mala cuando la ve.

## Qué se acepta

Elegir el tamaño es elegir dos números, y escribirlos: cuántas horas se gastan y qué riesgo de no enterarse se acepta. «100 por mes: 8 horas y 20 minutos, y si hubiera 6 mal, 9 veces de cada 100 no me entero» es un plan. «Revisamos algunas» no.

El plan también dice qué hacer con el resultado:

- **No apareció ninguna:** se anota el tamaño y lo que no descarta. No se escribe «no hay».
- **Apareció una:** se atiende esa, se miran las que se bajaron por el mismo motivo y el agente deja de bajar por ese motivo hasta saber qué pasó. En una muestra de 100, de seis malas se ven dos en promedio: lo más probable es que falten.
- **Lo que no espera al sorteo:** una alerta grave bajada por error no puede esperar a fin de mes. Se puede mirar todos los días lo bajado de los equipos más importantes y sortear entre el resto.

## Para decidir sin ayuda

Caso ficticio. En el teleférico se bajaron 80 alertas en un mes. Quieren enterarse si hay 2 mal bajadas. Con 40, no aparece ninguna el 25 % de las veces; con 55, el 9 %. Anotá:

- **a)** ¿Qué tamaño elegís si aceptan no enterarse 1 vez de cada 10?
- **b)** Sortean 55 y las 55 están bien. ¿Qué escriben?
- **c)** Proponen que el agente elija las 55 «más dudosas». ¿Qué se pierde?

## Para llevarte

- El permiso sale de quién se entera del error, no de cuánto acierta el agente.
- Subir pide un evento que exista y tiene tope. Bajar pide que se compruebe todo. Cerrar es de una persona.
- Con hechos ciertos también se puede bajar mal una alerta. Por eso queda en una lista.
- Al terminar están las mismas alertas, una vez cada una, y cada pedido tiene su motivo.
- Cero malas en una muestra no quiere decir cero malas.

> **Fuente:** revisar cada tanto la calidad de lo que se descartó, de «Triage quality» en [Building a Security Operations Centre](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), del National Cyber Security Centre del Reino Unido, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción y resumen; la página no dice cuántas revisar. El sorteo, las cuentas y el caso son propios.
