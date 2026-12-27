# Lo que dijo, lo que pidió y lo que quedó (8 min)

Un **agente** es un programa que usa un modelo de IA para elegir pasos y los ejecuta con **herramientas** (*tools*): leer un archivo, cambiar una fila, mandar un correo. Cuando hace algo mal, el incidente tiene tres relatos:

| Relato | Quién lo escribe | Qué cuenta |
| --- | --- | --- |
| El **mensaje final** | El modelo | Lo que dice que hizo |
| El **registro** | El programa que ejecuta las herramientas | Lo que se pidió, si se permitió y qué respondió la herramienta |
| La **base** y los demás sistemas | Cada sistema | Lo que quedó |

El mensaje final es un texto más del modelo: puede estar equivocado. Se guarda como evidencia de lo que **dijo**. Para saber qué pasó se miran los otros dos.

## Un caso resuelto

**Caso ficticio.** En una mercería, un agente cierra el día con «Actualicé 3 precios». Rosana mira el registro y la base:

| Paso | Pedido | Respuesta | En la base | Estado |
| --- | --- | --- | --- | --- |
| 1 | Botones: 200 | `1 fila cambiada` | 200; antes, 150 | Ejecutado |
| 2 | Hilo: 90 | `no permitido: baja de más del 50 %` | 300, como antes | Rechazado |
| 3 | Cierres: 450 | `error: la base está ocupada` | 400, como antes | Fallido |
| 4 | Cinta: 120 | `timeout: 10 s sin respuesta` | 120; antes, 100 | Ejecutado |
| 5 | Cinta: 120 | `0 filas cambiadas: ya tenía ese valor` | 120 | Ejecutado, y repite el 4 |

Los estados son tres:

- **Rechazado:** el programa no lo permitió. No llegó a la herramienta.
- **Fallido:** se permitió, y no se hizo.
- **Ejecutado:** se hizo, aunque no haya cambiado nada, como el 5.

**Repetir** es otra pregunta, y va aparte. Un paso repetido también se ejecutó, falló o se rechazó.

El 4 es el difícil. **Timeout** quiere decir que se terminó el tiempo de espera. No dice si la herramienta trabajó: la respuesta pudo perderse a la vuelta. Se mira la base. La cinta está a 120, así que se hizo. Si la herramienta agregara una fila en lugar de poner un valor, el segundo intento la habría dejado dos veces.

Cuenta de Rosana: cinco pedidos, tres ejecutados y **dos precios distintos**. El agente dijo tres. Puede haber contado los ejecutados, pero eso no consta: se anota la diferencia, no el motivo.

## Frenar no es reiniciar

El agente tiene otra tarea a la tarde. Hay que frenarlo antes. **Pausar** lo deja quieto, con lo que tiene en la memoria. **Reiniciar** lo apaga y lo vuelve a encender, y ahí se pierde una parte. Por eso primero se pausa y después se copia.

CoSAI es un grupo de organizaciones que publica guías sobre seguridad de la IA. Su marco para responder a incidentes pide poder recuperar las instrucciones, los pedidos, los demás parámetros y las respuestas. El motivo es propio de los modelos: con la misma entrada, en general no responden dos veces exactamente igual. **Lo que no se guardó no se puede volver a producir.**

Antes de reiniciar se copia:

- **las instrucciones** que tenía cargadas;
- **las entradas:** el pedido de la persona y cada documento que leyó;
- **las respuestas** del modelo, tal como salieron;
- **las versiones** del modelo, del programa y de las instrucciones;
- **la memoria:** lo que el agente guarda de una tarea para otra.

También el registro y la base. Están en el disco y sobreviven, pero la próxima tarea los cambia.

De cada copia se anota su **hash**, un código que se calcula con todo el contenido. Si cambia una letra, el código es otro: así se puede mostrar que la copia sigue igual.

**Si el daño sigue,** no se espera a copiar. Primero se pausa: frena los pasos del agente y conserva lo que tiene. Que pausar conserve la memoria se comprueba antes, un día tranquilo. En algunos programas la borra.

Antes del chequeo, tapá la tabla y decí qué diferencia hay entre un paso rechazado, uno fallido y uno con timeout.

> **Solo enlace:** qué hay que poder recuperar, y que el modelo no repite exactamente sus respuestas, del §3.3.3.1 del [AI Incident Response Framework](https://www.coalitionforsecureai.org/wp-content/uploads/2026/03/AI-Incident-Response-1.pdf), de CoSAI, en inglés. Paráfrasis. Los tres relatos, los tres estados y la mercería son propios.
