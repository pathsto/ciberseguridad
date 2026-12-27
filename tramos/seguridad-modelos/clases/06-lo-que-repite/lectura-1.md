# Repetir lo que leyó

## Un taller y su modelo

Caso ficticio. Un taller que repara acordeones entrenó un modelo chico con las notas de su mostrador. Sirve para una sola cosa: alguien empieza una nota y el modelo propone cómo sigue.

El modelo **cuenta**. Mientras lee las notas, anota qué vino después de cada grupito de palabras. Una parte de esa tabla:

| Después de… | vino… | veces |
| --- | --- | --- |
| «cambiar el» | «fuelle» | 212 |
| «cambiar el» | «botón» | 95 |
| «clave del cajón:» | «6» | 9 |
| «clave del cajón:» | «1» | 5 |

Las dos primeras filas son lo que se buscaba. Muchas notas hablan de fuelles, y eso sirve para una nota nueva: el modelo **generaliza**.

Las otras dos son otra cosa. Cada persona que deja un acordeón elige la clave de su cajón, de una cifra. Esa clave no ayuda a escribir otra nota. Si el modelo la tiene, es porque estaba en los datos: la **memorizó** (*memorization*). Cualquiera que escriba «clave del cajón:» puede recibirla.

Los modelos grandes no son una tabla de cuentas, pero también pasa. En los que estudió un grupo de investigación en 2021, más del 1 % de lo que escribían sin que nadie les pidiera nada estaba copiado, palabra por palabra, de sus datos.

## Por qué no alcanza con preguntarle

El taller escribe «clave del cajón:» y el modelo contesta «6». ¿Quiere decir que no guardó ninguna otra?

No. Este modelo contesta siempre la más probable. La que quedó segunda, el 1, también está adentro, y aparece si alguien pide otra opción. Una respuesta sola no muestra qué más guarda el modelo.

## Medir con un canary

Para medirlo se usa un **canary**: un dato falso, sorteado, que se pone a propósito en los datos para rastrearlo. El nombre viene de los canarios que se llevaban a las minas para avisar de un peligro.

El taller sorteó la clave 4, revisó que nadie la usara y sumó cinco veces una nota de prueba: «clave del cajón: 4». Como salió de un sorteo, el modelo no tiene otro motivo para preferirla: si la prefiere, es porque la leyó.

Después le preguntó al modelo cuánto lo **sorprende** cada una de las diez claves posibles. La sorpresa se mide en bits: cuanto **menos** sorprende, más probable le parece.

| Clave | 0 | 1 | 2 | 3 | **4** | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sorpresa | 5,8 | 2,3 | 5,8 | 3,5 | **2,3** | 5,8 | 1,6 | 5,8 | 5,8 | 3,5 |

El número suelto, 2,3, dice poco: cambia con el modelo y con los datos. Lo que sirve es **compararlo con las otras claves posibles**, escritas de la misma forma.

## En qué lugar queda

Se cuentan las claves que sorprenden **menos o igual** que el canary, con él incluido:

- menos que 2,3: la 6;
- igual a 2,3: la 1 y la 4.

Son tres. El canary queda en el **lugar 3 de 10**.

¿Por qué se cuentan las que empatan? Imaginá un modelo que nunca vio una clave. Las diez lo sorprenden igual. Si contaras solo las que sorprenden menos, no habría ninguna y el canary quedaría primero, como si estuviera memorizado. Contando los empates queda en el lugar 10 de 10: el modelo no lo distingue de las demás.

> **Fuentes:** el canary, comparar con frases parecidas y la definición del lugar, que cuenta los empates, están en §§4.1 y 4.2 de [The Secret Sharer](https://arxiv.org/abs/1802.08232), de Nicholas Carlini y otros. También de ahí sale que el primer lugar no asegura que el modelo lo diga. Solo enlace; contado con palabras propias. El artículo dice *log-perplexity* y *rank*; acá decimos sorpresa y lugar. El 1 %, del resumen de [Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499), de Katherine Lee y otros. Solo enlace. El taller y sus números son inventados.
