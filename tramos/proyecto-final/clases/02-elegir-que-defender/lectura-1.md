# De un temor a un escenario

## Cuatro preguntas

Un **modelado de amenazas** (*threat modeling*) es pensar, con el dibujo del sistema adelante, qué puede salir mal y qué se hace. Se ordena con cuatro preguntas:

1. ¿En qué estamos trabajando?
2. ¿Qué puede salir mal?
3. ¿Qué vamos a hacer?
4. ¿Alcanzó?

La primera ya la contestaste: es el inventario, el diagrama y la tabla de accesos de la etapa 1. Esta etapa contesta la segunda y la tercera, y deja preparada la cuarta.

## Un temor no se puede comparar

«Que nos hackeen» no dice qué pasaría ni a quién. Con eso no se elige nada. Un **escenario** cuenta una historia corta y tiene cuatro partes:

| Parte | Pregunta |
| --- | --- |
| Causa | ¿Qué lo hace posible hoy? |
| Qué pasa | ¿Qué hecho se vería? |
| A quién | ¿Quién sale dañado? |
| Evidencia | ¿Dónde viste que hoy es posible? |

La evidencia es la que separa un escenario de una película. No demuestra que haya pasado. Demuestra que la puerta está abierta.

## Un caso resuelto

Caso ficticio, la ludoteca de la etapa 1. Presta juegos de mesa. Un programa lee los correos que llegan y anota pedidos en una planilla. Una empresa externa manda los recordatorios. La última copia de la planilla tiene cinco semanas.

| | R1 | R2 |
| --- | --- | --- |
| Causa | El programa anota lo que diga el correo, sin mirar quién lo manda | La copia dejó de hacerse y nadie recibe un aviso |
| Qué pasa | Un correo hace anotar la devolución de un juego que no volvió | Alguien borra una hoja sin querer y no hay de dónde recuperarla |
| A quién | A la próxima persona que lo espera | A la ludoteca y a quienes tienen juegos |
| Evidencia | El código del programa, donde lee el correo | La fecha del último archivo de `copias/` |

Mirá tres decisiones:

1. **R2 no tiene ningún atacante.** Los errores, las roturas y los olvidos también dañan. Si todos tus escenarios tienen un villano, te falta mirar.
2. **R1 no dice si el correo fue a propósito.** Puede ser un engaño o un número mal escrito. La causa es la misma, y el arreglo también.
3. **A quién daña no siempre es la organización.** En R1 pierde alguien que no usa el sistema ese día.

## Dónde buscar

Volvé a tus tres papeles de la etapa 1:

- **Las filas con asterisco** de la tabla de accesos: alguien puede más de lo que su tarea necesita.
- **Las flechas que cruzan un límite** del diagrama: entra algo que eligió otra persona. Si lo lee un agente, suponé que alguna vez va a tomar ese texto como una orden.
- **Lo que no se sabe:** a veces la causa es que nadie está mirando.

No hace falta escribir todo lo que se te ocurra. Hacen falta escenarios distintos entre sí: si dos tienen la misma causa y el mismo daño, son uno.

> **Fuente:** las cuatro preguntas y la idea de que cada amenaza lleva una respuesta, adaptadas de «Addressing Each Question» en [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen, traducción, las cuatro partes del escenario y el ejemplo.
