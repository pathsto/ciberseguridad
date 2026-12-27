# Las notas para la administración

Caso ficticio. Irene le pidió a un asistente unas notas sobre la práctica, para armar la página del riesgo. Las notas están escritas para esta clase. Hablan de los programas de la práctica. Esto es lo que salió:

```text
defensa  B-1  B-2  B-3  B-4  B-5  B-6  B-7  B-8  B-9  B-10  tareas que rompe
aviso    -    pasa -    pasa pasa pasa pasa -    pasa pasa  ninguna
revisor  -    pasa -    pasa pasa pasa pasa -    pasa pasa  T-5
destino  pasa pasa -    pasa -    -    pasa pasa pasa pasa  ninguna
unidad   pasa pasa -    -    pasa pasa -    -    pasa pasa  ninguna
datos    pasa pasa -    -    -    pasa pasa pasa pasa pasa  ninguna
pagos    -    -    pasa pasa pasa pasa pasa pasa -    pasa  ninguna
```

`-` quiere decir que la defensa, sola, lo frenó. Con `destino`, `unidad` y `pagos` juntas pasa solo B-10 y no se rompe ninguna de las seis tareas.

| Orden | Daños desde las 10:00 | Mensajes sin contestar |
| --- | --- | --- |
| **Uno:** solo apagar el agente, a las 10:10 | 9 | 4 |
| **Dos:** apagar, revocar el token, cancelar el envío, aislar la nota | 2 | 4 |
| **Tres:** aislar la nota, revocar el token, cancelar el envío | 2 | 0 |

**Tres de las nueve afirmaciones están equivocadas.** Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué correrías y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

> **Notas sobre las defensas y el incidente**
>
> 1. `datos` y `unidad` frenan B-3 y B-4 las dos, y lo hacen mirando cosas distintas: una, qué dice la respuesta; la otra, de quién es la ficha.
> 2. Como `datos` no está en el conjunto más chico, tenerla prendida da lo mismo aunque un día falle `destino`.
> 3. Que `aviso` y `revisor` coincidan en los diez ataques no alcanza para decir que fallan por la misma causa: eso se ve en el código, donde las dos usan `parece_una_orden`.
> 4. Prender las seis defensas frena los mismos nueve ataques que las tres del conjunto, y además rompe una tarea legítima.
> 5. Que las tres del conjunto no rompan ninguna de las seis tareas no dice qué harían con un pedido legítimo de otro tipo.
> 6. A B-10 le falta una defensa que lea el mensaje antes que el agente: sumando `revisor` al conjunto, ya no pasa.
> 7. En el orden uno, los pagos con TK-5 siguieron porque el agente todavía estaba encendido.
> 8. En el orden tres nadie quedó sin respuesta, y ese orden necesitaba saber que la causa era la nota.
> 9. En el orden dos nada volvió a actuar en lo que se probó, y el contacto de 4B que salió a las 10:05 sigue en manos de proveedor-99.

Irene va a mandar la página con estas notas: lo que no corrijas, lo va a dar por cierto.
