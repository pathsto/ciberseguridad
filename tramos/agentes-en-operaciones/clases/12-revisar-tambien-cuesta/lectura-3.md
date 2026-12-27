# El día en que llegan demasiadas

Para comparar con tus notas de la lectura 2: 2 + 8 ÷ 8 = 3 minutos por alerta; entran 80; con 60 por día, revisar puede llevar hasta 4 − 1 = 3 minutos. La cuenta de ayer da 105 de un lado y 100 del otro: faltan 5, y hay que buscar qué pasó con ellas.

## Un pico se puede provocar

Un día de pico puede venir de una falla o de una fecha especial. También lo puede armar alguien: manda cientos de pedidos que disparan alertas sin importancia, y mientras tanto hace otra cosa que dispara una sola. No necesita engañar a nadie. Le alcanza con que esa quede donde nadie llega a mirar.

Por eso, qué hacer con lo que no entra se decide **antes** del pico, y se escribe.

## Tres salidas

| Salida | Qué se gana | Qué se paga |
| --- | --- | --- |
| **Revisar más rápido** | Pasan todas | Se ven menos errores. Y como se rehacen menos, los minutos dan todavía mejor: el número mejora justo cuando el control empeora |
| **Cerrar lo que sobra** | No queda cola | Nadie mira esas, ni hoy ni después. Si había una real, se cerró |
| **Dejarlo en espera** | Nada se pierde de vista | Hay demora, y alguien tiene que decir cuánta |

La primera no se descarta siempre: puede ser que revisar llevara más de lo necesario. Se prueba con propuestas cuyo resultado ya se conoce, contando cuántas malas se encuentran con cada tiempo.

La tercera sirve si lo que espera está **a la vista** y en un orden que no se discute ese día.

## Una regla que no escribe quien ataca

Un orden sale de una **regla fija**: con los mismos datos, da siempre lo mismo. Lo que importa es de dónde salen esos datos:

- **Los pone la organización:** qué importancia tiene cada equipo en el inventario.
- **Los anota el sistema, pero quien ataca los puede mover:** a qué hora llegó la alerta y cuántas lleva ese equipo esa noche. No escribe esos números, pero elige cuándo manda y cuánto.
- **Los escribe quien manda:** el texto de un formulario, un nombre de cuenta. Si la regla dice «primero lo que diga urgente», quien ataca escribe «urgente».

Ninguna regla atiende todo primero. Ordenar por importancia deja para después una alerta real en un equipo que importa poco. Ordenar por llegada deja para después lo que llegó detrás del ruido. Quien ataca no puede cambiar la importancia de un equipo, pero sí **a cuál le manda el ruido, cuándo y cuánto**. La regla se elige sabiendo qué deja para el final, y se mira cuánto llega a esperar la que más espera.

## Un tope de gasto, y qué se ve cuando se alcanza

Si cada propuesta se paga, un pico también se paga. La guía de seguridad de agentes de OWASP llama *Denial of Wallet* al ataque que hace gastar de más, y recomienda poner topes de tokens y de costo. Cuando se llega al tope, el agente deja de proponer. Las alertas siguen ahí.

Lo peligroso es que se corte en silencio: una alerta sin propuesta se puede confundir con una sin novedad. Al llegar al tope tiene que verse **cuántas quedaron sin propuesta, cuáles son y quién puede subirlo**. Esas se resuelven a mano, y a mano entran menos.

## Para decidir sin ayuda

Caso ficticio. En una fábrica de escobas entran 100 alertas por turno con el agente y llegan 70 por día. Un día había 40 en espera y llegaron 240. Nadie cerró nada sin mirar. Anotá:

- **a)** cuántas se atienden ese día y cuántas quedan;
- **b)** cuántos días comunes hacen falta para que no quede ninguna en espera;
- **c)** alguien propone cerrar las 100 más viejas para bajar la cola. ¿Dónde se anotan en la cuenta, y qué se pierde?
- **d)** el tope de gasto alcanza para 150 propuestas por día, y las 40 que esperaban ya tenían la suya. ¿Qué tiene que mostrar la pantalla ese día?

## Para llevarte

- Cada alerta con un agente lleva la revisión más la parte que toca por rehacer. El turno dice si entran.
- Hay dos límites: cuánto puede llevar revisar y cuántas pueden llegar. Se comparan con cada día, no con el promedio.
- Lo que no entra queda a la vista, en un orden fijo que no dependa de lo que escribe quien manda la alerta.
- Todos los días cierra la cuenta: esperaban + entraron = atendidas + cerradas sin mirar + quedan.

> **Fuente:** *Denial of Wallet*, y poner topes de tokens, costo y reintentos, adaptado de la introducción y de «Do's and Don'ts» en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y aplicación a una cola de alertas. Qué mostrar al llegar al tope, las tres salidas y el caso son propios.
