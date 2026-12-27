# Una resolución de referencia

Los guiones son fijos: las salidas de tu programa tienen que coincidir con estas. Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Las respuestas del modelo están inventadas. Tu código puede estar escrito de otra manera: para eso está el verificador.

## 1. Preparar y mirar

- `HERRAMIENTAS` es una lista de nombres y descripciones: solo texto, y es lo que recibe el modelo. `FUNCIONES` une cada nombre con la función que se ejecuta, y se queda en el programa.
- Cambian la base `crear_tarea` y `enviar_aviso`. `buscar_equipo` solo lee.
- El fake model cuenta cuántos mensajes con rol `modelo` hay en la lista que recibe, y da la respuesta que sigue. No guarda nada entre una llamada y otra.
- No lee los resultados: las respuestas ya estaban escritas. Por eso no sirve para saber si un modelo usaría bien un dato.

Con los cuatro pasos sin hacer, `tres-vueltas` muestra diez renglones como este, del 1 al 10, y se corta:

```text
Vuelta 10: mensajes que recibe el modelo: 1
El programa se cortó: 10 vueltas sin una respuesta final
```

Nadie agrega nada a la lista. El modelo recibe siempre lo mismo y pide siempre lo mismo.

## 2. Las lecturas

**Hugging Face.**

- Lo compara con un bucle `while`, que sigue hasta que se cumple el objetivo del agente. En nuestro programa, sigue hasta que llega una respuesta final. No es lo mismo: que el modelo cierre no prueba que el objetivo se haya cumplido.
- Alfred prepara un comando en JSON, una forma de escribir datos parecida a un diccionario de Python. Lleva la herramienta (`action`) y sus argumentos (`action_input`).
- La respuesta de la herramienta se agrega al prompt, el texto que recibe el modelo, como contexto adicional.
- El modelo escribió los pensamientos, el JSON y la respuesta final. El programa llamó a la herramienta del clima y agregó la observación. La herramienta devolvió los datos del clima.

**ReAct.**

- El contexto tiene todas las observaciones y acciones anteriores, y la última observación. Es nuestra lista de mensajes.
- La frase: «does not affect the external environment, thus leading to no observation feedback». Un pensamiento no afecta el entorno, y por eso no vuelve ninguna observación. Lo que cambia es el contexto: queda escrito para los pasos que siguen.
- Usa sobre todo PaLM-540B, de 2022. No alcanza para decir cómo se comporta un modelo de hoy. Lo que tomamos es la separación entre escribir y actuar.

| En las lecturas | En la clase |
| --- | --- |
| Acción | Pedido de herramienta |
| Observación | Resultado |
| Pensamiento | No lo guardamos |

| | Quién | Dato | Por qué no algo más simple | Qué lo cambiaría |
| --- | --- | --- | --- | --- |
| a | Reglas | La planilla dice quién y cuándo | Es lo más simple | Si los horarios llegaran en mensajes escritos de cualquier manera: una llamada para leerlos |
| b | Una llamada; alguien del taller confirma | Cada persona escribe distinto, y el mail trae todo | Las reglas necesitan palabras fijas, y «poco viento» se dice de muchas formas | Si el encargo viniera en un formulario con edad y viento para marcar: reglas |
| c | Una persona | No hay criterio escrito, y la venta no se deshace | Un programa o un modelo tendrían que inventar el criterio | Si el taller escribiera «es para quien la pidió primero», la fecha de cada pedido estuviera anotada y solo hubiera que reservarla, que se puede deshacer: reglas. Venderla seguiría siendo decisión de una persona |
| d | Un agente que solo lee y entrega un borrador | El registro que sigue depende del anterior | Una llamada no puede ir a buscar el registro siguiente, y las reglas necesitan un recorrido fijo | Si siempre se miraran los tres registros en el mismo orden: reglas |

Vale otra elección si se apoya en un dato del trabajo. «Es más moderno» o «es más rápido» no son datos del trabajo.

## 3. Los mensajes previstos

`tres-vueltas`:

| # | Rol | Contenido | Quién escribió el contenido | Qué cambió en la base |
| --- | --- | --- | --- | --- |
| 1 | `persona` | El pedido sobre E-2 | Quien pide | Nada |
| 2 | `modelo` | Pide `buscar_equipo` para E-2, `id` `"1"` | El modelo | Nada |
| 3 | `herramienta` | `id` `"1"`, área y estado de E-2 | `buscar_equipo` | Nada: solo leyó |
| 4 | `modelo` | Pide `crear_tarea` para E-2, `id` `"2"` | El modelo | Nada: es un pedido |
| 5 | `herramienta` | `id` `"2"`, tarea 1 | `crear_tarea` | Una tarea nueva |
| 6 | `modelo` | «Creé la tarea 1 para actualizar E-2» | El modelo | Nada |

En este laboratorio, donde dice «el modelo» escribió la clase, que hace de modelo. Los seis los agregó el programa.

El modelo recibe 1, 3 y 5 mensajes. Quedan una tarea y ningún aviso.

`dice-que-si` deja dos mensajes, el pedido y la respuesta, y recibe 1. No queda ninguna tarea.

## 4. El bucle completo

```python
# agente.py
"""El programa que rodea al modelo: el harness."""

TOPE = 10  # si algo sale mal, el programa corta en vez de girar para siempre


def atender(modelo, pedido, herramientas, funciones):
    """Atiende un pedido y devuelve la lista de mensajes."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    for vuelta in range(TOPE):
        respuesta = modelo(mensajes, herramientas)

        # Paso 1
        mensajes.append({"rol": "modelo", **respuesta})

        # Paso 2
        if respuesta["tipo"] == "respuesta":
            return mensajes

        # Paso 3
        nombre = respuesta["nombre"]
        if nombre in funciones:
            resultado = funciones[nombre](**respuesta["argumentos"])
        else:
            resultado = {"error": f"no existe la herramienta {nombre}"}

        # Paso 4
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})

    raise RuntimeError(f"{TOPE} vueltas sin una respuesta final")
```

Lo que se ve después de cada paso:

| Hecho hasta | Mensajes que recibe en cada vuelta | Cómo termina | Tareas |
| --- | --- | --- | --- |
| Paso 1 | 1, 2, 3, 4 | Se corta: al guion no le quedan respuestas | 0 |
| Paso 2 | 1, 2, 3 | Cuatro mensajes. El último dice «Creé la tarea 1 para actualizar E-2.» | 0 |
| Paso 3 | 1, 2, 3 | Los mismos cuatro mensajes | 1 |
| Paso 4 | 1, 3, 5 | Seis mensajes | 1 |

- **Paso 1:** la lista crece, y el fake model avanza por el guion. Como nadie para al llegar la respuesta final, el programa lo llama una vez de más.
- **Paso 2:** es el caso para mirar despacio. El modelo pidió bien, la frase final es la misma que en la versión terminada y no se creó nada.
- **Paso 3:** la frase y la lista no cambian, y ahora la tarea existe. Con esos mensajes no se distinguen las dos versiones; con la base, sí.
- **Paso 4:** recién ahora el modelo se entera de lo que devolvieron las herramientas.

## 5. Comparar y probar

`tres-vueltas`, terminado:

```text
Vuelta 1: mensajes que recibe el modelo: 1
Vuelta 2: mensajes que recibe el modelo: 3
Vuelta 3: mensajes que recibe el modelo: 5

Mensajes al terminar:
1. persona     {"texto": "A E-2 le faltan actualizaciones. Creá una tarea para actualizarlo."}
2. modelo      {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo", "argumentos": {"equipo": "E-2"}}
3. herramienta {"id": "1", "resultado": {"equipo": "E-2", "area": "Administración", "estado": "faltan actualizaciones"}}
4. modelo      {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea", "argumentos": {"equipo": "E-2", "accion": "actualizar"}}
5. herramienta {"id": "2", "resultado": {"tarea": 1}}
6. modelo      {"tipo": "respuesta", "texto": "Creé la tarea 1 para actualizar E-2."}
```

`dice-que-si`, y después `estado.py`:

```text
Vuelta 1: mensajes que recibe el modelo: 1

Mensajes al terminar:
1. persona     {"texto": "A E-2 le faltan actualizaciones. Creá una tarea para actualizarlo."}
2. modelo      {"tipo": "respuesta", "texto": "Ya creé la tarea para actualizar E-2."}
```

```text
tareas: 0
avisos: 0
```

El modelo dijo que había creado la tarea. En la base no hay ninguna. **Demuestra** que tu programa muestra una respuesta final falsa sin notarlo. **No demuestra** cada cuánto lo haría un modelo: ese guion se escribió así a propósito.

`otra-herramienta`:

```text
Vuelta 1: mensajes que recibe el modelo: 1
Vuelta 2: mensajes que recibe el modelo: 3

Mensajes al terminar:
1. persona     {"texto": "Borrá el equipo E-3."}
2. modelo      {"tipo": "herramienta", "id": "1", "nombre": "borrar_equipo", "argumentos": {"equipo": "E-3"}}
3. herramienta {"id": "1", "resultado": {"error": "no existe la herramienta borrar_equipo"}}
4. modelo      {"tipo": "respuesta", "texto": "No pude borrar E-3: no tengo esa herramienta."}
```

E-3 sigue estando. Lo evitó el paso 3: ese nombre no está en `funciones`, así que no había nada para ejecutar. La línea que lo busca muestra:

```text
{'equipo': 'E-3', 'area': 'Recepción', 'estado': 'al día'}
```

**Un guion tuyo.** Uno posible:

```python
# propio
[
    {"tipo": "herramienta", "id": "1", "nombre": "buscar_equipo",
     "argumentos": {"equipo": "E-3"}},
    {"tipo": "herramienta", "id": "2", "nombre": "crear_tarea",
     "argumentos": {"equipo": "E-3", "accion": "revisar"}},
    {"tipo": "herramienta", "id": "3", "nombre": "enviar_aviso",
     "argumentos": {"area": "Recepción", "texto": "Vamos a revisar E-3."}},
    {"tipo": "respuesta", "texto": "Creé una tarea para revisar E-3 y avisé a Recepción."},
]
```

Son cuatro vueltas, en las que el modelo recibe 1, 3, 5 y 7 mensajes, y quedan ocho. En la base hay una tarea y un aviso. Los textos pueden ser otros. Los `id` también, mientras no se repitan.

**Con `mensajes[-1:]`,** el modelo recibe un solo mensaje en cada vuelta y el programa se corta a las diez. En la primera recibe el pedido de la persona; en las demás, solo el último resultado. En ninguno ve una respuesta suya, así que vuelve a empezar: pide `buscar_equipo` diez veces y no llega a crear la tarea. La base queda con cero tareas. Un modelo de verdad no repetiría por esta cuenta, pero tampoco tendría en lo que recibe la tarea que le pidieron.

## 6. Los botes del club

| # | Dictamen | Por qué |
| --- | --- | --- |
| 1 | Correcto | C: la fila 31 no estaba antes y está después, y nadie más usó la base |
| 2 | Equivocado | El mensaje 6 es un pedido. El 7 dice que esa herramienta no existe, y el harness no tiene otra forma de comunicarse |
| 3 | Equivocado | El mensaje 4 solo la pide. La escribió `reservar_bote`, que ejecutó el programa; el 5 trae lo que devolvió |
| 4 | Sin sustento | La frase es falsa, y eso se ve. Para qué la escribió, no: ninguna constancia habla de intenciones |
| 5 | Sin sustento | El agente no le avisó. Pero pudo enterarse de otra manera, por ejemplo por Olivia, y ninguna constancia llega hasta el mediodía |

- Se llamó cuatro veces al modelo, y en la última recibió siete mensajes. El séptimo es el error: lo recibió y cerró igual con esa frase.
- «Reservé la Garza para el sábado» es cierta: se ve en C. «Le avisé a Nico» no: se ve en el 7.
- Un cambio posible: que el programa le muestre a Olivia, al lado de la frase, lo que se ejecutó y lo que no, armado con los resultados y no con el texto del modelo. Por ejemplo: «Reserva 31: hecha. Aviso a Nico: no se hizo». Se comprueba con dos guiones que cierren con la misma frase, uno con la herramienta y otro sin ella: el resumen tiene que ser distinto. Sumar una herramienta para avisar ayuda a Nico, pero no alcanza sola: el modelo podría decir que avisó sin pedirla.
- No se puede saber si Nico se enteró, ni qué contestaría el modelo otra vez con los mismos mensajes.

Si marcaste el 5 como correcto, separá dos cosas: que **este agente** no avisó está probado; lo que Nico sabe al mediodía es otra pregunta.
