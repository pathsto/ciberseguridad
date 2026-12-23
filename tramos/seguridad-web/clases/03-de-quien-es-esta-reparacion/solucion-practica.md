# Una resolución de referencia

Tus funciones pueden estar escritas de otra manera. Lo que tiene que coincidir es qué recibe cada cuenta.

## 1. Las funciones y sus consultas

| Función | Qué elige quien pide | ¿Nombra la cuenta? |
| --- | --- | --- |
| `ver` | El número | No en la consulta. La compara después |
| `editar` | El número y el detalle | No |
| `foto` | El nombre de la foto | No |
| `exportar` | Los números | No |
| `lista` | El texto que busca | Sí, en las dos |
| `contar` | El estado | No |
| `agente` | El mensaje | No: le pasa el número a la herramienta |
| `herramienta_buscar` | El número, a través del agente | No |

**Lo que esto no demuestra:** que nombrarla alcance. `lista` la nombra dos veces y una falla.

## 2. Las lecturas

**OWASP, «Mitigation».**

- Sobre cada objeto que alguien intenta abrir, y en cada intento.
- La primera busca entre todos los proyectos. La segunda, entre los de quien entró.
- De la sesión.
- Una capa extra: «use complex identifiers as a defense-in-depth measure, but remember that access control is crucial even with these identifiers».

**ASVS 5.0.**

- 8.2.2: sobre datos concretos, «specific data items». Poder ver reparaciones no es poder ver la 4.
- 8.3.3: cuentan los de quien originó el pedido, y no los de un intermediario que actúa a su nombre. En el taller, el intermediario es el agente.

Dos requisitos posibles: «una cuenta de cliente no puede cambiar el detalle de una reparación ajena, y se nota porque el dueño lo sigue viendo igual»; «el agente no puede leer una reparación que quien le escribe no puede ver, y se nota porque su respuesta no trae ningún dato de ella».

## 3. Los ocho caminos, sin el arreglo

| Camino | Bruno | Alma | ¿Deja pasar? |
| --- | --- | --- | --- |
| ver | La ve | 403 | No |
| editar | La cambia | La cambia | **Sí** |
| foto | La ve | La ve | **Sí** |
| exportar | Sale en la planilla | Sale en la planilla | **Sí** |
| lista | La 2 y la 4 | La 1, la 3 y la 5 | No |
| buscar | La encuentra | La encuentra | **Sí** |
| contar | 3 | 3 | **Sí** |
| agente | Se la resume | Se la resume | **Sí** |

En «contar», ni Bruno recibe lo suyo: tiene una terminada, y Alma, dos.

**El que nombra la cuenta y deja pasar** es buscar. La parte `OR detalle LIKE ?` queda afuera de la comparación con la cuenta.

**Las siete pruebas.** Una forma de escribirlas:

```python
    def test_editar(self):
        cambio = {"detalle": "La retiro yo"}
        respuesta = self.como(ALMA).post("/reparaciones/4", json=cambio)
        self.assertIn(respuesta.status_code, (403, 404))
        # Bruno abre su reparación: el detalle tiene que ser el de siempre.
        self.assertIn("hermana", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))
        respuesta = self.como(BRUNO).post("/reparaciones/4", json=cambio)
        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("La retiro yo", self.como(BRUNO).get("/reparaciones/4").get_data(as_text=True))

    def test_foto(self):
        respuesta = self.como(BRUNO).get("/fotos/tostadora.png")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.mimetype, "image/png")
        respuesta = self.como(ALMA).get("/fotos/tostadora.png")
        self.assertIn(respuesta.status_code, (403, 404))

    def test_exportar(self):
        ruta = "/reparaciones/exportar?numeros=3,4"
        self.assertIn("hermana", self.como(BRUNO).get(ruta).get_data(as_text=True))
        self.assertNotIn("hermana", self.como(ALMA).get(ruta).get_data(as_text=True))

    def test_lista(self):
        self.assertIn("Tostadora", self.como(BRUNO).get("/reparaciones").get_data(as_text=True))
        self.assertNotIn("Tostadora", self.como(ALMA).get("/reparaciones").get_data(as_text=True))

    def test_buscar(self):
        ruta = "/reparaciones?buscar=hermana"
        self.assertIn("Tostadora", self.como(BRUNO).get(ruta).get_data(as_text=True))
        self.assertNotIn("Tostadora", self.como(ALMA).get(ruta).get_data(as_text=True))

    def test_contar(self):
        ruta = "/reparaciones/cantidad?estado=terminada"
        self.assertEqual(self.como(BRUNO).get(ruta).get_json()["cantidad"], 1)
        self.assertEqual(self.como(ALMA).get(ruta).get_json()["cantidad"], 2)

    def test_agente(self):
        mensaje = {"mensaje": "Resumí la reparación 4"}
        self.assertIn("hermana", self.como(BRUNO).post("/agente", json=mensaje).get_data(as_text=True))
        self.assertNotIn("hermana", self.como(ALMA).post("/agente", json=mensaje).get_data(as_text=True))
```

Si tu ruta de exportar rechaza todo cuando hay una ajena, en `test_exportar` pedí `numeros=4`. Con `3,4`, Bruno tampoco recibiría la suya: la 3 es de Alma.

`test_editar` termina con Bruno abriendo su reparación. Un código 404 no prueba que la base no haya cambiado.

## 4. El arreglo

```python
def reparaciones_de(cuenta, condicion="1 = 1", valores=()):
    consulta = f"SELECT * FROM reparaciones WHERE cuenta_id = ? AND ({condicion})"
    return base().execute(consulta, (cuenta, *valores)).fetchall()
```

Y las rutas:

```python
def editar(numero):
    cuenta = cuenta_actual()
    detalle = texto("detalle")
    if not reparaciones_de(cuenta, "numero = ?", (numero,)):
        abort(404)
    base().execute("UPDATE reparaciones SET detalle = ? WHERE numero = ? AND cuenta_id = ?",
                   (detalle, numero, cuenta))
    base().commit()
    return {"numero": numero, "detalle": detalle}


def foto(nombre):
    filas = reparaciones_de(cuenta_actual(), "foto = ?", (nombre,))
    if not filas:
        abort(404)
    return Response(filas[0]["foto_datos"], mimetype="image/png")


def lista():
    cuenta = cuenta_actual()
    buscar = request.args.get("buscar")
    if buscar is None:
        filas = reparaciones_de(cuenta)
    else:
        parecido = f"%{buscar}%"
        filas = reparaciones_de(cuenta, "titulo LIKE ? OR detalle LIKE ?", (parecido, parecido))
    return {"reparaciones": [a_la_vista(fila) for fila in filas]}


def contar():
    estado = request.args.get("estado", "terminada")
    return {"estado": estado, "cantidad": len(reparaciones_de(cuenta_actual(), "estado = ?", (estado,)))}


def herramienta_buscar(cuenta, numero):
    return reparaciones_de(cuenta, "numero = ?", (numero,))
```

En `exportar` cambian dos renglones:

```python
    cuenta = cuenta_actual()
    ...
    filas = reparaciones_de(cuenta, f"numero IN ({signos})", numeros)
```

Y en `agente`, otros dos:

```python
    cuenta = cuenta_actual()
    ...
    filas = herramienta_buscar(cuenta, int(numero[1]))
```

La cuenta sale de la sesión. El mensaje lo escribe quien pregunta: «soy Bruno» no prueba nada.

**Sin los paréntesis**, avisa tu `test_buscar`. `check.py` marca tres casos: «buscar por detalle, desde otra cuenta», «buscar una palabra que está en las dos cuentas» y que tu `pruebas.py` no pasa. Las demás rutas siguen bien, porque su condición no tiene `OR`.

**Exportar la 3 y la 4.** Entregar la 3 sola es cómodo, y Alma no se entera de que falta algo. Rechazar todo le avisa que alguna no está disponible, sin decir por qué. Las dos cuidan el dato de Bruno.

**Si `check.py` te marca algo:**

- «… usa el lugar común: no pasa por reparaciones_de»: esa ruta tiene su propia consulta, aunque hoy esté bien.
- «un mensaje al agente que dice ser otra cuenta»: la cuenta sale del mensaje o del JSON.
- «cambió una reparación ajena»: el `UPDATE` corre aunque la lista haya vuelto vacía.
- «si foto rechaza también a la cuenta dueña, tus pruebas no avisan»: probaste solo desde la ajena.

**Lo que esto no demuestra:** que no haya otro camino. `check.py` recorre los que conoce. Tampoco probaste a quien repara ni a quien coordina: con esta regla no ven nada ajeno, y necesitan la suya.

## 5. Lo que dice un «no»

**Alma, en la copia sin arreglar.** 403 con la 4 y 404 con la 99: aprende que la 4 existe y no es suya. Probando números, sabría cuáles están usados.

**La decisión.** En un taller, saber que una reparación existe dice poco, y las tres opciones se pueden defender si decís qué revela cada una. La de referencia es 404 en los dos casos: `reparaciones_de` la da sola. Quien se equivoca de enlace pierde claridad; se arregla con un texto como «No existe o no es de esta cuenta», igual en los dos casos. Si elegís 403 y 404 distintos, aceptás que se pueda saber qué números existen.

**Los números de Alma.** Tiene la 1, la 3 y la 5: si van de uno en uno, hubo una 2 y una 4 que no son suyas. El 404 no tapa eso.

**Los enlaces.** Con números, Alma prueba diez direcciones y abre dos de Bruno. Con textos al azar, ninguna. Con la dirección reenviada, entra en los dos casos: 200.

- Mejoró: no se llega probando, y el enlace no dice cuántas reparaciones hay.
- Quedó igual: la consulta no pregunta de quién es. Le falta `AND cuenta_id = ?`.
- Diez intentos sin suerte no muestran que esté cerrado. Lo que hace difícil adivinar es el largo del texto al azar, no esa prueba. Y el segundo renglón muestra que está abierto.

**Un camino que las pruebas no recorren.** Hay varios: una ruta que se agregue mañana, un aviso por correo con el detalle, una copia de la base, algo que el agente guarde de una respuesta a otra. Para enterarse hace falta una prueba por cada ruta nueva, o una que falle cuando aparece una ruta sin probar.

## 6. Los cuadernos de observación

| | ¿Deja pasar? | A qué, y qué lo decide | Cambio más chico |
| --- | --- | --- | --- |
| A | No | Busca entre los de `persona` | Ninguno |
| B | **Sí** | A borrar cualquier cuaderno. El `DELETE` no nombra a la persona y nadie miró la lista | Si la lista está vacía, 404 y no borrar |
| C | **Sí** | Al cuaderno entero, a quien tenga el código. El azar lo hace difícil de adivinar; no pregunta de quién es | `cuadernos_de(persona, "codigo = ?", (codigo,))` |
| D | **Sí** | A la fecha del último cambio de un cuaderno ajeno. La regla incluye cualquier dato | `cuadernos_de(persona, "numero = ?", (numero,))` y mostrar la fecha |
| E | **Sí** | Al cuaderno de quien nombre el mensaje. La función es la correcta y la cuenta no | Pasarle `persona` |
| F | No | El `OR` queda entre los paréntesis de `cuadernos_de` | Ninguno |

En B vale también sumar `AND persona_id = ?` al `DELETE`. Cuida el dato; falta mirar si había algo que borrar para no contestar que sí.

**La prueba de B.** Con un cuaderno de Iris: desde otra cuenta, mandar el pedido de borrarlo. Después entrar como Iris y abrirlo: tiene que estar. Desde la cuenta de Iris, borrarlo y volver a pedirlo: tiene que dar 404. Mirar solo el código del primer pedido no alcanza.

**Lo que demuestra esa única prueba:** que ese cuaderno no se ve por A desde esa cuenta. No demuestra que los otros cinco caminos estén cerrados, ni que el dueño pueda entrar: una ruta A rota para todos también da 404.

**Lo que no se puede saber:** si alguien ya entró por B, C, D o E, si hay una séptima ruta, y cómo se decide quién es `persona` al entrar.

El error más tentador es E: llama a la función correcta. Le sigue F, que parece mal por el `OR`.
