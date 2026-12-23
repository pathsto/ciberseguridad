# Lo que hay que saber antes de pedir

## El ciclo, en dos frases

En un agente, el modelo no ejecuta nada: escribe qué **herramienta** (*tool*) quiere usar y con qué datos. El programa que lo rodea, el *harness*, lee ese pedido, decide si lo ejecuta y le devuelve el resultado.

Una herramienta es una función del programa: buscar un libro, anotar un préstamo, mandar un correo. El modelo no ve el código de esa función. Ve lo que el programa le cuenta de ella, y con eso elige cuál pedir y qué datos poner.

A lo que se cuenta de una herramienta le decimos acá su **contrato**.

## Un contrato que no alcanza

Caso ficticio. Una biblioteca de barrio prueba un asistente. Una de sus herramientas se describe así:

```text
renovar: Renueva.
```

Con esto, el modelo tiene que adivinar. ¿Renueva un carnet o un préstamo? ¿Qué hay que mandar, el título o un número? ¿Por cuántos días? ¿Qué pasa si otra persona está esperando el libro?

Un contrato útil contesta tres preguntas:

1. **¿Qué recibe?** Cada dato con su nombre, su tipo y si es obligatorio.
2. **¿Qué cambia?** Nada, algo que se puede corregir o algo que no se deshace.
3. **¿Cómo avisa que falló?** En qué casos no cumple y cómo quedan las cosas.

## El caso resuelto

El mismo contrato, escrito entero:

```json
{
  "nombre": "renovar_prestamo",
  "descripcion": "Alarga un préstamo que todavía no venció. No sirve para prestar un libro nuevo.",
  "cambia": "Mueve la fecha de devolución de ese préstamo. No le avisa a nadie.",
  "si_falla": "Si el préstamo venció o alguien espera el libro, contesta con un error y la fecha queda igual.",
  "argumentos": {
    "type": "object",
    "properties": {
      "prestamo": { "type": "integer", "description": "El número del préstamo. Por ejemplo, 318." },
      "dias": { "type": "integer", "enum": [7, 14], "description": "Cuántos días más." }
    },
    "required": ["prestamo", "dias"],
    "additionalProperties": false
  }
}
```

Está en **JSON**, un formato de texto para guardar datos. Las llaves arman un **objeto**: pares de un nombre y un valor, como un diccionario de Python. Los corchetes arman una lista. Los nombres van siempre entre comillas dobles, y `true` y `false`, en minúscula y sin comillas.

Paso por paso:

- **El nombre** dice la acción y sobre qué se hace. `renovar_prestamo` no se confunde con renovar un carnet.
- **La descripción** dice para qué sirve y también para qué no. Está escrita como para alguien que hoy empieza a trabajar en la biblioteca.
- **`cambia`** nombra lo que queda distinto. Quien lea el contrato sabe que no salió ningún aviso.
- **`si_falla`** dice cuándo no cumple y cómo queda todo. Sin la última parte, nadie sabe si la fecha se movió a medias.
- **`argumentos`** es la parte que un programa puede comprobar.

## Las reglas que se comprueban

Lo que está adentro de `argumentos` usa **JSON Schema**, un vocabulario para escribir qué datos se aceptan. De ahí salen las palabras en inglés. Alcanza con cinco:

| Palabra | Qué dice |
| --- | --- |
| `type` | El tipo del valor. `string` es un texto e `integer`, un número entero |
| `properties` | Los campos que se conocen, cada uno con sus reglas |
| `required` | Los campos que no pueden faltar |
| `enum` | La lista de los únicos valores que valen |
| `additionalProperties` | Con `false`, no se aceptan campos que no estén en `properties` |

`description` también es de JSON Schema, pero no comprueba nada: es una explicación. Si la regla está solo ahí, ningún programa la hace cumplir.

Hay algo fácil de pasar por alto. En JSON Schema, si no decís otra cosa, **un campo que falta se acepta y uno de más también**. Nombrar un campo en `properties` no lo vuelve obligatorio: para eso está `required`. Y para que un campo desconocido se rechace, hay que escribir `"additionalProperties": false`.

## Los nombres cambian, las preguntas no

Hay un protocolo abierto para ofrecerle herramientas a un modelo, el **MCP** (*Model Context Protocol*). En su especificación, los campos se llaman `name`, `description` e `inputSchema`. No tiene uno para decir qué cambia ni otro para los errores que se esperan: eso se escribe en la descripción, y unas anotaciones optativas pueden dar una pista. En esta clase los separamos en `cambia` y `si_falla` para no olvidarlos.

> **Fuentes:** qué lleva la definición de una herramienta, de «Tool» en la [especificación de MCP, versión 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). Qué pasa con los campos que faltan y los de más, de «Properties», «Required Properties» y «Additional Properties» en [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object). La idea de describir la herramienta como a alguien que recién llega, de [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents), de Anthropic. Las tres solo se enlazan. El caso, el contrato y los nombres `cambia` y `si_falla` son propios.
