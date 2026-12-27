# Hacerse cargo de lo que quedó

Para comparar con tus notas de la lectura 2: la cuenta da una, P-3. Pudo empezar porque estaba en la cola con una autorización firmada, y al programa le alcanza con eso. Se puede frenar la cola o anular la autorización.

## Lo abierto menos lo cerrado

Un agente que se corta deja cosas por la mitad. Para encontrarlas no hace falta acordarse: cada cosa se **abre** con un renglón del registro y se **cierra** con otro. Lo que se abrió y no se cerró está pendiente.

| Pendiente | Lo abre | Lo cierra | Por qué importa |
| --- | --- | --- | --- |
| **Acción a medias** | empieza | termina | Puede haber cortado algo sin avisarle a nadie |
| **Pedido en la cola** | entra | empieza o se rechaza | Si alguien abre la cola, arranca |
| **Bloqueo vigente** | bloquea | levanta | Alguien no puede trabajar |
| **Autorización sin usar** | se firma | se usa o se anula | Todavía permite una acción |
| **Alerta sin atender** | llega | se atiende | La esperaba el agente, y ya no la mira nadie |

Sirve si el registro está completo y anota los dos renglones. Si no, falta mirar la cosa misma.

## Cada pendiente, con alguien

«Lo ve el equipo» quiere decir que quizá no lo vea nadie. Cada fila lleva **el nombre de una persona**, que además esté: no vale quien termina su turno, salvo que lo resuelva antes de irse.

Un bloqueo que vence también necesita a alguien. El programa lo levanta a su hora, pero no sabe si hacía falta levantarlo antes, ni si quien lo sufre se enteró.

Las autorizaciones sin usar se anulan. Se firmaron para un agente en el que se confiaba.

La **nota** para quien sigue el turno sale del registro. Lo que dijo el agente va aparte, como algo que dijo.

## Antes de necesitarlo

Tres cosas se escriben en un día tranquilo:

1. **Las señales que obligan a cortar.** Tienen que dar lo mismo a dos personas: «empezó una acción que pide autorización y no la trae», no «el agente anda raro».
2. **Quién corta sin pedir permiso.** Si hay que despertar a alguien para poder frenar, el agente sigue mientras tanto. Quien corta avisa después. Cortar también cuesta: las alertas pasan a esperar a una persona.
3. **Qué se comprueba antes de volver a encenderlo.** Que se sepa la causa y esté corregida, que no queden pedidos viejos en la cola, que sus permisos sean los que hacen falta y que el corte se haya vuelto a probar. Después, lo aprueba una persona con nombre. OWASP pide esa aprobación y volver a verificar de qué depende el agente.

## Para decidir sin ayuda

Caso ficticio. En un club de ajedrez cortaron a un agente a las 20:00. Ahora son las 21:00. Anotá, para cada una, si está pendiente y qué harías:

- **a)** El registro dice que empezó a bloquear la cuenta `torneos` a las 19:59. No dice que haya terminado. El bloqueo vence a las 22:00.
- **b)** El agente escribió «alerta 12 resuelta». En el registro, su pedido entró en la cola a las 19:58 y no hay nada más.
- **c)** El bloqueo de la cuenta `socios` venció a las 20:30 y el programa lo levantó.

## Para llevarte

- Terminar un proceso no vacía la cola ni deshace lo hecho.
- El corte se comprueba en el registro del sistema: ninguna acción pedida por un agente empieza después.
- Se prueba en más de un momento, y uno se elige al azar.
- Lo que quedó es lo abierto menos lo cerrado, y cada pendiente lleva el nombre de una persona.

> **Fuente:** partir de una base confiable, volver a verificar al agente y sus dependencias, y que lo apruebe una persona antes de que vuelva, adaptado de la medida 7 de ASI10 en [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y resumen. La tabla, las señales y los casos son propios.
