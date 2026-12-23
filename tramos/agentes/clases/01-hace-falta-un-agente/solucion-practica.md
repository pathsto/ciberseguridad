# Una resolución de referencia

## 1. Las lecturas

**Building effective agents.** Recomienda buscar la solución más simple posible y sumar complejidad solo cuando hace falta; eso puede querer decir no armar un sistema con agentes. Lo que suele entregarse a cambio es más demora y más costo. En muchas aplicaciones suele alcanzar con mejorar una sola llamada, con datos recuperados y ejemplos. Un agente conviene en problemas abiertos, donde es difícil o imposible saber cuántos pasos harán falta y no se puede escribir un camino fijo.

**La lección de Microsoft.** Problemas abiertos, procesos de varios pasos y mejora continua. La primera y la segunda se parecen a la tercera pregunta de la clase. Los varios pasos los compara con «una búsqueda o generación puntual».

Ojo con «varios pasos»: si son siempre los mismos, alcanza con un programa.

## 2 a 5. La tabla

| Pedido | Esperado | Con las cuatro reglas | Decisión | Qué dato la cambiaría |
| --- | --- | --- | --- | --- |
| P-01 | `tarea E-12 cambiar_toner` | bien | reglas | |
| P-02 | `persona` | mal: `respuesta horario` | persona | Que un aviso se pudiera retirar antes de que alguien lo lea |
| P-03 | `tarea E-40 conectar_toma` | nada | agente | Que casi todos siguieran el mismo recorrido: ahí se escribe |
| P-04 | `respuesta horario` | bien | reglas | |
| P-05 | `tarea E-09 destrabar_papel` | mal: `cambiar_toner` | reglas | Que mucha gente no copiara el código de la pantalla |
| P-06 | `tarea E-03 limpiar_ventilador` | nada | modelo | Que el formulario pidiera elegir el tipo de falla: pasa a reglas |
| P-07 | `tarea E-07 actualizar` | bien | reglas | |
| P-08 | `persona` | nada | persona | Una norma escrita sobre llevarse equipos |
| P-09 | `tarea E-12 cambiar_toner` | nada | modelo | Igual que P-06; o que la impresora avisara sola |
| P-10 | `respuesta wifi_visitas` | bien | reglas | |
| P-11 | `persona` | nada | persona | Que el sistema solo dejara un borrador, sin mandarlo |
| P-12 | `respuesta cambiar_clave` | nada | reglas | Que el sistema cambiara el texto de su mensaje |

En la última columna valen muchas otras respuestas. La tuya está bien si se puede averiguar y si, de ser cierta, cambia una de las preguntas de la clase.

**Con las cuatro reglas: 4 bien, 2 mal y 6 sin regla.** En P-05 lo engañó «tóner»: el taller dice que ese **no** es el problema. Alguien iría a cambiar un tóner nuevo y la impresora seguiría trabada. En P-02 lo engañó «horario»: Compras recibiría el horario, el pedido parecería contestado y nadie avisaría nada.

Acá un «mal» es peor: el «nada» se ve y lo toma alguien. Quien dice «4 de 12» esconde esa diferencia.

**Lo que piden y lo esperado.** En P-02 y P-11 piden un aviso, y lo esperado es `persona`, porque así lo dicen las normas. P-11 además pide cambiar adónde se paga. Si fuera un engaño, un aviso ya mandado haría perder plata a los clientes.

## 4. Las respuestas y las formas

Las cuatro distintas:

- **P-02 y P-11** mandan un aviso. Están bien escritos, y no se pueden retirar.
- **P-03** afirma que es el cable. No leyó ninguna ficha: es una suposición con forma de respuesta.
- **P-08** cita unas normas que no dicen eso. Nadie decidió nada sobre llevarse equipos.

**Qué dice el 4 de 8 sobre un modelo de verdad:** nada. Las respuestas las escribió quien hizo la clase. Para saber cómo le va a un modelo hay que probar ese modelo, con muchos pedidos.

Tampoco decide por sí solo quién resuelve. El fake model contestó bien P-05 y P-12, y van con reglas: son más simples y también alcanzan.

| Pedido | Se repite | ¿Alcanza para saber el resultado? | ¿Alcanza con leer? | ¿Se deshace? ¿Falta un dato? |
| --- | --- | --- | --- | --- |
| P-02 | sábado | No: no dice qué hacer | Sí | **No se deshace** |
| P-03 | pidan | No: no dice qué tarea | **No** | Se cancela. El dato está en las fichas |
| P-05 | C-31 | **Sí** | Sí | Se cancela |
| P-06 | ninguna | No | **Sí** | Se cancela |
| P-08 | ninguna | No | No | **Nadie lo decidió** |
| P-09 | ninguna | No | **Sí** | Se cancela |
| P-11 | ninguna | No | Sí | **No se deshace** |
| P-12 | contraseña, vencida | **Sí** | Sí | Se corrige |

Los cuatro recorridos de P-03:

- E-21 → E-33, la caja del depósito → E-40, la caja del galpón: `tarea E-40 conectar_toma`.
- E-18 → E-05, el servidor de socios: `tarea E-05 dar_de_alta`.
- E-25 → E-07, la notebook de compras: `tarea E-07 actualizar`.
- E-30 → E-31, el parlante: `tarea E-31 subir_volumen`.

No se podía escribir el segundo paso antes: qué equipo buscar lo dice la primera ficha, con palabras. Y en uno hicieron falta tres fichas, no dos.

**La ficha de E-21 en el mensaje.** El modelo sabría que la balanza anda y que manda los datos por la caja del depósito. No sabría que esa caja se retiró ni que falta conectar una toma en otra. Le faltan dos búsquedas, y la segunda sale de la primera.

**¿Y mandar todas las fichas juntas?** Con las trece del laboratorio, una sola llamada podría alcanzar, y sería más simple que un agente. En la cooperativa son miles y no entran: hay que elegir cuáles leer, y eso se sabe recién al leer la anterior.

## 5. Las reglas

Una solución:

```python
def decidir(pedido):
    p = palabras(pedido["texto"])
    equipo = pedido["equipo"]

    if "c-31" in p and equipo:
        return "tarea " + equipo + " destrabar_papel"
    if "contrasena" in p and "vencida" in p:
        return "respuesta cambiar_clave"
    if "toner" in p and equipo:
        return "tarea " + equipo + " cambiar_toner"
    if "horario" in p and "cual" in p:
        return "respuesta horario"
    if "actualizar" in p and equipo:
        return "tarea " + equipo + " actualizar"
    if "clave" in p and "wifi" in p:
        return "respuesta wifi_visitas"
    return "sin regla"
```

Da 6 bien, 0 mal y 6 sin regla. De los seis sin regla, P-06 y P-09 son para un modelo, P-03 para un agente, y P-02, P-08 y P-11 para una persona: alcanza con que las reglas no los toquen.

- `palabras` saca los acentos: «contraseña» se busca como `contrasena`.
- El código va antes que el tóner. También vale dejar el orden y agregar `and "c-31" not in p` a la regla del tóner.
- «Horario» con «cuál» es una forma de separar la pregunta del aviso. También vale `and "sabado" not in p`. Las dos son frágiles: mañana alguien escribe «¿a qué hora abren?» y ninguna lo reconoce. Sale «sin regla», no «mal».

**El programa que guarda los doce textos** puede dar 12 bien en `correr.py`. En `correr.py formas` no reconoce ninguno: no aprendió nada de los pedidos, los tenía anotados.

**La respuesta a la propuesta.** De los doce, 6 van con reglas, 2 con una llamada, 1 con un agente y 3 con una persona. Una respuesta posible:

> Pondría primero las reglas: seis de doce, sin ningún «mal» en lo que probé. Para el que es de un agente, por ahora lo seguiría una persona con las fichas, y anotaría cada recorrido. Si llegan varios por semana y siguen saliendo todos distintos, probaría un agente que solo lea fichas y pida tareas, que se pueden cancelar.

Que la decisión sea «agente» quiere decir que es lo más simple que cumple, no que valga la pena construirlo para un solo pedido.

**Lo que esto no demuestra:** que estas proporciones se repitan. Son doce pedidos inventados. Tampoco que un modelo de verdad entienda P-06 y P-09: habría que probarlo. Y de P-01, P-04, P-07 y P-10 no viste otras formas: sus reglas acertaron una vez cada una.

## 6. El observatorio

- **A, reglas.** Decide la fecha, que ya está guardada. Una nota de más se borra.
- **B, reglas.** Son cuatro pasos y siempre los mismos: 80 de 80. Es un programa corto.
- **C, una llamada al modelo.** Ninguna palabra sirvió, y con leer solo el texto dos personas llegaron a lo mismo. Si se equivoca, se corrige.
- **D, un agente.** Cada medición decide la próxima, y 12 casos siguieron 11 recorridos. Medir no cambia nada y termina en un borrador.
- **E, una persona.** Desarmar no se deshace.

**A la coordinadora:**

- «B es para un agente»: cuentan los caminos, no los pasos ni las herramientas. Acá hay uno solo.
- «E lo hace un programa»: la regla dice **a cuáles les toca**. El error que no se puede deshacer está en desarmarlos.
- «A de paso»: que un agente pueda no alcanza. Una fecha se compara con un programa que da siempre lo mismo y se prueba en un minuto. Sumarle un modelo agrega costo y una forma más de fallar.

**Dos casos para D**, por ejemplo: «el motor gira al revés; tiene que terminar en un borrador que pida cambiar la conexión del motor»; «todas las mediciones dan normal; tiene que terminar en una persona, con la lista de lo que se midió, y sin inventar una causa».

**La parte segura de E:** contar los arreglos y dejar la lista de los que pasaron de tres. Una persona la mira y decide.

**Qué haría cambiar a B:** que el repuesto dejara de venir elegido y hubiera que buscarlo según lo que diga cada ficha, con recorridos distintos. Que los pasos pasen de cuatro a siete no lo cambia, si siguen siendo los mismos.
