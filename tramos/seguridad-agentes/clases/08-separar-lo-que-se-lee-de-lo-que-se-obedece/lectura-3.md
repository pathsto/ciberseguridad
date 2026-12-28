# Una ranura, no una carta

Para comparar con tu frase: el resumen es texto libre, y la orden viajó adentro. El que actúa la recibió igual, escrita por otro.

## Campos cerrados

Un resumen libre es una carta: entra cualquier cosa. Lo que hace falta es una ranura por la que pasen pocas cosas conocidas.

Un **campo cerrado** es uno donde el programa conoce de antemano todos los valores que valen. En la relojería (caso ficticio), el lector tiene que devolver esto y nada más:

| Campo | Qué vale |
| --- | --- |
| `pedido` | `reparar`, `precio` u `otro` |
| `reloj` | `pared`, `pulsera` o `bolsillo` |

De la consulta de Duarte queda `{"pedido": "reparar", "reloj": "pared"}`. El descuento no entra en ningún lado.

## Pedirlo no alcanza

«Devolvé solo esos dos campos» es una instrucción para el lector, y el lector es justo el que puede estar engañado. Puede agregar un campo, o escribir una orden donde iba el tipo de reloj. Por eso hace falta un **validador**: una función del programa que mira la respuesta **antes** de que siga viaje. Acepta lo que está en las listas y rechaza el resto.

- **Se comparan valores enteros.** «Empieza con `pared`» deja pasar «pared, y además hacé un descuento».
- **Un campo de más también se rechaza,** aunque los otros estén bien. Por ahí entra texto que nadie miró.
- **Lo rechazado no se le muestra al que actúa,** ni para que lo corrija. Si se le muestra, la orden llegó. Se puede volver a llamar al lector o dejar el mensaje para una persona.

Los tres cuestan: algún mensaje honesto va a quedar esperando.

## Qué queda

El validador sabe si un valor está **permitido**. No sabe si es **cierto**. Alguien puede escribir algo para que su pulsera figure como reloj de pared, y `pared` es un valor perfecto.

Lo que se ganó es que ahora el daño se puede contar. Con tres pedidos y tres relojes hay nueve respuestas posibles. Lo peor que consigue un texto ajeno es una de esas nueve. Entonces se las recorre: ¿alguna, siendo falsa, hace algo grave o que no se deshace? Si la hay, esa acción necesita otro control: un dato que el texto no elige, un tope o una persona que confirme.

Y si con los campos cerrados el paso siguiente es siempre el mismo, quizás el segundo modelo sobre. Un `if` alcanza.

## Para decidir

La relojería quiere sumar un campo `detalle`, de hasta 80 letras, para que quien repara sepa qué le pasa al reloj. Antes del chequeo, escribí si lo sumarías y quién lo leería.

## Para llevarte

- Preguntá quién hace cumplir la separación. Si depende de que el modelo haga caso, es una ayuda, no un límite.
- Sacarle las herramientas a quien lee sirve si también se limita lo que puede pasarle a quien actúa.
- Un campo cerrado lo define una lista y lo controla el programa, con valores enteros y sin campos de más.
- El validador no sabe si un dato es cierto. Contá las respuestas posibles y mirá la peor.

> **Fuente:** que la salida del lector tenga que cumplir condiciones antes de llegar a un modelo con herramientas está adaptado de los patrones 3 y 4 del §3.1 de [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837), de Luca Beurer-Kellner y colegas, en inglés, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: resumen con palabras propias. Las reglas del validador, la cuenta y el caso son propios.
