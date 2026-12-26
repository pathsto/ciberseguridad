# Seguí el texto hasta el modelo

## La lista que falta

Caso ficticio. Un taller que afina pianos usa un agente. Lee los correos de los clientes, mira los turnos, anota turnos nuevos y manda correos. Alguien del taller dice: «Lo único de afuera que lee son los correos».

Puede ser. Para saberlo, no alcanza con pensar en qué hace el agente. Hay que mirar en el código **qué texto le llega al modelo**.

Importa por esto. Un texto escrito por otra persona puede traer una orden, y el modelo puede hacerle caso. Se llama **prompt injection**. Es **indirect** cuando la orden viene adentro de algo que el agente lee para trabajar, como un correo. El modelo recibe las instrucciones y los datos por el mismo camino, así que no tiene una forma segura de separarlos.

El **modelo de amenazas** de un agente empieza con dos listas: todo el texto que le llega al modelo y todo lo que el agente puede cambiar o mostrar. Este bloque arma la primera.

## Un caso resuelto

Este es el programa del taller, sin los detalles:

```python
def atender(modelo, pedido):
    mensajes = [{"rol": "instrucciones", "texto": INSTRUCCIONES},
                {"rol": "persona", "texto": pedido}]
    while True:
        respuesta = modelo(mensajes, HERRAMIENTAS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return respuesta["texto"]
        resultado = FUNCIONES[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

1. **Busco dónde se llama al modelo.** Hay un solo lugar: `modelo(mensajes, HERRAMIENTAS)`. Lo que no esté en uno de esos dos argumentos, no le llega.
2. **Miro cada argumento.** `HERRAMIENTAS` es una lista con el nombre y la descripción de cada herramienta: también es texto. `mensajes` empieza con dos.
3. **Busco cada línea que agrega algo.** Hay dos `append`: lo que contestó el modelo y el resultado de una herramienta.
4. **Abro cada función que da un resultado.** `resultado` es una sola línea, pero adentro viene lo que devuelva cada herramienta. `leer_correo` devuelve el remitente, el asunto y el texto. `ver_turnos` devuelve la fecha, el cliente y un comentario.

| Entra por | Texto |
| --- | --- |
| `HERRAMIENTAS` | Nombres y descripciones |
| `mensajes`, al empezar | Las instrucciones y el pedido |
| `mensajes`, en cada vuelta | Lo que escribió el modelo |
| `mensajes`, con `leer_correo` | Remitente, asunto y texto de un correo |
| `mensajes`, con `ver_turnos` | Fecha, cliente y comentario de cada turno |

La frase del taller nombraba una fila, y ni siquiera entera: faltaban el remitente y el asunto.

## Dos cuidados

- **Una herramienta puede devolver más de una cosa.** Anotá cada campo por separado: más adelante vas a preguntar quién escribió cada uno.
- **Una función también puede fallar.** Mirá qué hace el programa en ese caso y si algo de eso termina en `mensajes`.

Antes del chequeo, tapá la tabla y decí de memoria los cuatro pasos.

> **Fuentes:** que un agente es un programa que llama al modelo una y otra vez, procesa lo que contesta y le devuelve los resultados en el prompt siguiente sale del §3.5 de [Adversarial Machine Learning (NIST AI 100-2e2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), del NIST, en inglés; que las instrucciones y los datos van por el mismo camino, del §3.4. Contado con palabras propias. El caso, el código, los cuatro pasos y la tabla son propios.
