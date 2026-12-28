# Dos límites y una cuenta que cierra

Para comparar con tu cuenta de la lectura 1: 4 + 9 ÷ 3 = 7 minutos.

## Hasta dónde aguanta

Los números de una prueba cambian: un día revisar lleva más, otro día llegan más alertas. Por eso, además de saber si hoy entran todas, conviene saber **cuánto se puede mover cada número antes de que no entren**. Son dos límites.

Sigue el caso de los faroles: turno de 300 minutos, 60 alertas, 10 minutos a mano, 3 de revisión y una de cada cuatro para rehacer.

**1. Cuánto puede llevar revisar.** Para que entren las 60, cada una tiene 300 ÷ 60 = 5 minutos. Rehacer se lleva 2,5 de esos cinco. Para revisar quedan 5 − 2,5 = **2,5 minutos**. Hoy lleva 3, y por eso no entran.

**2. Cuántas alertas pueden llegar.** Con 5,5 minutos cada una, entran **54**.

| Límite | Cuenta | Hoy | ¿Se cumple? |
| --- | --- | --- | --- |
| Minutos de revisión | turno ÷ llegan − a mano ÷ cada | 3, y el tope es 2,5 | No |
| Alertas por turno | turno ÷ minutos por alerta | 60, y el tope es 54 | No |

Los dos dicen lo mismo de dos maneras: si no se cumple uno, tampoco el otro. Sirven para cosas distintas. El primero le habla a quien revisa. El segundo avisa qué día no va a alcanzar.

El primer límite no dice «revisá en 2,5 minutos». Dice que, si revisar bien lleva 3, este turno no alcanza para 60. Si el límite da cero o menos, no hay forma de revisar que alcance.

## El promedio no trabaja ningún día

Si entran 54 y llegan 50 en promedio, parece que sobra lugar. Pero un día llegan 40 y otro 60. El de 40 sobra tiempo, y ese tiempo no se guarda para el siguiente. El de 60 quedan 6 en espera. Por eso el límite se compara con **cada día**, sobre todo con los más cargados.

Lo que quedó en espera se atiende en los días con lugar de sobra. Si entran 54 y llegan 50, se recuperan 4 por día. Una cola de 40 tarda diez días en vaciarse.

## La cuenta que tiene que cerrar

En un día cargado algo queda afuera, y tiene que verse. Al final de cada turno:

**esperaban + entraron = atendidas + cerradas sin mirar + quedan**

- **Atendidas:** alguien revisó la propuesta o la resolvió a mano.
- **Cerradas sin mirar:** se sacaron de la cola y nadie las vio. Se anotan aparte. Si se suman a las atendidas, la cuenta cierra y miente.
- **Quedan:** siguen en la cola, y son las que **esperaban** al empezar el día siguiente.

La cuenta tiene, entonces, dos partes: la de cada día, y la de un día con el anterior. Si no cierra, hay alertas de más o de menos. No dice cuáles ni por qué: eso se busca. Y si cierra, tampoco prueba que las atendidas se hayan atendido bien.

## Uno para completar

Caso ficticio. En una fábrica de toldos, el turno tiene 240 minutos y llegan 60 alertas. A mano llevan 8 minutos. Con el agente, revisar lleva 2 y se rehace una de cada ocho. Ayer, que llegaron 100, esta fue la cuenta:

| Esperaban | Entraron | Atendidas | Cerradas sin mirar | Quedan |
| --- | --- | --- | --- | --- |
| 5 | 100 | 80 | 0 | 20 |

Completá en tus notas: «Cada alerta lleva… minutos. Entran… por turno. Con 60 por día, revisar puede llevar hasta…. La cuenta de ayer da… de un lado y… del otro, así que…».

> **Fuente:** los casos y las cuentas son propios.
