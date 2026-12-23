# Solución: el informe de los videos

No se sostienen la **3**, la **5** y la **7**.

## La 3: la espera es de 212 segundos

900 es el TTL que entrega el servidor con autoridad, el valor completo. El resolver tiene una copia que ya gastó una parte, y a las 10:00 le quedaban **212 segundos**. Vence a las 10:03:32.

**Versión correcta:** «si nadie toca nada, el resolver vuelve a preguntar después de las 10:03:32 y entrega la dirección nueva». El navegador o el sistema de `sala` pueden tener su propia copia. Por eso después de esa hora se comprueba, no se supone.

**Qué provoca creerle:** esperar once minutos de más, o tocar la zona, que está bien. *Si te costó, volvé a la clase 11.*

## La 5: se está mirando el certificado de otro servidor

El certificado que se rechazó lo presentó `10.144.50.7`, que ahora atiende las fotos. Para eso está bien emitido. Cuando se obliga al cliente a ir a `10.144.50.9`, la página abre **y el certificado se comprueba**: el de los videos existe y sirve.

**Versión correcta:** «el certificado que vemos no es el de los videos, porque llegamos al servidor anterior».

**Qué provoca creerle:** pedir un certificado que no hace falta. Y si alguien lo instala en el servidor anterior, el error desaparece y la gente queda viendo la página vieja, o ninguna. *Si te costó, volvé a la clase 13.*

## La 7: esa pregunta no pasa por el router

Con `/21`, la red de `sala` va de `10.144.32.0` a `10.144.39.255`. El resolver, `10.144.33.53`, está adentro. El pedido va directo por el switch y ninguna regla de `forward` lo ve.

**Versión correcta:** «la pregunta de `sala` al resolver no cruza el router». La regla 2 no sobra: la usa el resolver para preguntarle a `10.144.60.53`, que está en otra red. También la usó `sala` cuando le preguntó directo.

**Qué provoca creerle:** pensar que sacando la regla 2 se corta esa pregunta, o buscar ahí la falla el día que el resolver no conteste. Fijate que la 7 contradice a la 1. *Si te costó, volvé a la clase 2 para la cuenta y a la 14 para qué ve `forward`.*

## Las que están bien

| # | Qué la sostiene | Clase |
| --- | --- | --- |
| 1 | la cuenta del `/21`: las dos direcciones entre `10.144.32.0` y `10.144.39.255` | 2 |
| 2 | el resolver entrega `10.144.50.7`, y ahí se conecta el navegador | 11 |
| 4 | el servidor con autoridad ya contesta `10.144.50.9` | 11 |
| 6 | el certificado viaja después de abrir la conexión | 8 y 13 |
| 8 | 1408 de datos + 8 de ICMP + 20 de IPv4 = 1436, y contestó | 5 |
| 9 | la 3 pide que entre por `sala`; lo que empieza el servidor entra por otra interfaz, y la política es `drop` | 14 |

La 8 dice «pasa entero» porque el `ping` llevaba DF: nadie lo podía partir. No dice cuál es el tamaño máximo ni por qué 1409 falla. Con estos datos, el máximo de ida y vuelta es 1436, pero no se sabe en cuál de los dos sentidos está el límite.

Si marcaste la 9 porque «las respuestas vuelven», mirá la palabra **empezar**. Las respuestas las deja pasar la regla 1.

El caso, los datos y el informe son propios.
