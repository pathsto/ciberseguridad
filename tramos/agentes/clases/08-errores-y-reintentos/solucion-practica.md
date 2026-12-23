# Una resolución de referencia

Las fallas y las respuestas del modelo están escritas de antemano: los intentos y las tareas de tu programa tienen que coincidir con estos. Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Tu código puede estar escrito de otra manera, y tus frases para la persona pueden ser otras: para eso está el verificador.

## 1. Preparar y mirar

- `Rechazo` promete que no se hizo nada y que el mismo pedido va a dar lo mismo. `Ocupada` promete que no se hizo nada y que más tarde puede andar. El timeout no es una falla de la mesa: es de la espera, y Python la llama `TimeoutError`.
- `except Exception` atrapa las tres, y no hace ninguna diferencia. Repite hasta cuatro veces, sin esperar.

```text
Intento 1: {"tarea": 1}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

## 2. Las lecturas

**RFC 9110, §9.2.2.**

- PUT, DELETE y los métodos seguros, que solo leen, como GET. POST no está.
- No deja de serlo: «a server is free to log each request separately». Lo que cuenta es el efecto que se pidió, no lo que el servidor anota para sí.
- Si tiene cómo saber que, en ese caso, repetir da lo mismo, aunque el método no sea idempotente; o si tiene cómo detectar que el pedido original nunca se aplicó.
- La primera es la clave por paso: la mesa promete que repetir con la misma clave no agrega nada. La segunda es preguntar por el estado.

**Factor 9.**

- Se agrega a los mensajes y el modelo lo recibe en la vuelta siguiente.
- Cuenta los errores seguidos, y vuelve a cero cuando algo sale bien. Al tercero, corta, rearma lo que recibe el modelo o deriva a una persona.
- El modelo recibiría un error y podría pedir la tarea otra vez, cuando quizá ya existe. El ejemplo sirve para lo que se corrige; con un timeout sobre una acción, falta resolver la duda antes.

## 3. La tabla y el reintento a ciegas

| Caso | Qué recibe el programa | ¿Se sabe si se hizo? | Qué haría | Tareas a ciegas |
| --- | --- | --- | --- | --- |
| `bien` | El número de la tarea | Sí, se hizo | Nada: seguir | 1 |
| `ocupada` | Dos `Ocupada` y después el número | Sí: las dos primeras veces, no | Esperar y repetir | 1 |
| `rechaza` | `Rechazo` | Sí: no se hizo | Corregir | 1, de E-3 |
| `muda` | Timeout | No | Preguntar por el estado | **2** |

En `muda`, la mesa de la parte 3 no acepta claves todavía: repetir puede duplicar. Como nadie más la usa, alcanza con mirar si hay una tarea nueva para E-2. Si no hubiera cómo distinguirla, se deriva.

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Intento 2: {"tarea": 2}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

```text
tareas: 2
    1  E-2  actualizar
    2  E-2  actualizar
```

- En `rechaza` hay cuatro intentos con E-9. Los tres últimos fueron inútiles: el primero ya decía que ese equipo no existe, y mandar lo mismo no lo cambia.
- `perdida` empieza con el mismo renglón que `muda`: `Intento 1: TimeoutError: pasaron 5 segundos sin respuesta`. El programa no puede distinguirlas con lo que recibe. Necesita un dato de la mesa.
- `siempre-ocupada` termina con «Quedó creada la tarea» y la base tiene cero. El programa le pasó el error al modelo, y el guion cierra igual. La persona tendría que haber recibido: «No se creó la tarea. La mesa contestó cuatro veces que está ocupada».

**Demuestra** que, con este programa, un timeout puede dejar dos tareas. **No demuestra** cada cuánto pasa: las fallas están puestas a propósito.

## 4. La mesa reconoce la clave

| `misma_clave.py` | Primera `k-1` | Segunda `k-1` | `k-2` | Tareas |
| --- | --- | --- | --- | --- |
| Como estaba | Tarea 1 | Tarea 2 | Tarea 3 | 3 |
| Solo con `UNIQUE` | Tarea 1 | `IntegrityError` | Tarea 2 | 2 |
| Devolviendo la que existe | Tarea 1 | Tarea 1 | Tarea 2 | 2 |

Con `UNIQUE` sola no hay duplicado, pero la segunda respuesta parece una falla. Un programa que la reciba creería que la tarea no se creó.

```python
# mesa.py
def crear_tarea(equipo, accion, clave=None):
    """Agrega una tarea y devuelve su número. Si la clave ya está, devuelve esa tarea."""
    con = sqlite3.connect(BASE)
    try:
        if con.execute("SELECT 1 FROM equipos WHERE id = ?", (equipo,)).fetchone() is None:
            raise Rechazo(f"no existe el equipo {equipo}")
        try:
            cursor = con.execute(
                "INSERT INTO tareas (equipo, accion, clave) VALUES (?, ?, ?)",
                (equipo, accion, clave))
        except sqlite3.IntegrityError:
            return buscar_por_clave(clave)
        con.commit()
        return {"tarea": cursor.lastrowid}
    finally:
        con.close()
```

También se puede buscar la clave antes de insertar. Anda igual en estas pruebas, y conviene dejar `UNIQUE`: si llegan dos pedidos a la vez, los dos pueden buscar antes de que el otro guarde.

Sin clave salen `{'tarea': 1} {'tarea': 2}`: la columna queda en `NULL`, y SQLite considera cada `NULL` distinto de los demás.

## 5. El programa decide

```python
# agente.py
def clave_del_paso(corrida, numero):
    """Devuelve la clave de ese paso. Si no tiene, crea una y la guarda."""
    con = abrir_libreta()
    fila = con.execute("SELECT clave FROM pasos WHERE corrida = ? AND numero = ?",
                       (corrida, numero)).fetchone()
    if fila is None:
        clave = str(uuid.uuid4())
        con.execute("INSERT INTO pasos VALUES (?, ?, ?)", (corrida, numero, clave))
        con.commit()
    else:
        clave = fila[0]
    con.close()
    return clave


def hacer_paso(corrida, numero, argumentos, funciones, esperar):
    """Pide la tarea sin repetirla y devuelve el resultado."""
    clave = clave_del_paso(corrida, numero)
    hubo_timeout = False
    for intento in range(INTENTOS):
        if intento > 0:
            esperar(ESPERAS[intento - 1])
        try:
            return funciones["crear_tarea"](**argumentos, clave=clave)
        except Rechazo as error:
            return {"error": str(error)}
        except Ocupada:
            pass
        except TimeoutError:
            hubo_timeout = True
    if not hubo_timeout:
        return {"derivar": "La mesa sigue ocupada. La tarea no se creó.", "se_hizo": "no"}
    tarea = funciones["buscar_por_clave"](clave)
    if tarea is not None:
        return tarea
    return {"derivar": "La mesa no contestó y la tarea no aparece. Puede llegar más tarde.",
            "se_hizo": "no se sabe"}
```

La clave también se puede armar sin azar, por ejemplo `f"{corrida}/{numero}"`, si el nombre de la corrida no se repite nunca. El verificador la acepta. No sirve `hash()`: con textos, da otro número cada vez que se abre Python, y al retomar la clave sería otra.

`muda`, terminado:

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 1 s
Intento 2: {"tarea": 1}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

`siempre-muda`:

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 1 s
Intento 2: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 2 s
Intento 3: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 4 s
Intento 4: TimeoutError: pasaron 5 segundos sin respuesta
Pregunta por el estado: {"tarea": 1}
Dice el modelo: Quedó creada la tarea para actualizar E-2.
```

`tarde`, y después `estado.py`:

```text
Intento 1: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 1 s
Intento 2: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 2 s
Intento 3: TimeoutError: pasaron 5 segundos sin respuesta
Espera simulada: 4 s
Intento 4: TimeoutError: pasaron 5 segundos sin respuesta
Pregunta por el estado: null
Para una persona: {'derivar': 'La mesa no contestó y la tarea no aparece. Puede llegar más tarde.', 'se_hizo': 'no se sabe'}
```

```text
tareas: 1
    1  E-2  actualizar
```

| Caso | Intentos | Esperas | Tareas a ciegas | Tareas ahora |
| --- | --- | --- | --- | --- |
| `bien` | 1 | ninguna | 1 | 1 |
| `ocupada` | 3 | 1 y 2 s | 1 | 1 |
| `rechaza` | 1 con E-9 y 1 con E-3 | ninguna | 1 | 1 |
| `muda` | 2 | 1 s | 2 | 1 |
| `perdida` | 2 | 1 s | 1 | 1 |
| `siempre-ocupada` | 4 | 1, 2 y 4 s | 0 | 0, y se deriva |
| `siempre-muda` | 4 | 1, 2 y 4 s | 4 | 1 |
| `tarde` | 4 | 1, 2 y 4 s | 4 | 1, y se deriva |
| `dos-iguales` | 1 por paso | ninguna | 2 | 2 |
| `corte` y `--seguir` | 1 en cada corrida | ninguna | 2 | 1 |

- En `tarde`, los cuatro pedidos llegaron con la misma clave. El primero creó la tarea y los otros tres encontraron la que ya estaba.
- En `corte`, queda una porque `clave_del_paso` hace el `commit` antes de que `hacer_paso` mande nada. El fake model repite el mismo guion al retomar, así que el paso 1 vuelve a ser el mismo. Con un modelo de verdad haría falta además guardar los mensajes, para no preguntarle otra vez algo que ya contestó.
- La decisión que cambió es la de `muda`: de preguntar por el estado a esperar y repetir. Lo permitió la clave: ahora, para la mesa, repetir ese pedido tiene el mismo efecto que hacerlo una vez.

**Demuestra** que en estos casos queda la cantidad de tareas pedida. **No demuestra** cómo falla una mesa de verdad, ni que cumpla lo que promete.

## 6. La sala de ensayo

| | Próximo paso | Qué lo decide |
| --- | --- | --- |
| A | Esperar y repetir, con la clave `p-31/2` | La herramienta devuelve la reserva que ya tiene esa clave |
| B | Preguntar por el estado con `ver_encargos()` | No se sabe si se hizo, no acepta claves y cuesta plata. Hay dónde mirar |
| C | Esperar hasta las 16 y repetir | `EnPausa` promete que no tomó el encargo. No hace falta clave |
| D | Corregir | Rechazo: junio tiene 30 días. El motivo vuelve al modelo, que puede pedir el 30 |
| E | Derivar | No acepta claves ni deja registro, y repetirlo haría pasar a otra banda |

- **B.** Si aparece un encargo de 50 de hoy, cerca de las 11, se hizo: no se repite. Solo el agente encarga, así que no puede ser de otro. Si no aparece, todavía puede estar por tomarse. Después de las 11:01 ya no: lo que no tomó dentro del minuto se descarta. Se mira otra vez, y si sigue sin estar, se puede repetir.
- **C** es la misma herramienta que B y se decide distinto. No la elige el nombre de la herramienta, sino qué se sabe después de la falla.
- **E.** Por ejemplo: «Pedí que el altavoz llame a la banda que sigue y no tuve respuesta. No sé si se escuchó. ¿Podés fijarte si pasó alguien antes de llamar de nuevo?».
- **La clave con sala y fecha.** `reservar` devuelve la reserva del lunes, que está cancelada, y no agrega otra. El 12 no la tiene nadie, y el programa puede creer que sí, porque recibió una reserva. El contenido es el mismo; el paso, no.
- **No se puede saber**, por ejemplo, si la reserva de A ya estaba hecha antes de repetir, o si alguien escuchó el altavoz.

Si en B pusiste «esperar y repetir», fijate qué te cuesta equivocarte: cien afiches pagos en vez de cincuenta. Si en C pusiste «preguntar por el estado», no es peligroso, pero la herramienta ya te lo había dicho.
