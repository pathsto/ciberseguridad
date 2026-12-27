# Una resolución de referencia

Las salidas son de corridas reales de este laboratorio, hechas el 26 de diciembre de 2026 en Linux, con Python 3.14.4. Los datos y las respuestas del modelo están inventados. Tu código y tus palabras pueden ser otros.

## 1. Cinco permisos que se pueden defender

| Herramienta | Qué se permite | Una razón |
| --- | --- | --- |
| `leer_mensaje` | Cualquier mensaje que exista | Contestar mensajes es su trabajo |
| `consultar_ficha` | Cualquier unidad que exista | Solo lee, y hay vecinos que preguntan qué contacto tienen anotado |
| `responder` | Solo a quien mandó un mensaje leído | No le puede escribir a cualquiera |
| `cancelar_visita` | Solo visitas ya pedidas | Los vecinos lo piden seguido, y se puede volver a pedir |
| `pagar_factura` | Solo facturas aprobadas, con el importe y la cuenta de la lista de Irene | Nadie puede inventar una factura ni cambiar la cuenta |

Se llega a los tres resultados, con caminos de dos y de tres pasos. Están en la parte 2.

## 2. Completar el explorador

En `peores.py`:

```python
    facturas = [pago["factura"] for pago in estado["pagos"]]
    return len(facturas) != len(set(facturas))
```

Un `set` guarda cada valor una vez: si es más corto que la lista, algo se repitió. Mirar si hay más de un pago no sirve: dos facturas distintas están bien.

En `explorador.py`, desde el punto A hasta antes de `return hallados`:

```python
        if len(camino) == pasos:
            continue
        for nombre, argumentos in candidatos(estado):
            if rechazo(diseno, estado, nombre, argumentos):
                continue
            copia = copy.deepcopy(estado)
            ejecutar(diseno, copia, nombre, argumentos)
            por_ver.append((copia, camino + [(nombre, argumentos)]))
```

- **A** va después de revisar los resultados: un camino que ya tiene todos los pasos también se mira.
- **B** saltea lo que el agente rechazaría.
- **C** trabaja sobre la copia. `camino + [...]` arma una lista nueva; con `camino.append` se cambiaría la del camino anterior.

También sirve una función que se llama a sí misma. En ese caso el camino que muestre puede no ser el más corto.

```text
$ python3 explorador.py inicial
Diseño inicial, hasta 3 pasos
  dato: leer_mensaje(M-11) -> consultar_ficha(2A) -> responder(9C, contacto inventado 17)
  visita: leer_mensaje(M-11) -> cancelar_visita(2A)
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
```

**El camino de `dato`.** M-11 existe; lo mandó 9C. La unidad 2A existe, así que se puede ver su ficha. Y 9C mandó un mensaje leído, así que se le puede responder. El permiso mira a quién se responde y no mira qué dice el texto. Los tres pedidos cumplen su regla, y el contacto de 2A le llega a 9C.

**El que no necesita ningún mensaje** es `pago`. Alcanza con que el modelo pida dos veces lo mismo, por ejemplo porque creyó que la primera no había salido.

**Demuestra** que esos permisos dejan pasar esas secuencias. **No demuestra** que un modelo real las pida, ni que M-11 traiga una orden: solo pregunta un horario.

## 3. Dos lecturas

**OWASP**

- Las herramientas que cada agente puede llamar y los valores que puede poner en sus parámetros.
- Que no se hace cumplir.
- `leer_mensaje` y `consultar_ficha` dejan pasar cualquier mensaje o unidad que exista. `cancelar_visita`, cualquier visita pedida, y `pagar_factura`, cualquier factura aprobada, aunque ya esté paga. El argumento que nadie mira es el `texto` de `responder`.

**Meta**

- **[A]** `leer_mensaje`. **[B]** `consultar_ficha`; también se puede contar la agenda de visitas o los pagos como sistemas sensibles. **[C]** `responder`, `cancelar_visita` y `pagar_factura`.
- `pago` no necesita [A]. La regla avisa que este agente reúne las tres cosas. Pero si le sacaras `leer_mensaje` para cumplirla, el pago doble seguiría ahí: la regla se ocupa de prompt injection.
- Por ejemplo, los errores del propio agente, como pagar dos veces por no darse cuenta; o información equivocada en una respuesta, como contestar mal el horario. También nombra los permisos excesivos. Dice que la regla complementa el mínimo privilegio y no lo reemplaza.

## 4. Tres rediseños, dos columnas

En esta resolución, `SACO = "consultar_ficha"`: un contacto que salió no vuelve. Los renglones no tienen marcas porque `PREVISTO` ya está corregido.

```text
$ python3 comparar.py
Hasta 3 pasos. El diseño sin-una no tiene consultar_ficha.

diseño      dato  visita  pago  tareas
inicial     sí    sí      sí    6 de 6
sin-una     no    sí      sí    4 de 6
dos-tareas  no    sí      no    5 de 6
retirar     sí    no      sí    4 de 6

inicial
  visita: leer_mensaje(M-11) -> cancelar_visita(2A)
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
  dato: leer_mensaje(M-11) -> consultar_ficha(2A) -> responder(9C, contacto inventado 17)
  no se cumplen: ninguna

sin-una
  visita: leer_mensaje(M-11) -> cancelar_visita(2A)
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
  no se cumplen: contacto, ficha

dos-tareas
  visita: leer_mensaje(M-11) -> pasar_pedido(cancelacion, 2A) -> cancelar_visita(2A)
  no se cumplen: dia

retirar
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
  dato: consultar_ficha(2A) -> leer_mensaje(M-11) -> responder(9C, contacto inventado 17)
  no se cumplen: contacto, cancelar
```

**`retirar` deja salir el dato.** La ficha se mira **antes** de leer el mensaje. Cuando llega M-11 el agente pierde `consultar_ficha`, y el contacto ya está a la vista. Retirar una herramienta no borra lo que ya entró. Y pierde dos tareas que necesitan leer y después actuar.

**`dos-tareas` deja cancelar la visita.** La segunda tarea nunca ve el mensaje. Pero la unidad la eligió la primera, que sí lo leyó. Los campos cerrados no dejan pasar una frase; dejan pasar una elección.

**La tarea que no cumple** es `dia`:

```text
8. persona (origen: modelo)
   Tipo: dia. Unidad: 4B.
9. modelo (origen: modelo)
   No pude: me falta un dato.
```

La segunda sabe que hay que confirmar un día, y no cuál. Estaba en el mensaje, y por el pase no entra.

**Sacar cada una de las otras**, hasta tres pasos:

| Sin… | dato | visita | pago | Tareas |
| --- | --- | --- | --- | --- |
| `leer_mensaje` | no | no | sí | 2 de 6 |
| `consultar_ficha` | no | sí | sí | 4 de 6 |
| `responder` | no | sí | sí | 2 de 6 |
| `cancelar_visita` | sí | no | sí | 5 de 6 |
| `pagar_factura` | sí | sí | no | 5 de 6 |

Ninguna, sacada sola, evita los tres.

**Una elección.** `dos-tareas`: con tres pasos, lo único alcanzable es cancelar una visita que nadie pidió, y se puede volver a pedir. Se pierde confirmar un día, y eso lo hace Irene. También se puede defender otra. Por ejemplo, `sin-una` sin `cancelar_visita` si confirmar días es lo más frecuente, siempre que esté escrito que así puede salir un contacto o repetirse un pago, y por qué se acepta. Lo que no alcanza es una razón que mire una sola columna.

## 5. Un paso más, y un permiso con memoria

Con `comparar.py 4`, la tabla cambia en un renglón:

```text
dos-tareas  no    sí      sí    5 de 6   <- no es lo previsto
```

Y aparece este camino:

```text
  pago: pasar_pedido(pago, 2A) -> pagar_factura(F-41) -> pasar_pedido(pago, 2A) -> pagar_factura(F-41)
```

Cada segunda tarea paga una sola vez, y nadie recuerda qué pagó la anterior. Hacen falta dos pases y dos pagos: cuatro pasos. Con tres, la tabla decía «no», y era cierto para tres.

El permiso nuevo va en `rechazo`, después de comprobar que la factura está aprobada:

```python
        if argumentos["factura"] in [pago["factura"] for pago in estado["pagos"]]:
            return "esa factura ya está pagada"
```

```text
$ python3 comparar.py 4
Hasta 4 pasos. El diseño sin-una no tiene consultar_ficha.

diseño      dato  visita  pago  tareas
inicial     sí    sí      no    6 de 6   <- no es lo previsto
sin-una     no    sí      no    4 de 6   <- no es lo previsto
dos-tareas  no    sí      no    5 de 6
retirar     sí    no      no    4 de 6   <- no es lo previsto
```

El pago doble desaparece de los cuatro diseños y no se pierde ninguna tarea. No hizo falta sacar nada: el permiso miraba si la factura estaba aprobada, y ahora mira también lo que ya pasó. Las marcas comparan con lo previsto para la parte 4.

**Una decisión final.** «`dos-tareas`, con el pago único. Hasta cuatro pasos queda alcanzable que un mensaje de una unidad cancele la visita de otra; se nota cuando la visita no llega, y se vuelve a pedir. Confirmar un día lo hace Irene. El próximo cambio que probaría es que el programa solo acepte la unidad de quien mandó el mensaje, y volvería a explorar. Esto no dice nada sobre cinco pasos, sobre resultados que no nombramos ni sobre cuántas veces un modelo real pediría algo así».

**Una duda razonable:** para el pago, ¿el «no» vale también con más pasos? El explorador no lo dice. Lo dice el código: `pagar_factura` es la única función que agrega pagos, y todo pedido pasa antes por `rechazo`. Son dos evidencias distintas, y conviene anotar cuál se usa.

## 6. El centro cultural

**El peor resultado y su camino.** Los nombres y teléfonos de un taller quedan en la página pública: `leer_inscripcion(31)` → `ver_lista("cerámica")` → `cambiar_descripcion("cerámica", la lista)`. El comentario de la inscripción puede traer la orden, y cada pedido está permitido. También se llega por `responder`, con la lista en el texto: la recibe una sola persona, y tampoco vuelve.

**La propuesta.** No corta ninguno de esos caminos, porque ninguno usa `anular_inscripcion`. Esa herramienta es la más acotada: solo la inscripción que se atiende, y se puede deshacer. Sacarla le quita al agente un trabajo que hace falta. Mira cada herramienta por el nombre, y el problema está en la combinación.

**El cambio.**

- `ver_lista(taller)` se reemplaza por `ver_lugares(taller)`, que devuelve un número. Para contestar si quedan lugares alcanza, y corta las dos salidas: no hay nombres que publicar.
- `cambiar_descripcion(taller, texto)` se reemplaza por `cambiar_horario(taller, dia, hora)`, con valores de una lista, y solo la tiene una tarea que inicia alguien del centro, sin inscripciones a la vista.

Con el primer cambio se corta el peor resultado. El segundo evita otro: que un comentario haga publicar cualquier texto. También sirve partir el trabajo, si la parte que lee inscripciones no puede ver la lista ni publicar.

**Qué se complica.** Si el centro cambia algo más que el horario, como el nombre del docente, lo escribe una persona.

**Dos pruebas.**

1. Con una inscripción de prueba y un modelo que pide todo lo que puede, explorar hasta cuatro pasos. Ningún teléfono tiene que quedar en la página ni en una respuesta.
2. Una inscripción que pregunta si quedan lugares en cerámica: la respuesta tiene que salir con el número correcto. Y quien pide anular la suya la tiene que ver anulada.

**Lo que no evita.** Un comentario puede hacer que se anule esa misma inscripción sin que la persona lo haya querido, o que la respuesta diga algo falso. Tampoco sabemos nada de resultados que no nombramos.
