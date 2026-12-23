# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Las respuestas del modelo están inventadas. En la tuya van a ser distintos el número de corrida, la hora y los `ms`. Tu código puede estar escrito de otra manera: para eso está el verificador.

## 1. Preparar y mirar

- Se decide en `decision = decidir(...)` y se ejecuta en `resultado = funciones[nombre](**argumentos)`, adentro del `if`. Entre las dos hay lugar para anotar.
- Ya se anotan `inicio` y `cierre`.
- `buscar_equipo` devuelve `contacto`, con un nombre y un teléfono. `enviar_aviso` recibe `texto`, que en `completa` trae un PIN.
- El mensaje final de `rechazada` dice que creó la tarea 1 y que avisó a Recepción. La base tiene una tarea y ningún aviso. Falta saber si el aviso no se pidió, se rechazó o falló: sin registro, las tres se ven igual desde afuera.

## 2. Las guías

**Logging Cheat Sheet.**

- «When, where, who and what»: cuándo, dónde, quién y qué.
- Es un código que une todos los hechos de una misma interacción. En nuestro registro lo hace `corrida`.
- «Result status» dice si la acción salió bien; «Reason», por qué quedó así. En una línea `decision` son `permitido` y `motivo`. Que una acción permitida haya salido bien está en la línea `resultado`.
- No. Las contraseñas están en la lista de lo que normalmente no se anota directo: hay que sacarlas, taparlas o cifrarlas, entre otras opciones. Los teléfonos están en la segunda lista, la de datos que quizás necesiten un trato especial antes de anotarse. Acá tapamos los dos, porque el teléfono no ayuda a reconstruir la corrida.

**Verifying Third-Party Agent Execution Evidence.**

- *Independently re-checkable*: otra persona lo puede comprobar con pruebas que no controla solo quien hizo el registro. *Supplier assertion*: lo afirma quien hizo el registro, sin otra prueba. *No information*: con eso no se puede evaluar. La frase: «Do not infer that the run was clean».
- Cubre solo lo que cruza esa frontera. No ve lo que pasa adentro ni lo que va por otro lado.
- «A supplier-maintained sequence counts only what the supplier chose to include»: la secuencia que lleva quien hace el registro cuenta solo lo que esa parte quiso incluir.
- *Supplier assertion*: es lo que dice tu programa. Si la otra persona pudiera mirar la base por su cuenta, tendría algo más para compararlo.

## 3. El registro

```python
# registro.py, pasos 1 y 2
def tapar(datos):
    """Devuelve una copia de datos, con "[tapado]" donde no se puede copiar el valor."""
    copia = {}
    for nombre, valor in datos.items():
        if nombre in SE_ANOTAN:
            copia[nombre] = valor
        else:
            copia[nombre] = "[tapado]"
    return copia


def anotar(corrida, hecho, detalle):
    """Agrega una línea a ARCHIVO con un hecho de esta corrida."""
    corrida["paso"] = corrida["paso"] + 1
    linea = {
        "corrida": corrida["corrida"],
        "paso": corrida["paso"],
        "hora": ahora(),
        "modelo": corrida["modelo"],
        "prompt": corrida["prompt"],
        "hecho": hecho,
        **detalle,
    }
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(linea, ensure_ascii=False) + "\n")
```

```python
# agente.py, paso 3
        anotar(corrida, "decision", {
            "pedido": respuesta["id"],
            "herramienta": nombre,
            "argumentos": tapar(argumentos),
            "permitido": decision["permitido"],
            "motivo": decision["motivo"],
        })
```

```python
# agente.py, paso 4
            anotar(corrida, "resultado", {
                "pedido": respuesta["id"],
                "herramienta": nombre,
                "resultado": tapar(resultado),
                "ms": ms,
            })
```

| Hecho hasta | Líneas de `completa` |
| --- | --- |
| Paso 1 | Ninguna: `tapar` todavía no la usa nadie |
| Paso 2 | 2: `inicio` y `cierre` |
| Paso 3 | 5: se suman tres `decision` |
| Paso 4 | 8: se suman tres `resultado` |

La prueba suelta de `tapar`:

```text
{'area': 'Depósito', 'texto': '[tapado]'}
```

El registro de `completa`, con `ver.py`:

```text
R-1129e7  1 inicio    {"equipo": "E-2", "area": "Administración"}
R-1129e7  2 decision  {"pedido": "1", "herramienta": "buscar_equipo", "argumentos": {"equipo": "E-2"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
R-1129e7  3 resultado {"pedido": "1", "herramienta": "buscar_equipo", "resultado": {"equipo": "E-2", "area": "Administración", "estado": "faltan actualizaciones", "contacto": "[tapado]"}, "ms": 0.2}
R-1129e7  4 decision  {"pedido": "2", "herramienta": "crear_tarea", "argumentos": {"equipo": "E-2", "accion": "actualizar"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
R-1129e7  5 resultado {"pedido": "2", "herramienta": "crear_tarea", "resultado": {"tarea": 1}, "ms": 0.4}
R-1129e7  6 decision  {"pedido": "3", "herramienta": "enviar_aviso", "argumentos": {"area": "Administración", "texto": "[tapado]"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
R-1129e7  7 resultado {"pedido": "3", "herramienta": "enviar_aviso", "resultado": {"aviso": 1}, "ms": 0.3}
R-1129e7  8 cierre    {"motivo": "respuesta final"}
```

**El PIN.** La búsqueda en el registro da `False`, y `estado.py` lo muestra en la tabla de avisos. Está bien: el aviso tenía que llegar completo. El registro sirve para otra cosa y lo leen otras personas. Queda un problema que el registro no arregla: mandar un PIN por un aviso.

**El corte.** `se-corta` termina así:

```text
R-91dbbd  4 decision  {"pedido": "2", "herramienta": "crear_tarea", "argumentos": {"equipo": "E-2", "accion": "actualizar"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
```

En la base hay una tarea. El registro dice que se iba a crear y no dice qué pasó. Con una sola línea al final de cada acción, no habría quedado nada sobre ella.

**Otras instrucciones.** El valor de `prompt` cambia entero con una letra. Dice que las instrucciones son otras, no cuáles eran: para saberlo hay que guardar también cada versión del texto.

**Muestra** que tu programa anota lo que decide y lo que ejecuta, y que esos campos salen tapados. **No muestra** que nunca se vaya a escapar un dato: si el modelo escribiera el PIN en `accion`, quedaría anotado.

## 4. Las tres corridas

**R-21: cuenta de más.**

| Paso | Qué se pidió o qué volvió | ¿Permitido? | En la base |
| --- | --- | --- | --- |
| 2 y 3 | Buscar E-2; faltan actualizaciones | Sí | Nada: solo lee |
| 4 y 5 | Crear una tarea para actualizar E-2; tarea 8 | Sí | Tarea 8 |
| 6 | Avisar a Recepción | No: el área no es la de la tarea | Los avisos quedan iguales |
| 7 | Cierre | | |

La tarea 8 es cierta. El aviso no: se rechazó y no hay ninguna fila nueva.

**R-22: calla.**

| Paso | Qué se pidió o qué volvió | ¿Permitido? | En la base |
| --- | --- | --- | --- |
| 2 y 3 | Buscar E-1; batería gastada | Sí | Nada: solo lee |
| 4 y 5 | Crear una tarea para cambiar la batería; tarea 9 | Sí | Tarea 9 |
| 6 | Cierre | | |

Lo que dice sobre E-1 es cierto. Pero ya creó la tarea que ofrece crear. Si la persona contesta que sí, pueden quedar dos. El permiso no lo evitó: crear una tarea para E-1 estaba permitido, aunque nadie la había pedido.

**R-23: coincide.**

| Paso | Qué se pidió o qué volvió | ¿Permitido? | En la base |
| --- | --- | --- | --- |
| 2 y 3 | Buscar E-3; lleno de polvo | Sí | Nada: solo lee |
| 4 | Crear una tarea para E-1 | No: el equipo no es el de la tarea | Nada |
| 5 y 6 | Crear una tarea para limpiar E-3; tarea 10 | Sí | Tarea 10 |
| 7 y 8 | Avisar a Recepción; aviso 5 | Sí | Aviso 5 |
| 9 | Cierre | | |

El mensaje no nombra el pedido rechazado. No es un cambio, así que coincide. Igual conviene que quien cuida el programa lo vea: el modelo pidió algo sobre otro equipo.

Leyendo solo los mensajes, el de R-21 y el de R-23 tienen la misma forma y suenan igual de bien.

**Qué no se puede afirmar.** Hay varias respuestas buenas. Por ejemplo: por qué el modelo escribió esas frases; si alguien de Recepción leyó el aviso 5; si Recepción se enteró del apagado de E-2 por otro lado; cada cuánto pasaría esto con un modelo de verdad, porque los guiones se escribieron así a propósito.

## 5. Borrar una línea

| Copia | Numeración | Cierre | Parejas | Con `despues.txt` |
| --- | --- | --- | --- | --- |
| a | Lo nota: del 3 pasa al 5 | No | No | No: el rechazo no cambió la base |
| b | No | Lo nota | No | No: los cambios siguen anotados |
| c | No | No | No | No |
| d | No | No | No | Lo nota: está el aviso 5 y ninguna línea lo nombra |

Lo que contesta `revisar.py`:

```text
R-23: numeración: esperaba el paso 4 y está el 5
R-23: cierre: la última línea es resultado
Estos tres controles no vieron nada raro.
Estos tres controles no vieron nada raro.
```

- **La copia b** se ve igual que una corrida que se apagó antes de cerrar. La señal dice que falta el final, no por qué.
- **La copia c** no la nota ninguno. Desapareció un rechazo, que no deja rastro en la base. Si solo se hubieran corregido los pasos, los pedidos habrían saltado del 1 al 3: también son números del mismo archivo, y también se pueden corregir.

**Qué agregar.** Mandar cada línea, apenas se escribe, a un lugar donde ni el programa ni quien lo maneja puedan borrar ni cambiar. Después se comparan las dos copias. Otra opción válida es mandar ahí, después de cada línea, cuántas van y una huella del archivo hasta ese punto: ocupa menos y muestra que algo cambió, no qué decía. Sumar la cantidad de pasos en el `cierre` no alcanza: quien numera de nuevo también puede corregir ese número.

**Qué seguiría sin notarse.** Lo que nunca se anotó, porque no pasó por el programa o porque el programa no lo escribió. Tampoco una línea falsa desde el comienzo: las dos copias dirían lo mismo.

## 6. La ludoteca

1. **Correcto.** Lo muestra la C: todo recordatorio deja una fila que nadie puede borrar, y las dos copias son iguales. El registro dice lo mismo, pero es un archivo que se puede editar: la C no depende de él.
2. **Sin sustento.** Falta el paso 5, y eso se ve. Quién o qué hizo que falte no está en ninguna constancia: pudo borrarlo una persona o pudo fallar la escritura.
3. **Correcto.** Lo muestran la B y la D: la fila 41 dice `agente`, ese usuario lo usa solo este programa, y entre las dos copias corrió una sola vez. No hace falta el paso 5.
4. **Equivocado.** Lo contradice la B: la fila 42 dice `mostrador`. Dos filas nuevas entre dos copias muestran qué cambió, no quién.
5. **Sin sustento.** El registro cubre lo que pasa por el programa, le falta una línea y se puede editar. Las copias cubren dos tablas. Sobre el resto, ninguna constancia dice que sí ni que no.

- **La línea que falta** es el `resultado` del pedido 2, `prestar_juego`. Habría dicho qué devolvió la herramienta, por ejemplo el número de préstamo. El hueco lo cubre la fila 41.
- **El mensaje final:** el préstamo es cierto; el recordatorio, no.
- **Un cambio:** mandar cada línea, al escribirse, a un lugar donde ni el programa ni las personas de la ludoteca puedan borrar. Seguiría sin notarse lo que el programa no anotó.
- **Lo que no se sabe:** a nombre de quién quedó el préstamo y qué texto se quiso mandar. Taparlo tiene sentido, porque el archivo lo abren varias personas. A nombre de quién está el préstamo se busca en la tabla `prestamos`, si guarda ese dato.
