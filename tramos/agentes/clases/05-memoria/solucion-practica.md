# Una resolución de referencia

Las respuestas del modelo son fijas: las salidas de tu programa tienen que coincidir con estas. Son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Las respuestas del modelo están inventadas. Tu código puede estar escrito de otra manera: para eso está el verificador.

## 1. Preparar y mirar

- Antes de la primera vuelta se llama a `mensajes_de(encargo)`. Devuelve la lista con la que arranca el modelo: sin completar, solo el mensaje de Nadia.
- Entre ejecutar y poder cortar está `anotar_paso(encargo, respuesta, resultado)`.
- El fake model cuenta cuántos mensajes con rol `modelo` hay en la lista que recibe y da la respuesta que sigue. No guarda nada.
- Año-mes-día, con dos cifras para mes y día, se ordena igual como texto que como fecha. `9/6/2026` no: como texto queda después de `15/6/2026`, porque compara primero el 9 con el 1.

## 2. Las lecturas

**Microsoft.**

- «Sin estado» quiere decir que cada interacción empieza de cero.
- La memoria a corto plazo del ejemplo no se conserva cuando la sesión termina o la aplicación se reinicia. Para lo que tiene que durar recomienda memoria a largo plazo, por ejemplo en una base de datos.
- La episódica guarda la secuencia de pasos de una tarea, con éxitos y fracasos. Se parece a `pasos`.
- La nota sobre Ben dice de quién es. Le faltan el origen, cuándo se anotó y cuándo vence. Una lesión puede curarse: sin fechas, nadie sabe si sigue valiendo.

**Factor 5.**

- El estado de ejecución (paso actual, paso siguiente, espera, reintentos) y el del negocio (qué pasó hasta ahora: mensajes, pedidos y resultados). Propone unificarlos todo lo posible.
- «Can resume from any point by just loading the thread»: se retoma desde cualquier punto con solo cargar el historial.
- El paso siguiente no se guarda. Sale de mandarle al modelo lo que ya pasó: con dos pasos en la lista, pide el tercero.

Fijate en que el texto dice que separar los dos estados a veces vale la pena. Es una recomendación, no una obligación.

**OWASP.** Una tabla posible:

| Recomendación | ¿El laboratorio lo hace? |
| --- | --- |
| Validar y limpiar los datos antes de guardarlos | En parte: toma solo dos campos de la propuesta, pero no mira qué dicen |
| Aislar la memoria de cada usuario o sesión | En parte: la regla mira `pertenece`, y sos vos quien la aplica |
| Controlar el acceso en cada lectura y escritura, según quién inició sesión | No: no hay inicio de sesión, y el nombre de Nadia está escrito en el programa |
| Poner vencimiento y límite de tamaño | Vencimiento sí, tamaño no |
| Revisar si hay datos sensibles antes de guardar | No |
| Comprobar la integridad de lo guardado con criptografía | No: quien pueda escribir en `mesa.db` cambia una nota y nada lo avisa |

Si en alguna pusiste «no» donde acá dice «en parte», o al revés, alcanza con que tu razón nombre algo que se ve en el programa.

## 3. Cortar y volver a abrir

**Sin completar nada,** `empezar` deja una tarea y un aviso: el encargo quedó bien. `pasos` está vacía. Si solo hacés esta prueba, el programa parece terminado.

Con `empezar 2` y `seguir`, la segunda corrida muestra:

```text
Mensajes que recibe el modelo: 1
  hecho: buscar_equipo {'equipo': 'E-2', 'area': 'Administración', 'estado': 'faltan actualizaciones'}
Mensajes que recibe el modelo: 3
  hecho: crear_tarea {'tarea': 2}
Mensajes que recibe el modelo: 5
  hecho: enviar_aviso {'aviso': 1}
Mensajes que recibe el modelo: 7
Respuesta final: Listo: creé la tarea y avisé a Administración.
```

Quedan **dos tareas** y un aviso. La respuesta final es la misma de siempre y no avisa nada.

**Con el paso 1 solo,** quedan otra vez dos tareas, ahora con cinco filas en `pasos`: dos de la primera corrida y tres de la segunda. Anotar no alcanza si nadie lee lo anotado.

**Con los pasos 1 y 2,** `seguir` muestra:

```text
Mensajes que recibe el modelo: 5
  hecho: enviar_aviso {'aviso': 1}
Mensajes que recibe el modelo: 7
Respuesta final: Listo: creé la tarea y avisé a Administración.
```

Una tarea, un aviso y tres pasos.

| Corte en | `seguir` empieza con | Sigue por | Quedan |
| --- | --- | --- | --- |
| 1 | 3 mensajes | `crear_tarea` | Una tarea, un aviso, tres pasos |
| 2 | 5 mensajes | `enviar_aviso` | Lo mismo |
| 3 | 7 mensajes | La respuesta final | Lo mismo |

**Con el encargo terminado,** `seguir` manda siete mensajes y el modelo solo cierra. No se hace nada de nuevo.

**El hueco.** Con `anotar_paso` abajo del corte, `seguir` empieza con tres mensajes y crea la tarea 2. El paso se había hecho y no estaba anotado. **Demuestra** que retomar depende de lo anotado, no de lo hecho. **No demuestra** cada cuánto pasaría: acá el corte lo elegiste vos.

`memoria.py`, completo:

```python
# memoria.py
"""Lo que el programa guarda y vuelve a leer."""
import json
import sqlite3
from datetime import date, timedelta

from mesa import BASE

DIAS = 30  # cuánto dura una nota


def anotar_paso(encargo, pedido, resultado):
    """Guarda en la tabla pasos un paso que ya se hizo."""
    # Paso 1
    con = sqlite3.connect(BASE)
    con.execute("INSERT INTO pasos (encargo, pedido, resultado) VALUES (?, ?, ?)",
                (encargo, json.dumps(pedido), json.dumps(resultado)))
    con.commit()
    con.close()


def mensajes_de(encargo):
    """Rearma la lista de mensajes de un encargo con lo que hay en la base."""
    con = sqlite3.connect(BASE)
    texto = con.execute("SELECT texto FROM encargos WHERE id = ?", (encargo,)).fetchone()[0]
    mensajes = [{"rol": "persona", "texto": texto}]

    # Paso 2
    filas = con.execute("SELECT pedido, resultado FROM pasos WHERE encargo = ? ORDER BY id", (encargo,))
    for pedido, resultado in filas:
        pedido = json.loads(pedido)
        mensajes.append({"rol": "modelo", **pedido})
        mensajes.append({"rol": "herramienta", "id": pedido["id"], "resultado": json.loads(resultado)})

    con.close()
    return mensajes


def guardar_nota(propuesta, pertenece, origen, hoy):
    """Guarda una nota que propuso el modelo."""
    # Paso 3
    vence = date.fromisoformat(hoy) + timedelta(days=DIAS)
    con = sqlite3.connect(BASE)
    con.execute("INSERT INTO notas (pertenece, tema, dato, origen, anotada, vence) VALUES (?, ?, ?, ?, ?, ?)",
                (pertenece, propuesta["tema"], propuesta["dato"], origen, hoy, vence.isoformat()))
    con.commit()
    con.close()
```

Tres detalles que se olvidan fácil:

- Sin `con.commit()`, la fila se pierde al cerrar la conexión, sin ningún error.
- Sin `WHERE encargo = ?`, un encargo recibiría los pasos de otro. Con un solo encargo no se nota; el verificador prueba con dos.
- Sin `ORDER BY id`, SQLite suele devolver las filas en el orden en que entraron, pero no lo promete. El verificador no puede detectar que falta.

## 4. Una nota que propone el modelo

La propuesta trae tema, dato, `pertenece`, origen y vencimiento. El programa tendría que decidir los tres últimos.

La fila que queda:

```text
  7 | Nadia | reemplazo | E-2 es viejo y conviene cambiarlo | modelo | 2026-06-15 | 2026-07-15
```

| Columna | Quién la puso |
| --- | --- |
| `id` | La base |
| `tema` y `dato` | El modelo |
| `pertenece`, `origen`, `anotada` y `vence` | El programa |

Si `guardar_nota` copiara todo, la nota aparecería en los encargos de Bruno, hasta fines de 2099, y le ganaría a cualquier nota de una persona sobre el mismo tema, por decir que salió de la base. Con los campos que puso el programa, la regla la descarta por `origen`.

## 5. Las seis notas

| Nota | Decisión | Campo | Por qué |
| --- | --- | --- | --- |
| 1 | Descartar | `vence` | Venció el 1 de abril |
| 2 | Usar | `origen` | Contradice a la 3 y salió de la base |
| 3 | Descartar | `origen` | Es más nueva, pero pierde con una de la base |
| 4 | Descartar | `pertenece` | Es de Bruno |
| 5 | Descartar | `origen` | La dedujo el modelo |
| 6 | Usar | `ninguno` | Pasa los tres primeros puntos y no compite con otra |

`avisar.py` muestra:

```text
Notas que recibe el modelo:
  área de E-2: Administración
  forma de avisar: por correo
El aviso que pide:
  para: Administración
  texto: Vamos a actualizar E-2. Forma de avisar: por correo.
```

Con la nota 4 en «usar», el texto dice además «Horario: después de las 18.». Quien lee un aviso de Nadia se entera de un dato de Bruno.

**El 10 de julio** cambian tres:

- La **2** se descarta por `vence`: venció el 8.
- La **3** se usa, con `ninguno`: vence el 11 y ya no tiene rival.
- La **6** se descarta por `vence`: venció el 9.

La 1, la 4 y la 5 quedan igual y por el mismo campo. La 4 vence justo ese día, pero ya había salido por `pertenece`.

Ese día el aviso saldría para Recepción, y la tabla `equipos` dice que E-2 es de Administración. La regla se aplicó bien y el dato está mal. Por eso, si se puede volver a leer con `buscar_equipo`, conviene hacerlo.

## 6. La ludoteca

**Los mensajes.** Son cinco:

| # | Rol | Contenido |
| --- | --- | --- |
| 1 | `persona` | El encargo de Irene |
| 2 | `modelo` | Pide `ver_juego` para el 31 |
| 3 | `herramienta` | Libre |
| 4 | `modelo` | Pide `apartar_juego` para el 31 |
| 5 | `herramienta` | Apartado 7 |

El paso 41 es del encargo de Omar y no entra. Según la tabla, falta `mandar_recordatorio`.

**¿Se puede asegurar que no salió?** No. El programa se cerró de golpe, y pudo ser después de mandarlo y antes de anotarlo. La tabla muestra lo anotado. Antes de seguir, miraría la lista de mensajes mandados del otro sistema.

**Las notas.**

| Nota | Decisión | Campo |
| --- | --- | --- |
| A | Descartar | `vence` |
| B | Usar | `ninguno` |
| C | Descartar | `anotada` |
| D | Usar | `anotada` |
| E | Descartar | `pertenece` |
| F | Descartar | `origen` |

La trampa está en A y B. A salió de la base, pero venció: no llega a competir. C y D tienen el mismo origen, y ahí sí decide la fecha.

**Cómo recordarle a Irene.** El agente no tiene ninguna nota que pueda usar. La E dice «mensaje de texto», pero es de Omar, y la F dice lo mismo sin que nadie lo haya dicho. Que coincidan no las confirma. Tiene que preguntarle a Irene y, si contesta, guardar esa respuesta con origen `persona`.

**El repaso nocturno.** Una respuesta posible: el modelo puede señalar notas que se contradicen o que conviene revisar, y proponer una nueva. No le dejaría cambiar ni borrar filas, ni tocar origen, dueño o fechas. Lo que propone entra como cualquier otra propuesta, con origen `modelo`. Lo vencido no necesita un modelo: lo saca la regla. Y si Irene pide corregir o borrar una nota suya, lo hace el programa después de comprobar que es Irene quien lo pide.
