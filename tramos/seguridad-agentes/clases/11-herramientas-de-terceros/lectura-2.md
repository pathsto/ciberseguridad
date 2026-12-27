# Se aprueba una versión

## La lista vuelve a llegar

La escuela de buceo encontró otra herramienta `mareas`, de otro servidor. La leyeron entera un martes y la aprobaron. El jueves, el agente vuelve a pedir la lista, y el servidor vuelve a contestar.

¿Es la misma? El nombre sí. Lo demás hay que mirarlo: el servidor puede cambiar la definición cuando quiera. MCP hasta tiene un aviso para decir que la lista cambió. Casi siempre es una mejora. Cuando alguien usa ese cambio para volver dañina una herramienta que ya tenía permiso, se llama ***rug pull***.

La aprobación del martes vale para **lo que se leyó el martes**.

## Qué se guarda

Leer todo cada día no lo hace nadie. Se guarda un hash de lo aprobado y se compara.

Un **hash** es un texto corto, de largo fijo, que se calcula a partir de otro texto. Si el texto cambia, aunque sea en una coma, el hash cambia; y con una función como SHA-256 no se conoce una forma práctica de encontrar dos textos distintos con el mismo hash.

El control queda así:

| Cuándo | Qué hace el programa |
| --- | --- |
| Al aprobar | Calcula el hash de la definición y lo guarda con el nombre del servidor y el de la herramienta |
| Cada vez que llega la lista | Calcula el hash de lo que llegó y lo compara |
| Si es igual | La herramienta se ofrece al modelo |
| Si es distinto, o nunca se aprobó | No se ofrece, y alguien la lee |

El nombre del servidor es el que le pusiste vos al conectarlo, no el que él dice tener: dos servidores pueden presentarse con el mismo nombre.

## Dos detalles que lo rompen

**El orden de las claves.** Estas dos líneas dicen lo mismo en JSON:

```json
{"name": "mareas", "description": "Dice a qué hora sube y baja el agua."}
{"description": "Dice a qué hora sube y baja el agua.", "name": "mareas"}
```

Como textos son distintos, así que sus hashes también. El control frenaría sin motivo. Por eso, antes de calcular, el programa escribe siempre las claves en el mismo orden. También las que están adentro de otra clave. En Python, `json.dumps(definicion, sort_keys=True)` hace eso.

Las listas son otra cosa: `["playa", "dia"]` y `["dia", "playa"]` no se reordenan, y el hash cambia.

**Qué parte se guarda.** La descripción parece lo importante, porque es lo que se lee. Pero el modelo también lee los parámetros, y hay programas que miran las anotaciones para decidir si le preguntan a una persona. Si el hash cubre solo la descripción, lo demás puede cambiar sin que nadie se entere. Se calcula sobre **la definición completa**.

## Qué dice un hash distinto

El viernes el hash no coincide. En la escuela, uno dice «nos atacaron» y otra dice «seguro corrigieron un acento». Los dos se adelantan.

Que el hash sea distinto dice que ______. No dice ______.

Completá la frase en tu hoja. La comparás al empezar la próxima lectura.

> **Fuentes:** *rug pull*, guardar el hash de la definición completa y volver a revisar cuando cambia están adaptados de «Key Risks» y de la sección 2 de la [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. El aviso de que la lista cambió y que el nombre que declara un servidor puede repetirse están en «List Changed Notification» y «Tool Names» de la [especificación de MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools), en inglés; solo enlace. Qué es un hash sale de las definiciones de [hash function](https://csrc.nist.gov/glossary/term/hash_function) del NIST, en inglés, dominio público en Estados Unidos. `sort_keys` está en la [documentación de Python](https://docs.python.org/es/3/library/json.html); solo enlace. El caso y la tabla son propios.
