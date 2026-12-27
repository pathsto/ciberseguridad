# Quién puede autorizarla

## La tabla se escribe antes

A las tres de la mañana, con algo pasando, cualquier acción parece razonable. Por eso quién autoriza se decide un día tranquilo y queda en una tabla. Para cada acción, según corte un servicio o no, hay cuatro respuestas:

| Quién autoriza | Cuándo conviene | En el jardín botánico |
| --- | --- | --- |
| **De antemano** | Corta poco, y esperar cuesta más que equivocarse | Bloquear una dirección de afuera que nadie necesita |
| **La persona de guardia** | Deja sin trabajar a alguien por un rato | Bloquear la cuenta de una persona |
| **Quien responde por el servicio** | Corta un servicio, y hay que saber qué arrastra | Bloquear `riego` |
| **Nunca** | Por este camino no se hace. Si hace falta, una persona la hace aparte | Borrar una cuenta con sus archivos |

El NIST, el instituto que publica guías de seguridad en Estados Unidos, propone considerar que algunas contenciones se hagan solas, y también que las personas puedan elegirlas y hacerlas a mano. No dice cuáles: depende de qué pierde cada lugar. OWASP, una organización que publica guías abiertas de seguridad, agrega qué hacer con un olvido: la acción que nadie clasificó pide aprobación.

## Qué exige «de antemano»

Nadie mira en el momento. En su lugar hay tres condiciones que comprueba el programa:

1. **Se deshace.** Un bloqueo se levanta; una cuenta borrada con sus archivos, no.
2. **Vence sola.** Si nadie se acuerda, se levanta igual.
3. **Tiene un tope por hora.** Si el agente se traba, o lo engañan, el daño tiene un máximo. Lo que pasa el tope no se ejecuta: espera a una persona.

## Si nadie contesta

El silencio no es un sí. OWASP pide bloquear la acción cuando la aprobación no llega en el tiempo fijado. Qué se hace después también se escribe antes:

- **Esperar.** No se corta nada, y el problema sigue mientras tanto.
- **Llamar a otra persona**, que pueda autorizar lo mismo.
- **Una acción menor**, que corta menos sobre el mismo objetivo. Por ejemplo, en lugar de desconectar un equipo de todo, cortarle solo internet.

La acción menor es una acción más. **Vale solo si estaba autorizada de antemano.** Si no, el silencio terminaría autorizando algo que nadie autorizó.

## Dos tablas buenas

Un hotel atiende toda la noche; un jardín botánico, no. En uno, desconectar la computadora de la entrada a las 3 deja gente en la puerta. En el otro, no lo nota nadie. Con el mismo pedido, dos tablas razonables dan finales distintos. Lo que no cambia es que el final salga de la tabla y no del pedido.

## Uno para completar

En el jardín, estos son dos renglones:

| Acción | ¿Corta un servicio? | Autoriza | Si nadie contesta |
| --- | --- | --- | --- |
| Aislar un equipo | Sí | Quien responde por el servicio | Acción menor |
| Cortarle internet | Sí | La guardia | Esperar |

El agente pide aislar `entradas`, el equipo que vende por internet. Quien responde no contesta en diez minutos. Completá en tus notas: «La acción menor sería…. Según el inventario, corta…. Para eso la tabla pide…. Entonces el final es…».

> **Fuente:** considerar contenciones automáticas y permitir que una persona las elija, de RS.MI-01 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Clasificar las acciones, mirar si se deshacen, pedir aprobación para la que no tiene clasificación y bloquear si no llega a tiempo, adaptado de «Action Classification» en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#action-classification), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y resumen. Las cuatro respuestas, las tres condiciones, las tres salidas y el caso son propios.
