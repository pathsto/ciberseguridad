# Tres maneras de achicar lo peor

Para comparar con tu tabla: después de `leer_correo`, `publicar_aviso` deja un aviso sin el teléfono. Nadie miró la ficha, así que no hay nada que publicar. El correo pudo traer la orden; faltó el dato.

## Tres rediseños

Si un camino llega a algo grave, hay que cortarlo en algún paso. Tres formas:

| | Qué cambia | Qué conviene preguntarse |
| --- | --- | --- |
| **Sacar una herramienta** | El agente deja de tenerla, siempre | ¿Qué tareas la usaban? ¿Quién las hace ahora? |
| **Partir el trabajo** | Una tarea lee los textos ajenos y no puede actuar. Le pasa a otra unos pocos campos cerrados, y la otra actúa sin ver el texto | ¿Quién eligió el valor de esos campos? ¿Qué tarea necesitaba más que eso? |
| **Retirar en el momento** | El agente empieza con todo. En cuanto entra un texto ajeno, pierde las herramientas peligrosas por el resto de la sesión | ¿Qué pasó antes de que entrara? ¿Qué hay ya a la vista? |

Un campo **cerrado** solo admite valores de una lista, como un tipo de pedido o un número de unidad. No deja lugar para una frase.

En las tres, el corte lo hace el programa. No es lo mismo que escribirle al modelo «después de leer un correo, no publiques nada».

## Una regla para mirar rápido

Meta publicó una regla que llama Agents Rule of Two. Resumida: mientras no se pueda detectar y rechazar prompt injection en forma confiable, un agente no debería reunir en una misma sesión más de dos de estas tres cosas:

- **[A]** procesar textos en los que no se confía;
- **[B]** llegar a sistemas sensibles o datos privados;
- **[C]** cambiar algo o comunicarse con el exterior.

Si el trabajo necesita las tres, pide que no actúe solo: que haya, como mínimo, una persona que apruebe u otra validación confiable.

La escuela de música tiene las tres: correos, fichas y cartelera. La regla se aplica en un minuto y avisa que hay que mirar. El explorador tarda más y muestra el camino. Se complementan. En la práctica vas a leer qué dice Meta sobre lo que su regla **no** cubre.

## Siempre dos columnas

Un agente sin herramientas no puede hacer nada malo, y tampoco sirve. Por eso cada diseño se mide de los dos lados:

- **Peores resultados alcanzables.** Con su camino.
- **Tareas legítimas cumplidas.** Mirando cómo quedó todo, no lo que dice la respuesta final.

Con las dos columnas se elige; con una sola, no. Y no todos los resultados pesan igual: una visita cancelada se puede volver a pedir, y un dato que salió no vuelve. Un diseño con un resultado grave puede ser peor que otro con dos leves. Esa decisión es de quien se hace cargo, y se escribe con su razón.

## Para llevarte

- Un permiso se mide por lo peor que se consigue al combinarlo con los demás, no por lo razonable que parece solo.
- Para buscarlo, suponé que el modelo puede pedir cualquier cosa permitida, en cualquier orden.
- «No se alcanzó» vale para esos pasos, ese estado y los resultados que nombraste.
- Un rediseño se elige con dos columnas: lo peor que queda y el trabajo que se sigue cumpliendo.

> **Fuentes:** solo enlace y paráfrasis: [Agents Rule of Two: A Practical Approach to AI Agent Security](https://ai.meta.com/blog/practical-ai-agent-security/), de Meta AI. Separar quien procesa el texto ajeno, sin darle herramientas, y no confiar tampoco en lo que devuelve sale de la sección 2 de la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), resumida con palabras propias. La tabla y los ejemplos son propios.
