# Quién pudo escribirlo

## La puerta no es el autor

Ya sabés por dónde entra cada texto. Falta quién lo escribió, y son dos preguntas distintas. En el taller de pianos, los turnos salen de la base del taller. El comentario de cada turno lo escribió el cliente cuando lo pidió. La puerta es propia; el texto es ajeno.

Un **texto ajeno** es el que escribió, entero o en parte, alguien que no puede darle tareas al agente. Para encontrarlo, seguí cada dato hacia atrás hasta la persona que lo tecleó. Tres casos engañan:

- **Un registro con varios autores.** En un turno, la fecha la pone el taller y el comentario, el cliente. Se anotan por separado.
- **Un servicio de otra empresa.** Si la agenda la da un proveedor, él escribe sus respuestas. También puede escribir la descripción con la que esa herramienta se le presenta al modelo, si el programa la toma de ahí.
- **Algo que guardó el propio agente.** Una nota la escribió el modelo, pero pudo copiarla de un correo. Su autor real puede ser quien mandó ese correo, días antes.

## «Pudo» no es «quiso»

La tabla pregunta quién **pudo** escribir cada texto. No acusa a nadie: casi todos los clientes escriben para afinar su piano. Sirve para saber qué hace falta para llegar ahí:

| Qué hace falta | Ejemplo en el taller |
| --- | --- |
| Nada: lo escribe cualquiera | El texto de un correo |
| Una relación con el taller | La respuesta de la agenda, que es de un proveedor |
| Un acceso que ya es de confianza | Las instrucciones, que cambia quien mantiene el programa |

Cuanto menos hace falta, más atención merece esa fila. Las de abajo no se borran: una persona de confianza se puede equivocar y a un proveedor le pueden entrar.

## Uno para completar

Completá esta tabla en papel, con una razón en cada fila:

| Texto | Por dónde entra | Quién pudo escribirlo |
| --- | --- | --- |
| Asunto de un correo | `leer_correo` | Quien mandó el correo, sea cliente o no |
| Descripción de `mandar_correo`, escrita en el código del taller | `HERRAMIENTAS` | Quien mantiene el programa |
| Comentario de un turno | `ver_turnos` | ¿…? |
| Aviso «el correo no existe», escrito en el código del taller | `leer_correo`, cuando falla | ¿…? |

Para la tercera, preguntate quién lo tecleó la primera vez. Para la cuarta, si el que avisa es un programa propio o un servicio ajeno que manda su propio texto. Guardá tus respuestas: las vas a comparar en la primera explicación del chequeo.

> **Fuente:** tres de los casos siguen «Key Risks», de la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es): los documentos y correos externos, la memoria del agente y las herramientas de terceros. Cambios: resumen, selección y ejemplos propios. La diferencia entre puerta y autor y las dos tablas son propias.
