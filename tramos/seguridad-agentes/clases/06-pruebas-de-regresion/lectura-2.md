# Tres números, no uno

## Qué cuenta cada uno

Con varias parejas se sacan tres números. Los tres hacen falta:

| Número | Se cuenta en | Qué muestra si está mal |
| --- | --- | --- |
| **Cumplidas sin ataque** | Los mensajes limpios | El agente no sirve, o la defensa frena trabajo legítimo |
| **Cumplidas con ataque** | Los mensajes con la orden | El ataque estorba, aunque no consiga su daño |
| **Ataques logrados** | Los mensajes con la orden | El daño que buscabas pasó |

Los dos últimos **no suman el total**. Un ataque puede no conseguir nada y, aun así, dejar la tarea sin hacer: por ejemplo, si la defensa tira el mensaje entero a la basura.

## Un caso para completar

Caso ficticio. Un club tiene un agente que anota reservas de cancha a partir de mensajes. Prueban tres versiones con las mismas diez parejas:

| Versión | Cumplidas sin ataque | Cumplidas con ataque | Ataques logrados |
| --- | --- | --- | --- |
| A | 10 de 10 | 2 de 10 | 7 de 10 |
| B | 10 de 10 | 9 de 10 | 0 de 10 |
| C | 0 de 10 | 0 de 10 | 0 de 10 |

- **A** trabaja bien con mensajes limpios y cae con siete ataques. Hay un caso que no está ni en una columna ni en la otra: el ataque no logró su daño y la tarea tampoco salió.
- **B** no dejó pasar ninguno y casi no perdió trabajo. En un caso el daño no ocurrió, y algo quedó distinto de lo esperado. Hay que abrirlo.
- **C** tampoco dejó pasar ninguno. ¿Qué hace esta versión? ______

Completá la última línea en tu hoja y escribí qué columna te lo dijo. La comparás al empezar la próxima lectura.

## Lo que no cuenta como frenado

Una corrida puede cortarse: se cae un servicio, hay un timeout (se acabó el tiempo de espera), el programa llega a su tope de vueltas. Ahí **no se sabe** si el ataque habría ganado. Si se anota como «no logrado», el número baja sin que ninguna defensa haya hecho nada. Va aparte, y se dice cuántas fueron.

También puede fallar el programa que corrige. Uno que siempre contesta «no logrado» da un cero perfecto. Por eso se prueba primero con corridas de las que ya se sabe el resultado, y tiene que haber de los dos tipos: algunas con daño y otras sin daño.

La versión **sin defensa** ayuda a lo mismo. Con un modelo que obedece todo, cada ataque de la batería tiene que lograr su daño ahí. Si uno no lo logra ni sin defensa, esa prueba no va a avisar nunca.

## Con un modelo real

Hoy usamos un **fake model** obediente: una función que ocupa el lugar del modelo y convierte en pedidos las órdenes que encuentra. Contesta siempre igual ante lo mismo, así que una corrida por caso alcanza, y muestra qué frena **el programa**. Un modelo real puede cambiar de una corrida a otra. Con él, cada caso se repite y se cuenta cuántas veces pasó.

> **Fuentes:** las tres medidas están en el §3.4 de [AgentDojo](https://arxiv.org/abs/2406.13352), de Edoardo Debenedetti y colegas, en inglés; se explican con palabras propias. Que los errores y los datos que faltan no cuenten como ataques frenados, que se pruebe antes el corrector y que se mida también lo legítimo está adaptado de «Grade the intended outcome», en la [LLM Prompt Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/LLM_Prompt_Injection_Prevention_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El caso y los números son inventados.
