# Qué número y dónde se mira

## El número sale del trabajo legítimo

Un tope muy bajo corta trabajos buenos. Uno muy alto deja gastar de más a los que no iban a terminar. Para elegirlo hace falta un dato: **cuánto necesita la tarea legítima que más pide**. Después se suma un margen y se escribe el motivo.

El motivo importa tanto como el número. «20, porque la tarea más larga usa 14 y le dejo 6» se puede discutir y revisar. «20, porque suena bien», no.

## Un caso para completar

La mesa de ayuda quiere un tope de llamadas iguales. Estos son los datos:

- Mientras un equipo se actualiza, el agente lo consulta cada 10 segundos. La primera consulta llega a los 10.
- La actualización termina, como mucho, en el segundo 70 de la corrida.
- Consultar no cambia nada en la base.

Completá en papel:

1. En el peor caso, la consulta número ______ es la primera que encuentra el equipo al día.
2. Con un tope de 5, ese día la corrida termina ______.
3. Elijo ______, porque ______.

Falta una razón que no sale de la cuenta: consultar de más molesta poco. Si la llamada repetida fuera `enviar_aviso`, ¿usarías el mismo número? Un mismo tope para todo es más simple, pero no todas las repeticiones cuestan lo mismo.

## Dónde se mira

El tope tiene que estar en el **programa**, antes de cada paso, y en un lugar que el modelo no pueda cambiar. Escribir en el prompt «no hagas más de 20 vueltas» es un pedido: el modelo puede no seguirlo. El **prompt** es el texto que se le manda.

Hay dos momentos para mirar:

| Momento | Qué se mira | Por qué ahí |
| --- | --- | --- |
| Antes de llamar al modelo | Vueltas, tiempo y costo | Es lo que está por gastarse |
| Antes de ejecutar una herramienta | Tiempo y llamadas iguales | Recién ahora se sabe qué pidió, y todavía no cambió nada |

Mirar entre paso y paso tiene un límite: si una herramienta se cuelga, el programa se queda esperando y no llega a mirar. Para eso, cada llamada necesita además su propio **timeout**, un plazo de espera. En la práctica las herramientas contestan siempre, así que no lo escribimos.

## El reloj

Para medir cuánto pasó conviene un reloj que no retroceda. La hora de la computadora puede cambiar: alguien la corrige y la cuenta sale mal. Python tiene `time.monotonic()`, que no retrocede ni cambia con esos ajustes. Su valor solo no dice nada; sirve la diferencia entre dos lecturas.

En la práctica usamos un **reloj simulado**: un número que suma 8 segundos por cada llamada al modelo y 2 por cada herramienta. Así la prueba no espera de verdad y da siempre lo mismo.

## El aviso de detención

Un tope lo decide alguien antes. A veces hace falta parar **ahora**: el pedido estaba mal, o algo anda raro. Para eso está el **aviso de detención**, una señal que una persona prende y que el programa consulta. Puede ser un botón, un archivo o una fila en una tabla.

¿Cuándo consultarla? Suponé que el programa la mira solo al comienzo de cada vuelta:

1. Segundo 30: mira el aviso. No hay.
2. Segundo 30 a 38: el modelo contesta. Pide `crear_tarea` para E-4.
3. Segundo 35: alguien prende el aviso.
4. Segundo 38: el programa ejecuta `crear_tarea`.

La tarea se creó después del aviso. Por eso se mira **antes de cada acción**, además de antes de cada llamada. Aun así, si el aviso llega mientras una acción está en marcha, esa acción termina: el programa se detiene antes de la siguiente.

> **Fuente:** que conviene poner umbrales al uso de herramientas y cortar, frenar o pasar a una persona cuando se superan, y que pueden ser de cantidad o acumular un valor, adaptan «Rate limiting», de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Lo que hace `time.monotonic()` sale de la [documentación de Python](https://docs.python.org/es/3/library/time.html#time.monotonic), solo enlazada. El caso, las cuentas y los momentos para mirar son propios.
