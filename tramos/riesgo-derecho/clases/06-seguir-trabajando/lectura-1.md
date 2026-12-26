# Dos límites que se deciden antes

## Cuánto tiempo, cuánto trabajo

Cuando algo deja de andar, la primera pregunta suele ser «¿cuánto falta?». Antes de la falla convienen otras dos:

- **¿Cuánto puede estar parado este servicio** antes de que el daño sea inaceptable? Las guías lo llaman tiempo máximo tolerable (*maximum tolerable downtime*, MTD).
- **¿Cuánto trabajo ya hecho se puede perder?** Se escribe en horas: «hasta 2 horas de pedidos». Las guías lo llaman punto de recuperación (*recovery point objective*, RPO): el momento, anterior a la falla, al que hay que poder volver.

Son dos relojes distintos. El primero corre **hacia adelante**, desde la falla hasta que se vuelve a trabajar. El segundo mira **hacia atrás**, desde la falla hasta la última copia que sirve.

Pensar qué daño causa una falla y a partir de cuándo se llama **análisis de impacto** (*business impact analysis*, BIA). **Continuidad** es poder seguir, aunque sea de otra manera, mientras algo falta.

## Un caso resuelto

Caso ficticio. Un taller arregla las heladeras de los comercios del barrio. Los pedidos entran por un formulario y salen en una agenda que usan los técnicos. La dueña, Rosa, anotó qué pasa si eso se detiene:

| Desde la falla | Qué pasa |
| --- | --- |
| 1 hora | Se atiende por teléfono y se anota en papel. Más trabajo, nadie queda sin visita |
| 3 horas | Se repite alguna visita. Se corrige con una llamada |
| Más de 5 horas | Quien pidió a la mañana ya no recibe la visita ese día y pierde la mercadería |

**Límite de tiempo: 5 horas.** Sale del primer daño que no se arregla con más trabajo.

Para el otro límite, Rosa se preguntó qué pasa si se pierden pedidos ya cargados. Un pedido perdido es un comercio que espera a alguien que no va a ir. Cada pedido del formulario llega también como mensaje al teléfono del taller, que guarda los de las últimas 2 horas: esos se pueden volver a cargar.

**Límite de datos: 2 horas.** Sale de lo que se puede reconstruir por otro camino.

Los decidió Rosa, que responde por el servicio. Quien arregla los sistemas dice cuánto tarda; eso es otra cosa. Un límite no se sube porque el arreglo sea lento.

## La copia mira para atrás

El taller hace una copia todos los días a las 22. Un martes falla a las 10.

- **Ese día** se pierde lo cargado entre las 22 del lunes y las 10: 12 horas.
- **En el peor caso**, la falla llega justo antes de la copia siguiente. Se pierde casi un día.

Las dos cuentas pasan las 2 horas. Para saber si el plan cumple, mirá **el peor caso**: nadie elige a qué hora se rompe algo. Con copias cada 2 horas, lo más que se pierde son 2 horas.

Una aclaración: cuenta la última copia **que sirve**. Si la más nueva no abre, el reloj retrocede hasta la anterior.

> **Fuente:** los dos límites y el análisis de impacto están resumidos de [Contingency Planning Guide for Federal Information Systems, SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), §§3.2 y 3.2.1, páginas 15 a 17, del NIST, en inglés, [dominio público en EE. UU.](https://www.nist.gov/open/license#techpubs). Cambios: traducción y resumen. La guía define el RPO como un momento; acá lo escribimos en horas hacia atrás. El caso y la forma de elegir cada límite son propios.
