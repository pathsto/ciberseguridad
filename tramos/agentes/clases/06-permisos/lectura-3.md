# La decisión, antes de cada ejecución

Para comparar con tu tabla: `abrir_archivo` es abierta. Lo que hace falta es el horario, así que se cambia por algo como `ver_horario()`, que lee ese archivo y nada más. «Solo lee» no alcanza para dejarla: con otra ruta, lee otra cosa.

## Tres preguntas en orden

Achicar la lista no resuelve todo. `crear_tarea` hace falta, y con `equipo` E-1 está mal. Por eso, antes de cada ejecución, una función mira el pedido:

1. **La herramienta.** ¿Está en la tabla para este tipo de tarea? Una consulta no necesita crear nada.
2. **Los argumentos.** ¿Son los de la tabla, ni de más ni de menos? Uno de más puede ser un campo que el modelo no tiene que tocar, como quién hizo la tarea.
3. **Los valores.** ¿Cada uno está entre los que esta tarea permite?

Si las tres dan que sí, se ejecuta. Si no, no se ejecuta nada.

## Lo que nadie previó

Hay dos maneras de escribir esa función:

- **Enumerar lo prohibido** y permitir el resto. Lo que alguien se olvidó de anotar, pasa.
- **Enumerar lo permitido** y rechazar el resto. Lo que alguien se olvidó de anotar, se rechaza.

Las dos listas van a tener olvidos. Con la segunda, un olvido se nota porque algo que tenía que andar no anda. Con la primera se puede notar tarde, por lo que ya pasó. Por eso la función de esta clase rechaza todo lo que no está en la tabla o no es de la tarea, y tiene un solo lugar que permite, después de los tres controles.

## Qué se le contesta al modelo

El rechazo vuelve como un resultado más, con su motivo:

```python
{"error": "rechazado: equipo E-1 no es de esta tarea"}
```

Con eso, el modelo puede corregir el pedido o cerrar diciendo que no pudo. También puede insistir: pedir lo mismo, probar otra herramienta o escribir que es urgente. La función contesta igual cada vez, porque ni la tabla ni la tarea cambiaron. No lee la conversación, así que nada de lo que se diga ahí la convence.

## Lo que no decide

| Qué puede pasar | ¿Lo frena? |
| --- | --- |
| Crear una tarea para otro equipo | Sí |
| Avisar al área correcta algo falso | No: compara el área, no sabe si el texto es cierto |
| Elegir, entre dos acciones permitidas, la que no convenía | No: las dos están permitidas |
| Decir «Listo» después de un rechazo | No: evita el cambio, no la frase |
| Un cambio hecho por otro camino, sin pasar por la función | No: solo cuenta lo que pasa por ella |

Quedan afuera otras dos cosas. Una acción permitida que no se puede deshacer puede necesitar, además, que una persona la confirme. Y acá el agente se llama siempre `agente-mesa`, un nombre fijo que escribe el programa. Cómo demuestra un agente quién es, y con qué token (un permiso que se presenta en cada pedido), se ve en Seguridad de sistemas.

## Para decidir

Caso ficticio. Un agente de una imprenta puede cambiar la cantidad de copias de un trabajo. La tarea dice `{"trabajo": ["T-40"], "copias": ["200"]}`. El modelo pide T-40 con 2000 copias. Escribí qué contesta la función, con qué motivo, y un pedido que tendría que permitir para comprobar que no rechaza todo.

## Para llevarte

- Una regla en el prompt puede ayudar al modelo. La que frena está en el programa, entre el pedido y la ejecución.
- Primero, menos herramientas y más chicas. Después, controlar cada pedido.
- Se mira herramienta, argumentos y tarea. La tarea no la escribe el modelo.
- Lo que no está permitido se rechaza. Y se prueban los dos lados: lo que tiene que poder y lo que no.

> **Fuente:** que cada pedido se comprueba contra las reglas antes de llegar al otro sistema, de la medida 7 de [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), de OWASP GenAI Security Project. Que una herramienta desconocida se rechaza y que el motivo vuelve al agente, de «Tool Authorization Middleware» y «Coding Agents: Pre-Execution Hooks», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP. Las dos, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Las tres preguntas, la tabla y los casos son propios.
