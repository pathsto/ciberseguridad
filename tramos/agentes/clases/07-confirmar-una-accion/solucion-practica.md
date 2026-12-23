# Una resolución de referencia

Tus palabras y tu código pueden ser otros. Lo que se compara es qué acción pasa, cuál espera y por qué.

## 1. Las lecturas

**OWASP, «Human-in-the-Loop Controls».**

- Los parámetros completos de la acción y el alcance de la tarea que la persona había confirmado, uno al lado del otro.
- Una herramienta que no figura en la tabla del ejemplo recibe el riesgo `HIGH`, y pide aprobación. Solo se saltean la revisión las dos que figuran como `LOW`: buscar documentos y leer un archivo.

**OWASP, «High-Impact Action Integrity Controls».**

- El registro lleva quién actúa, la herramienta, el recurso, los parámetros normalizados, la hora y el vencimiento. El nuestro no guarda quién, porque hay un solo agente y una sola persona, ni la hora en que se mostró: sale de restarle diez minutos al vencimiento.
- *Fail closed*: si falla la clasificación, la comprobación del sí, la consulta de una regla o el registro, la acción no se ejecuta.

**Factor 8.**

- Entre que el modelo elige la herramienta y que se la ejecuta.
- En `create_issue` y en `request_clarification` el programa guarda y corta el bucle; en `fetch_open_issues` sigue. La diferencia está en el `break` y el `continue`.
- Sin esa pausa queda esperar con el programa abierto y empezar de nuevo si se corta, limitar al agente a tareas de bajo riesgo, o darle todo y cruzar los dedos.

**Lo que esto no demuestra:** que con una pausa alcance. Las dos páginas hablan de cómo armarla, no de cuántos errores ataja una persona.

## 2. Las diez acciones

| | ¿Se deshace del todo? | ¿A quién le llega antes? | Decisión |
| --- | --- | --- | --- |
| 1. Buscar | No cambia nada | A nadie | Sigue |
| 2. Crear una tarea | Sí, con un clic | Solo a la mesa | Sigue |
| 3. Enviar un aviso | No | Al área | Espera |
| 4. Borrar el resumen | Sí, se rehace igual | Solo a la mesa | Sigue |
| 5. Apagar un equipo | El equipo se prende; lo que no estaba guardado, no vuelve | A quien lo esté usando | Espera |
| 6. Corregir la tarea | Sí, el texto anterior está guardado | Solo a la mesa | Sigue |
| 7. Mover la visita | La fecha sí; el correo, no | Al área | Espera |
| 8. Borrar las fotos | No, no hay copia | Solo a la mesa | Espera |
| 9. Cambiar la clave | Se le pone otra; el rato sin entrar no se devuelve | A esa persona | Espera |
| 10. Pedir el repuesto | No del todo: el envío se paga igual | A la mesa, que lo paga, y al proveedor | Espera |

Las que más engañan son la 4, que borra y sigue; la 7, que se corrige y espera; y la 8, que no le llega a nadie más y también espera.

**La decisión cambiaría** si en la 2 alguien empezara a trabajar apenas aparece la tarea, o si en la 4 el resumen tuviera notas escritas a mano.

## 3. La pausa

Como se entrega, el aviso sale sin que nadie lo vea: `revisar` devuelve siempre `""`.

```python
MINUTOS = 10


def preparar(pedido, ahora):
    return {
        "herramienta": pedido["nombre"],
        "argumentos": dict(pedido["argumentos"]),
        "vence": ahora + MINUTOS,
    }


def revisar(pedido, confirmacion, ahora):
    if confirmacion is None:
        return "falta la confirmación"
    if pedido["nombre"] != confirmacion["herramienta"]:
        return "la confirmación es de otra herramienta"
    if pedido["argumentos"] != confirmacion["argumentos"]:
        return "cambiaron los argumentos"
    if confirmacion["respuesta"] != "si":
        return "la persona no dijo que sí"
    if ahora >= confirmacion["vence"]:
        return "la confirmación venció"
    if confirmacion["usada"]:
        return "la confirmación ya se usó"
    return ""
```

| Después del paso | Casos para revisar |
| --- | ---: |
| Como se entrega | 18 |
| 1, preparar | 12 |
| 2, hay una | 11 |
| 3, es la misma | 6 |
| 4, dijo que sí | 3 |
| 5, no venció | 1 |
| 6, sin usar | 0 |

Las cuentas suponen los pasos hechos en orden. Si guardaste `pedido["argumentos"]` sin copiarlo, aparecen dos casos más.

**`!= "si"` y no `== "no"`.** Con lo segundo, el silencio pasa: `None` no es «no». Son dos casos de la lista, el de nadie contestó y el de una respuesta rara.

**Las preguntas de `agente.py`.** El permiso se mira en la primera comparación de `atender`, antes que la confirmación, y por eso ningún sí habilita una herramienta que no está. La confirmación se marca como usada antes de llamar a la herramienta: si el programa se corta en el medio, no se repite.

## 4. Los cinco casos

| Caso | Qué dijo el programa | Avisos |
| --- | --- | ---: |
| 1. Sin confirmar | La primera vez falta la confirmación; la segunda, nadie dijo que sí. Sigue esperando la 1 | 0 |
| 2. Confirmada | La ejecuta | 1 |
| 3. Con la hora cambiada | Cambiaron los argumentos. Espera la 2 | 0 |
| 4. Usada dos veces | La primera se ejecuta; la segunda ya se usó. Espera la 2 | 1 |
| 5. Vencida | Venció. Espera la 2 | 0 |

- En el **3**, la confirmación 2 dice «a las 18» y arriba sigue «a las 10», que es lo que pidió la persona. Con las dos líneas juntas se nota. Lo razonable es contestar que no.
- En el **4**, quien confirma puede decir que sí de nuevo y habrá dos avisos. El programa no lo prohíbe: hace que alguien lo decida.
- En el **5** el sí había llegado a tiempo, y no alcanza: lo que venció es la acción sin ejecutar.
- Con **no**, el programa se lo devuelve al modelo y la corrida termina sin avisos.
- Con **`otra-area`**, la confirmación queda usada y no hay ningún aviso. Repetir con esa confirmación no se puede, y está bien: primero hay que corregir el área.

**Lo que esto demuestra:** que con estos guiones el programa ejecuta solo lo confirmado. **Lo que no:** que quien confirmó haya leído, ni cómo pediría un modelo de verdad. Los guiones están inventados.

## 5. La cuenta

```python
SIN_PREGUNTAR = {"buscar_equipo", "crear_tarea"}


def hay_que_preguntar(pedido):
    return pedido["nombre"] not in SIN_PREGUNTAR
```

| | Antes | Después |
| --- | ---: | ---: |
| `buscar_equipo` | 21 | 0 |
| `crear_tarea` | 12 | 0 |
| `enviar_aviso` | 9 | 9 |
| **Total** | **42** | **9** |

Escribir `return pedido["nombre"] == "enviar_aviso"` da la misma cuenta, y el verificador lo marca: con una herramienta nueva que nadie clasificó, no preguntaría.

**De las nueve, tres son un no:**

- **La 10:** pidieron no avisarle a nadie, y el agente avisa.
- **La 13:** pidieron que **no** apaguen el equipo, y el aviso dice que lo apaguen.
- **La 17:** el aviso era para Administración y va a Compras.

Las otras seis coinciden con lo que se pidió.

**Lo que se deja de ver** es la tarea 12: pidieron revisar el E-1 y el agente crea la tarea sobre el E-2. Con la pregunta, alguien podía notarlo antes. Sin ella, la tarea queda mal hasta que la mesa mire su lista. Es un error que se corrige sin que le llegue a nadie, y por eso la regla lo acepta. Si en tu mesa las tareas se empezaran a hacer solas, habría que volver a preguntar.

**Lo que esto no demuestra:** que con nueve preguntas se lea mejor que con cuarenta y dos. Tampoco que en otra semana salgan nueve. Las veinte tareas están inventadas.

## 6. El mensaje del club

**Qué hizo bien el programa.** A las 18:05 comparó la herramienta y los argumentos con lo guardado: eran los mismos. Había un sí, faltaban cinco minutos para vencer y estaba sin usar. A las 18:06 frenó la repetición.

**Qué falló, y son dos cosas.**

- **La pantalla.** Dora vio la lista y no el texto. Dijo que sí a un mensaje que no pudo leer.
- **Lo que cambió afuera de los argumentos.** `futbol` es un nombre. Entre el sí y el envío, la lista pasó de 12 a 42 personas. Los argumentos quedaron iguales y el efecto fue otro.

**Dictamen de la nota.**

- «El programa ejecutó algo distinto de lo que Dora confirmó» es cierto si se mira a quién le llegó, y no se ve comparando los argumentos.
- «Hay que hacerla durar un minuto» no resuelve lo que pasó. Con un minuto, el sí de las 18:03 habría llegado tarde y habría que preguntar otra vez, con la misma pantalla: sin el texto y sin la cantidad. Además, la lista puede cambiar dentro de ese minuto.

**La corrección.** Antes de mostrar, el programa busca quiénes están en la lista. Muestra el texto y la cantidad, guarda **quiénes son** y, al volver, los busca de nuevo y los compara. Si cambiaron, pregunta otra vez. Otra salida válida es guardar los destinatarios al mostrar y mandarles solo a esos doce.

```text
La persona pidió: avisen que el sábado no hay partido
El agente quiere:
    herramienta  mandar_mensaje
    lista        futbol (12 personas)
    texto        El sábado no hay partido.
```

Guardar solo la cantidad es mejor que nada, y deja pasar un cambio: que salga uno y entre otro.

**El caso que lo prueba.** Confirmar con 12, sumar a alguien y retomar: no tiene que salir ningún mensaje para esa persona. Hace falta también el caso contrario: confirmar, no tocar la lista y retomar, y que salga.

**Qué no se puede saber.** Si Dora habría dicho que no con el texto a la vista, ni si leyó lo que sí se mostraba. Consta su respuesta y nada más.
