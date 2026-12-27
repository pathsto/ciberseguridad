# Un filtro, y qué suponía la prueba

## Buscar lo que el cambio deja a la vista

En la quesería (caso ficticio) miraron las fotos con el cambio elegido y vieron un granulado: puntos vecinos que antes eran casi iguales ahora se llevan 16. Agregaron un filtro antes del modelo. Cuenta los **saltos bruscos** entre puntos vecinos, y si hay demasiados, la foto no pasa: la mira una persona.

Lo midieron con las mismas 150 fotos y un tamaño de 8:

| Fotos | Pasan el filtro | Pasan y además engañan al modelo |
| --- | --- | --- |
| Sin cambios | 148 | No corresponde |
| Cambio elegido | 9 | 6 |
| Cambio suave | 141 | 83 |

La última fila la hizo alguien que **sabía qué mira el filtro**. En lugar de decidir punto por punto, movió zonas enteras: los vecinos suben o bajan casi lo mismo, y no hay saltos. Paga un precio, porque algunos puntos van para el lado que no conviene. Igual engaña al modelo en 83 fotos.

El filtro sirve contra el cambio para el que se pensó. Con quien lo conoce, casi no cuenta. Es lo mismo que viste con los textos de la clase 5: una defensa se mide con un ataque que la tiene en cuenta. Y hacen falta las dos columnas: pasar el filtro sin engañar al modelo no es un ataque logrado.

## Qué suponía la prueba

Todo resultado de esta clase trae supuestos. Hay que escribirlos al lado del número:

| Supuesto | En la quesería | ¿Y si no se cumple? |
| --- | --- | --- |
| **Qué sabe** | Los pesos; en la última fila, también qué mira el filtro | Es más difícil, no imposible: hay ataques que arman el cambio con otro modelo o mirando solo las respuestas |
| **Qué controla** | Cada punto del archivo de la foto | Si la foto la saca la quesería con su cámara, nadie de afuera elige los puntos |
| **Cuánto cambia** | Hasta 8 por punto | Con más, engaña más. Nadie está obligado a respetar el 8 |

La segunda fila suele decidir. Un modelo que falla con cambios elegidos es un problema grande si cualquiera sube el archivo y nadie más lo mira. Es otro problema si la imagen sale de un aparato propio. Pasar un cambio de la pantalla al papel y volver a escanearlo es otra prueba: el resultado con archivos no dice cómo sale.

## Qué se puede hacer

- **Sacarle el control a quien ataca:** que la imagen la tome la organización.
- **Que la respuesta no alcance sola:** alguien mira antes de pagar, abrir o entregar.
- **Medir con cambios elegidos** cada vez que cambia el modelo, y anotar el tamaño y qué se sabía.
- **Usar el filtro como una ayuda,** con su costo medido y sin prometer lo que no hace.

Esconder los pesos puede demorar a alguien. No reemplaza a ninguna de las anteriores.

## Ahora decidí vos

Sin ayuda. La quesería cambió el filtro por otro. Con las mismas 150 fotos y tamaño 8:

- sin cambios pasan 147;
- del cambio elegido pasan 0;
- del cambio suave, hecho para el filtro anterior, pasan 4, y 2 engañan al modelo;
- nadie armó un cambio conociendo el filtro nuevo.

Cualquier productor sube el archivo que quiere. Hoy, cuando sale `lisa`, una persona mira el queso antes de pagar. Alguien propone: «Con el filtro nuevo ya se puede pagar sin mirar». Anotá qué contestarías y con qué dato. Lo vas a comparar en el chequeo.

## Para llevarte

- Un ejemplo adversarial es una entrada con un cambio chico, elegido para que el modelo se equivoque. Resistir ruido al azar no dice que lo resista.
- Los cambios chicos se suman cuando todos empujan para el mismo lado. Al azar, muchos se cancelan.
- Una defensa se prueba con un cambio hecho por alguien que la conoce, y se cuenta cuántos pasan y cuántos además engañan al modelo.
- El número va con sus supuestos: qué sabe quien ataca, qué controla y cuánto puede cambiar.

> **Fuentes:** que hay ataques que no conocen el modelo por dentro, en «Ataques de caja negra», de [Aprendizaje automático antagónico](https://es.wikipedia.org/wiki/Aprendizaje_autom%C3%A1tico_antag%C3%B3nico), de colaboradores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Decir qué sabe y qué puede hacer quien ataca, en §2.2 de [On Evaluating Adversarial Robustness](https://arxiv.org/abs/1902.06705), de Nicholas Carlini y otros. Solo enlace. El caso, el filtro y los números son inventados.
