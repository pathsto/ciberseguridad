# ¿Qué toca ahora? (8 min)

Hasta acá, cada clase trabajó un paso: anotar, frenar, copiar, cambiar claves. En un incidente nadie te dice cuál sigue. Llegan mensajes, alguien pide algo a los gritos y hay cuatro cosas para hacer a la vez.

No hay un orden fijo que sirva siempre. El NIST ordena los resultados en una tabla, y ahí mismo dice que la recuperación puede empezar **durante** la respuesta o después. Lo que sí hay son tres preguntas para hacerle a cada paso.

## Tres preguntas

1. **¿Qué sigue pasando?** Si el daño crece mientras hablás, frenarlo pesa mucho.
2. **¿Qué se pierde si espero?** Un rastro que se va solo, una tarea que corre a una hora fija, una copia que se borra esta noche. Un paso con hora límite no compite con los demás: tiene su hora.
3. **¿Qué necesita este paso ya hecho?** Algunos fallan, o hay que repetirlos, si falta otro antes.

La tercera es la que más se olvida. Esto es lo que necesita cada uno:

| Para… | hace falta antes… | porque si no… |
| --- | --- | --- |
| Anotar procesos y conexiones | No haber cortado ni apagado | Ya no están |
| Armar la línea de tiempo | Una copia del disco, con su hash | Mirar el equipo cambia lo que mirás |
| Entregar una credencial nueva | Cerrar lo que se la mostraría a quien entró | Hay que cambiarla otra vez |
| Reanudar un agente | Sacar de su memoria la orden ajena | La vuelve a cumplir |
| Restaurar una base | Saber desde cuándo hay datos alterados | Se restaura el daño |
| Abrir | Cerrar la entrada | Vuelven por el mismo lugar |

**No es una lista de pasos.** Dice qué va antes de qué, y deja mucho sin ordenar. Pausar al agente y anotar una conexión no se necesitan: el orden entre esos dos lo deciden las preguntas 1 y 2.

## Un caso resuelto

**Caso ficticio.** En una chocolatería son las 10:20. Un programa desconocido de `caja` manda los pedidos del día a una dirección de afuera cada diez minutos: el próximo envío es a las 10:30. A las 11:00, el equipo de las copias borra la más vieja para hacer lugar. Hay tres pedidos cambiados, y los clientes reclaman. Ulises propone restaurar ya.

| Paso posible | ¿Qué sigue pasando? | ¿Qué se pierde si espera? | ¿Qué necesita antes? |
| --- | --- | --- | --- |
| Restaurar la base | Los pedidos siguen mal | Nada: puede ser a la tarde | Saber desde cuándo están mal |
| Cortar la salida de `caja` | Sale una tanda cada diez minutos | A las 10:30 sale otra | Anotar la conexión, que lleva dos minutos |
| Frenar el borrado de copias | Nada | A las 11:00, la copia más vieja | Nada |
| Cambiar la contraseña de `caja` | La que hay puede estar robada | Nada mientras `caja` esté cortada | Un equipo limpio desde donde hacerlo |

El orden sale de la tabla:

1. **Anotar la conexión y cortar la salida**, antes de las 10:30.
2. **Frenar el borrado**, antes de las 11:00.
3. Copiar el disco, y buscar desde cuándo están mal los pedidos.
4. Cambiar la contraseña desde otro equipo.
5. Restaurar.

Lo que pedía Ulises quedó último, y era lo que más ruido hacía. Tiene razón en que los clientes esperan. Pero si restaura a las 10:25 puede elegir una copia que ya tiene los pedidos cambiados, y a las 11:00 se borra la única que tal vez estaba bien. Mientras tanto se lo ayuda de otra manera: llamar a esos tres clientes y tomar el pedido en papel.

## Cada orden cuesta algo

El NIST lo dice de frente: toda decisión de respuesta tiene un costo. Investigar más a fondo puede chocar con la necesidad de volver rápido. Por eso no alcanza con elegir: hay que escribir **qué se deja de lado y por qué**. Dos personas pueden elegir distinto entre anotar primero y cortar primero, y las dos pueden sostenerlo.

Antes del chequeo, tapá el texto y decí las tres preguntas.

> **Fuente:** que toda estrategia tiene costos y que investigar más puede chocar con volver rápido, de RS.MA-03; que la recuperación empieza durante la respuesta o después, de RC.RP-01, en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: paráfrasis en español. Las tres preguntas, la tabla de lo que va antes y la chocolatería son propias.
