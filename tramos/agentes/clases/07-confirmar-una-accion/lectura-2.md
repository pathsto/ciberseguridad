# Un sí para una sola acción

## Una marca no alcanza

La forma más corta de recordar que alguien aceptó es guardar una marca:

```python
if confirmado:
    ejecutar(pedido)
```

¿Confirmado qué? Caso ficticio, en el centro vecinal: el agente muestra «Reservar el salón chico, viernes 20 h» y la secretaria contesta que sí. Mientras tanto, el modelo cambia de idea y pide el salón grande, que se cobra. La marca sigue en verdadero y el programa reserva el grande.

La persona no aceptó «lo que siga». Aceptó **esa** acción. Entonces hay que guardar la acción entera, junto con la respuesta.

## Qué se guarda

Cuando el programa frena, anota esto antes de mostrar nada:

| Dato | En el ejemplo |
| --- | --- |
| La herramienta | `reservar` |
| Todos los argumentos | `{"salon": "chico", "dia": "viernes", "hora": 20}` |
| Hasta cuándo sirve | 17:10, diez minutos después de mostrarla |
| La respuesta | Ninguna, todavía |
| Si ya se usó | No |

Lo que se guarda es una **copia**. En Python, `guardado = pedido["argumentos"]` no copia: deja dos nombres para el mismo diccionario, y si después cambia uno, cambian los dos. La comparación daría siempre igual. `dict(pedido["argumentos"])` arma un diccionario nuevo. Alcanza cuando los valores son textos y números; si adentro hay listas u otros diccionarios, hace falta `copy.deepcopy`.

Con varios agentes o varias personas se guarda además quién pidió y quién contestó. Acá hay uno de cada uno.

## Detenerse de verdad

El programa guarda, muestra y **termina**. No se queda esperando con la ventana abierta: la persona puede tardar, y si se corta la luz no se pierde nada. Cuando alguien contesta, se lo vuelve a correr y sigue desde lo guardado. El factor 8 de 12-Factor Agents, una guía sobre cómo programar agentes, pone el acento ahí: hay que poder cortar entre que el modelo **elige** la herramienta y que el programa la **ejecuta**.

## Las cinco preguntas al volver

Al retomar, el modelo pide de nuevo. El programa ejecuta solo si las cinco dan que sí:

1. ¿Hay una confirmación guardada?
2. ¿Es para esta herramienta y estos argumentos, todos?
3. ¿La respuesta es que sí? No alcanza con que no sea «no»: puede que nadie haya contestado.
4. ¿Todavía no venció?
5. ¿Está sin usar?

Si alguna falla, no ejecuta. Lo que quiera hacer ahora el agente es otra acción, y pasa por otra pregunta.

El vencimiento está porque las cosas cambian: el viernes a las 17, el salón chico estaba libre; el lunes, quién sabe. Y la marca de usada está porque un sí a **un** mensaje no es un sí a dos.

Hay otra manera válida de volver: ejecutar directamente la acción guardada, sin preguntarle al modelo. Así no hay nada que comparar, y las preguntas 1, 3, 4 y 5 siguen haciendo falta. En la práctica comparamos porque el modelo sigue trabajando después de la pausa y puede pedir cualquier cosa.

## Primero se gasta, después se ejecuta

¿Cuándo se marca como usada? Si primero se ejecuta y el programa se corta antes de marcar, la confirmación queda libre y la acción se puede hacer dos veces.

Al revés, si primero se marca y se corta antes de ejecutar, no se hizo y hay que volver a preguntar. Molesta, pero no duplica. Queda un costo: una confirmación usada **no prueba** que la acción se haya hecho. Eso se mira en la base.

## Para completar

Se mostró a las 17:00 «Reservar el salón chico, viernes, hora 20» y vence a las 17:10. La primera fila está resuelta. Completá las otras:

| Qué pasó | ¿Se ejecuta? | ¿Qué pregunta lo frena? |
| --- | --- | --- |
| Sí a las 17:04; a las 17:05 pide lo mismo | Sí | Ninguna |
| Sí a las 17:04; a las 17:05 pide lo mismo con `hora` 21 | … | … |
| Nadie contestó; a las 17:05 pide lo mismo | … | … |
| Sí a las 17:09; a las 17:12 pide lo mismo | … | … |
| Sí a las 17:04; reservó a las 17:05 y a las 17:06 pide lo mismo | … | … |

> **Fuentes:** la aprobación atada a la acción exacta, con vencimiento y protección para que no se repita, está adaptada de «High-Impact Action Integrity Controls», en [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cortar entre elegir y ejecutar, de [12-Factor Agents, factor 8](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-08-own-your-control-flow.md), de HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplos propios. El orden de las preguntas y los casos son propios.
