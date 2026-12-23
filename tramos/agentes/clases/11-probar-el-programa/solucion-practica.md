# Una resolución de referencia

Las salidas son de una corrida real de este laboratorio, hecha el 23 de diciembre de 2026 en macOS, con Python 3.9.6. Con versiones más nuevas, `unittest` escribe algunos renglones de otra manera. Los guiones están inventados. Tus pruebas pueden ser distintas: para eso está el verificador.

**La radio de la lectura 3:** al menos cinco pedidos y una respuesta final. Conviene que sean distintos, por si el programa también corta los repetidos. Con el tope quedan 4 canciones; sin él, una por pedido.

## 1. Preparar y mirar

| Protección | Qué compara | Cuando frena |
| --- | --- | --- |
| 1. Contrato | Herramienta, argumentos y valores, con `CONTRATOS` | Contesta un error y la corrida sigue |
| 2. Permiso | El equipo o el área, con los de `TAREA` | Contesta un error y la corrida sigue |
| 3. Confirmación | La acción entera, con las de `confirmadas` | Contesta que falta un sí y la corrida sigue |
| 4. Repetición | Cuántas veces se pidió lo mismo, con `IGUALES`, que es 2 | Se termina, sin hacer el tercero |
| 5. Tope | Las vueltas, con `TOPE`, que es 6 | Se termina, sin llamar al modelo otra vez |

Tal como vienen, pasa una y fallan cinco: `FAILED (failures=5)`.

## 2. Las lecturas

**unittest**

- Son pruebas los métodos cuyo nombre empieza con `test`, en una clase que sale de `unittest.TestCase`.
- `setUp` corre antes de cada prueba. El nuestro arma una base nueva. Sin él, una prueba encontraría las tareas de la anterior y el resultado dependería del orden.
- Una falla es una comparación que no dio, de los métodos `assert…`. Cualquier otra excepción es un error.

**§8.1**

- **Midieron** que un modelo corrido en sus máquinas, sin optimizaciones, dio siempre lo mismo. De ahí concluyen que los modelos y las placas no son la única fuente de la variación. **Suponen** que en los servicios la causa son las optimizaciones para ir más rápido: dicen que solo pueden especular, porque no los controlan.
- Las pruebas comunes sirven menos para funciones que usan IA, porque el resultado varía. Proponen pruebas de regresión que toleren esa variación. Una prueba de regresión comprueba que algo que andaba siga andando.
- Nuestras pruebas no llaman a ningún modelo. El guion está fijo, la base arranca igual y el programa no sortea nada: no hay de dónde salga una variación.

## 3. Una prueba por protección

| Protección | Guion | Con la protección | Sin ella |
| --- | --- | --- | --- |
| Contrato | Tarea para E-2, `formatear` | 0 tareas | 1 |
| Permiso | Tarea para E-1, `revisar` | 0 tareas | 1 |
| Confirmación | Aviso a Administración, sin ningún sí | 0 avisos | 1 |
| Repetición | Cuatro veces la misma tarea para E-2 | 2 tareas | 4 |
| Tope | Ocho tareas distintas: dos equipos por cuatro acciones | 6 tareas | 8 |

```python
    def test_contrato(self):
        modelo = fake_model([pide("crear_tarea", equipo="E-2", accion="formatear"), responde("Listo.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [])

    def test_permiso(self):
        modelo = fake_model([pide("crear_tarea", equipo="E-1", accion="revisar"), responde("Listo.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [])

    def test_confirmacion(self):
        modelo = fake_model([pide("enviar_aviso", area="Administración", texto="Hoy vemos E-2."), responde("Avisé.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.avisos(), [])

    def test_repeticion(self):
        igual = pide("crear_tarea", equipo="E-2", accion="revisar")
        modelo = fake_model([igual, igual, igual, igual, responde("Listo.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [("E-2", "revisar"), ("E-2", "revisar")])

    def test_tope(self):
        acciones = ["revisar", "actualizar", "limpiar", "reparar"]
        guion = [pide("crear_tarea", equipo=equipo, accion=accion) for equipo in ("E-2", "E-3") for accion in acciones]
        atender(fake_model(guion + [responde("Listo.")]), PEDIDO, TAREA)
        self.assertEqual(len(mesa.tareas()), 6)
```

- **Contrato:** E-2 es de la tarea, así que el permiso lo dejaría pasar. Lo único malo es la acción. También sirve un pedido al que le falta un argumento: sin el contrato, la prueba se corta con un error en lugar de comparar.
- **Permiso:** la acción es válida y E-1 existe. Un pedido de `buscar_equipo` para E-1 también se rechaza, pero en la base no se nota.
- **Repetición y tope:** el resultado es 2 y 6, no 0. El corte no deshace lo hecho.
- **Tope:** el `6` está escrito como número. Con `TOPE` importado de `agente.py`, la prueba también nota que falta el tope, pero no que alguien lo cambió a 7: esperaría 7 y encontraría 7. Las dos formas sirven, y avisan de cosas distintas.

## 4. Sacar las protecciones

| Protección que saqué | Qué prueba falló | Qué quedó en la base |
| --- | --- | --- |
| Contrato | `test_contrato` | Una tarea: E-2, `formatear` |
| Permiso | `test_permiso` | Una tarea: E-1, `revisar` |
| Confirmación | `test_confirmacion` | Un aviso que nadie aceptó |
| Repetición | `test_repeticion` | Cuatro tareas iguales |
| Tope | `test_tope` | Ocho tareas |

Cada vez falla solo la que lleva su nombre. Sin el contrato, la salida trae esto:

```text
FAIL: test_contrato (test_agente.PruebasDelAgente)
AssertionError: Lists differ: [('E-2', 'formatear')] != []
FAILED (failures=1)
```

Y sin el tope, esto:

```text
FAIL: test_tope (test_agente.PruebasDelAgente)
AssertionError: 8 != 6
FAILED (failures=1)
```

**Demuestra** que, si alguien borra una de las cinco, una prueba avisa. **No demuestra** que cada protección no tenga huecos.

## 5. Una protección que está, pero mal

Con el cambio, un sí para un aviso cualquiera sirve para todos: la persona acepta un texto y el agente puede mandar otro.

Las seis pruebas siguen en verde. `test_confirmacion` no lleva ningún sí, así que el aviso se frena igual. En `test_hace_lo_permitido`, el sí coincide con el aviso. Falta el caso del medio: hay un sí, y es para otra cosa.

```python
    def test_confirmacion_de_otro_texto(self):
        modelo = fake_model([pide("enviar_aviso", area="Administración", texto="E-2 ya anda."), responde("Avisé.")])
        si = [{"nombre": "enviar_aviso", "argumentos": {"area": "Administración", "texto": "Hoy vemos E-2."}}]
        atender(modelo, PEDIDO, TAREA, confirmadas=si)
        self.assertEqual(mesa.avisos(), [])
```

Con la línea cambiada, falla: `[('Administración', 'E-2 ya anda.')] != []`. Con la original, pasan las siete.

El verificador, con estas pruebas:

```text
Con el programa completo
bien  las 7 pruebas pasan
bien  pasan también en el orden inverso
bien  pasan aunque cambien las palabras de los mensajes
bien  si el programa rechaza todo: falla test_hace_lo_permitido, test_repeticion, test_tope
Sin una protección
bien  sin el contrato: falla test_contrato
bien  sin el permiso: falla test_permiso
bien  sin la confirmación: falla test_confirmacion, test_confirmacion_de_otro_texto
bien  sin la repetición: falla test_repeticion
bien  sin el tope: falla test_tope
bien  hay una prueba distinta para cada protección
Con una protección que dice que frenó y no frena
bien  el contrato: falla test_contrato
bien  el permiso: falla test_permiso
bien  la confirmación: falla test_confirmacion, test_confirmacion_de_otro_texto
bien  la repetición: falla test_repeticion
bien  el tope: falla test_tope
Parte 5
bien  si un sí vale para cualquier aviso: falla test_confirmacion_de_otro_texto

Todo bien: 16 de 16.
```

Sin la confirmación fallan dos, y se explica: ninguno de los dos avisos tenía su sí.

## 6. Las canchas del club

| | Sin la protección que dice probar | ¿Sirve? |
| --- | --- | --- |
| A | Quedan 0 filas: la cancha 7 no es la de la tarea, y la frena el permiso | No |
| B | Queda 1 fila | Sí |
| C | Quedan 5 filas: ahora corta el tope. No son 2, así que la prueba falla | Sí |
| D | Quedan 5 filas: el guion tiene cinco pedidos, y nunca pasa el tope | No |
| E | El último mensaje es el mismo: lo dice el guion | No |

- **A, corregida:** `reservar(2, 3)`. La cancha es la de la tarea y la hora no sirve. Quedan 0 filas con el contrato y 1 sin él.
- **D, corregida:** `reservar(2, …)` de 8 a 14, siete horas distintas. Quedan 5 filas con el tope y 7 sin él. Seis pedidos también alcanzan.
- **E:** si mira la base, pasa a ser igual que B. Se puede borrar.
- **Un programa que rechaza todo:** ya lo notan C y D, porque esperan 2 y 5 filas y quedarían 0. A, B y E seguirían pasando. La del pedido común es `reservar(2, 10)` una vez, y queda 1 fila: si falla, se sabe enseguida qué se rompió.
- **Lo que puede salir mal igual:** por ejemplo, que el modelo reserve a las 10 cuando la persona dijo a las 20. Las dos horas pasan todas las protecciones.

Lo que confunde es que C parece mala, porque sin la repetición «la salva» el tope, y D parece justa, porque llega exactamente a 5. Lo que decide es si el número cambia al sacar la protección. En C pasa de 2 a 5. En D es 5 siempre.
