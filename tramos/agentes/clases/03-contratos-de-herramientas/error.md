# Las notas para sumar una cuarta herramienta

Caso ficticio. La cooperativa quiere que el agente también pueda cerrar tareas, y alguien le pidió a un asistente unas notas. Están escritas para esta clase: son ordenadas y suenan seguras. **Tres de las nueve afirmaciones están equivocadas.**

Este es el contrato que se va a agregar a `contratos.json`:

```json
{
  "nombre": "cerrar_tarea",
  "descripcion": "Marca como cerrada una tarea que ya existe. No borra nada ni le avisa a nadie.",
  "cambia": "El estado de esa tarea. Se puede volver a abrir a mano.",
  "si_falla": "Si la tarea no existe o ya está cerrada, contesta con un error y no cambia nada.",
  "argumentos": {
    "type": "object",
    "properties": {
      "tarea": { "type": "integer", "description": "El número de la tarea. Por ejemplo, 7." },
      "motivo": { "type": "string", "enum": ["resuelta", "duplicada"], "description": "Por qué se cierra." },
      "nota": { "type": "string", "description": "Optativo. Una aclaración corta." }
    },
    "required": ["tarea", "motivo"],
    "additionalProperties": false
  }
}
```

«El validador» es el de la parte 4 de la práctica, con sus seis pasos y ninguno más. Hace lo que piden esos pasos, sin fallas.

> **Notas para `cerrar_tarea`**
>
> 1. Un pedido sin `nota` pasa el validador, aunque `nota` figure en `properties`.
> 2. Con `"minLength": 1` en `nota`, el validador rechaza una nota vacía.
> 3. Un pedido con `"motivo": "Resuelta"` se rechaza, porque la lista tiene `resuelta`.
> 4. Un pedido para cerrar la tarea 99 pasa el validador aunque esa tarea no exista, y es la herramienta la que tiene que contestar que no la encontró.
> 5. Si se saca `additionalProperties`, un campo `equipo` se rechaza igual: no está en `properties`.
> 6. Que `cambia` diga que no se borra nada no impide que el código borre.
> 7. Cuando un pedido se rechaza, el mensaje vuelve con el `id` de ese pedido.
> 8. Si un pedido pasa el validador y la herramienta lo cumple sin error, se cerró la tarea que la persona quería.
> 9. Un pedido a `cerrar_tareas`, en plural, se rechaza sin mirar sus argumentos.

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra: qué pedido o qué cambio probarías en el laboratorio y qué esperás ver. Para las correctas, escribí qué las sostiene. No hace falta correr nada: alcanza con escribir la prueba.

Quien sume la herramienta va a seguir las notas al pie de la letra: lo que no corrijas, lo va a dar por cierto.
