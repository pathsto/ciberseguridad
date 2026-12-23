# Solución: cuatro envíos que la pantalla no ofrece

Las salidas de las partes 2 a 5 son reales: salen del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara. No se probó en Windows ni en Mac, y el formulario no se abrió en un navegador: lo que se dice de él sale de la documentación de MDN.

Tus programas no tienen que ser iguales a estos. Importa qué entra, qué no entra y qué queda guardado.

## 1. Qué promete la pantalla

1. La sintaxis, que tenga la forma esperada, y la semántica, que tenga sentido para la operación. `2019-01-05` es una fecha y no sirve para traer un teléfono.
2. Se rechazan nombres legítimos y la consulta a la base no queda más segura.
3. En `response.data`, que son bytes, o en `response.text`. Los datos van en `data`, en un diccionario.

| Campo | Qué límite le pone la página | ¿Lo repite `crear`? |
| --- | --- | --- |
| `tipo` | Tres opciones, y obligatorio | No |
| `titulo` | Obligatorio, hasta 80 caracteres | No |
| `apellido` | Obligatorio, hasta 60 caracteres | No |
| `fecha` | Obligatoria, entre hoy y 90 días después | No |
| `costo` | Está oculto. `costo.js` le pone el del tipo elegido | No: guarda el que llega |

La tabla `reparaciones` tampoco lo frena: esas cinco columnas aceptan cualquier cosa, también que falten.

## 2. Mandar lo que la pantalla no permite

El diccionario de `explorar.py`:

```python
ENVIOS = {
    "válido": VALIDO,
    "tipo": {**VALIDO, "tipo": "television"},
    "costo": {**VALIDO, "costo": "1"},
    "fecha": {**VALIDO, "fecha": "2027-03-09"},
    "sin título": {campo: valor for campo, valor in VALIDO.items() if campo != "titulo"},
}
```

```text
válido: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 30000}
tipo: respuesta 303
   guardado: {'tipo': 'television', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 30000}
costo: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 1}
fecha: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': 'No carga', 'apellido': 'Rivas', 'fecha': '2027-03-09', 'costo': 30000}
sin título: respuesta 303
   guardado: {'tipo': 'bateria', 'titulo': None, 'apellido': 'Rivas', 'fecha': '2027-03-15', 'costo': 30000}
```

Los cinco contestan lo mismo. El 303 manda al navegador a la página de la reparación recién cargada: para la aplicación, todo salió bien.

En `titulo` quedó `None`, que en la base es `NULL`: no hay valor. `datos.get("titulo")` no falla cuando el campo no llegó, devuelve `None`, y la tabla lo acepta. Con `datos["titulo"]`, Flask habría contestado 400 en ese caso, pero un título vacío seguiría entrando.

La página del taller mostraría las cuatro como cualquier otra. Es probable que alguien se dé cuenta tarde: al buscar el televisor, al cobrar 1 o al ver una entrega para ayer.

**Demuestra** que esos cuatro envíos se guardan. **No demuestra** que alguien los haya mandado antes: habría que mirar los datos reales.

## 3. Las pruebas, primero en rojo

Van adentro de la clase `Crear`, debajo del control:

```python
    def test_un_tipo_fuera_de_la_lista_no_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones", data={**VALIDO, "tipo": "television"})
        self.assertEqual(self.nuevas(), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_el_costo_lo_calcula_el_servidor(self):
        self.cliente.post("/reparaciones", data={**VALIDO, "costo": "1"})
        self.assertEqual([fila["costo"] for fila in self.nuevas()], [30000])

    def test_una_fecha_pasada_no_se_guarda(self):
        respuesta = self.cliente.post("/reparaciones", data={**VALIDO, "fecha": "2027-03-09"})
        self.assertEqual(self.nuevas(), [])
        self.assertEqual(respuesta.status_code, 400)

    def test_una_reparacion_sin_titulo_no_se_guarda(self):
        sin_titulo = {campo: valor for campo, valor in VALIDO.items() if campo != "titulo"}
        respuesta = self.cliente.post("/reparaciones", data=sin_titulo)
        self.assertEqual(self.nuevas(), [])
        self.assertEqual(respuesta.status_code, 400)
```

Si elegiste rechazar el costo cambiado, tu segunda prueba se parece a las otras tres.

`antes.txt` es largo, porque trae cada comparación. Estos son los renglones que importan, sacados con `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)" antes.txt` y sin el tiempo:

```text
FAIL: test_el_costo_lo_calcula_el_servidor (test_crear.Crear.test_el_costo_lo_calcula_el_servidor)
AssertionError: Lists differ: [1] != [30000]
FAIL: test_un_tipo_fuera_de_la_lista_no_se_guarda (test_crear.Crear.test_un_tipo_fuera_de_la_lista_no_se_guarda)
AssertionError: Lists differ: [{'id': 3, 'cliente_id': 1, 'tecnico_id': [127 chars]da'}] != []
FAIL: test_una_fecha_pasada_no_se_guarda (test_crear.Crear.test_una_fecha_pasada_no_se_guarda)
AssertionError: Lists differ: [{'id': 3, 'cliente_id': 1, 'tecnico_id': [124 chars]da'}] != []
FAIL: test_una_reparacion_sin_titulo_no_se_guarda (test_crear.Crear.test_una_reparacion_sin_titulo_no_se_guarda)
AssertionError: Lists differ: [{'id': 3, 'cliente_id': 1, 'tecnico_id': [118 chars]da'}] != []
Ran 7 tests
FAILED (failures=4)
```

Se corren siete: tus cuatro, el control y las dos del modelo. Fallan cuatro, y pasan el control y el modelo. Las cuatro se cortan en la línea que mira la base, y por eso no llegan a comparar el código. Es el motivo que se esperaba: había una fila donde no tenía que haber ninguna, o un costo de 1.

**Demuestra** que las pruebas notan la falla. **No demuestra** todavía que pasen con un arreglo.

## 4. El arreglo, en el servidor

En `taller/reparaciones.py`, el `import` de arriba:

```python
from datetime import date, timedelta
```

Y al final, en lugar de `crear`:

```python
def revisar(datos, hoy):
    """Los valores comprobados y ningún error, o ningún valor y la lista de errores."""
    errores = []
    tipo = datos.get("tipo", "")
    if tipo not in COSTOS:
        errores.append("Elegí un tipo de la lista.")
    titulo = datos.get("titulo", "").strip()
    if not 1 <= len(titulo) <= 80:
        errores.append("El título lleva entre 1 y 80 caracteres.")
    apellido = datos.get("apellido", "").strip()
    if not 1 <= len(apellido) <= 60:
        errores.append("El apellido lleva entre 1 y 60 caracteres.")
    try:
        fecha = date.fromisoformat(datos.get("fecha", ""))
    except ValueError:
        errores.append("Escribí una fecha que exista.")
    else:
        if not hoy <= fecha <= hoy + timedelta(days=90):
            errores.append("La fecha va desde hoy hasta 90 días después.")
    if errores:
        return None, errores
    return {"tipo": tipo, "titulo": titulo, "apellido": apellido,
            "fecha": fecha.isoformat(), "costo": COSTOS[tipo]}, []


@rutas.post("/reparaciones")
def crear():
    cuenta = pedir_rol("cliente")
    valores, errores = revisar(request.form, current_app.config["HOY"]())
    if errores:
        return formulario(request.form, errores), 400
    con = abierta()
    cursor = con.execute(
        "INSERT INTO reparaciones (cliente_id, tipo, titulo, apellido, fecha, costo)"
        " VALUES (?, ?, ?, ?, ?, ?)",
        (cuenta["id"], valores["tipo"], valores["titulo"], valores["apellido"],
         valores["fecha"], valores["costo"]))
    con.commit()
    return redirect(url_for("reparaciones.ver", numero=cursor.lastrowid), 303)
```

`request.form` se usa en dos lugares: para comprobar y para devolverle a la persona lo que escribió. A la base solo llegan `valores`. El costo sale de `COSTOS[tipo]`, y si vino uno en el envío no se mira.

Si elegiste rechazar, sumá esto antes de `if errores:`. Lo que llega es un texto, y por eso se compara con `str(...)`:

```python
    if tipo in COSTOS and "costo" in datos and datos["costo"] != str(COSTOS[tipo]):
        errores.append("El costo cambió: revisalo y volvé a cargar.")
```

Si la página no corre `costo.js`, el campo oculto llega con 45000 y esta versión rechaza los otros tipos. Sacar el campo lo evita.

Con el arreglo, las mismas siete pruebas pasan. Estas son las que se suman, también dentro de `Crear`:

```python
    def test_los_textos_legitimos_se_guardan_igual(self):
        for cambio in ({"apellido": "D'Angelo"}, {"apellido": "Núñez"},
                       {"titulo": "No carga 🔋"}):
            with self.subTest(cambio):
                self.cliente.post("/reparaciones", data={**VALIDO, **cambio})
                guardada = self.taller.reparaciones()[-1]
                self.assertEqual({campo: guardada[campo] for campo in cambio}, cambio)

    def test_los_bordes(self):
        casos = [({"fecha": "2027-03-10"}, 303), ({"fecha": "2027-06-08"}, 303),
                 ({"fecha": "2027-06-09"}, 400), ({"titulo": "t" * 80}, 303),
                 ({"titulo": "t" * 81}, 400)]
        for cambio, codigo in casos:
            with self.subTest(cambio):
                antes = len(self.taller.reparaciones())
                respuesta = self.cliente.post("/reparaciones", data={**VALIDO, **cambio})
                self.assertEqual(respuesta.status_code, codigo)
                guardadas = len(self.taller.reparaciones()) - antes
                self.assertEqual(guardadas, 1 if codigo == 303 else 0)
```

`subTest` marca cada vuelta del bucle como un caso: si uno falla, dice cuál y sigue con los demás. También está bien escribir una prueba por caso.

La salida de `despues.txt`, menos el tiempo, que cambia:

```text
.........
----------------------------------------------------------------------
Ran 9 tests

OK
```

**Rompelo.** Sacamos la comprobación de la lista de tipos y dejamos `COSTOS.get(tipo)` en lugar de `COSTOS[tipo]`. Falla una sola:

```text
FAIL: test_un_tipo_fuera_de_la_lista_no_se_guarda (test_crear.Crear.test_un_tipo_fuera_de_la_lista_no_se_guarda)
```

Si solo borrás las dos líneas del `if`, `COSTOS[tipo]` se corta con `KeyError` y la prueba dice `ERROR`. También se nota, pero por otro motivo: no se guardó un tipo inventado, se rompió la aplicación.

El verificador, desde «Tus pruebas»:

```text
== Tus pruebas
bien  con tu aplicación pasan las 9
bien  si la aplicación guarda un tipo fuera de la lista, falla al menos una
bien  si la aplicación guarda el costo que llega, falla al menos una
bien  si la aplicación guarda una fecha pasada, falla al menos una
bien  si la aplicación guarda sin título, falla al menos una
bien  si la aplicación rechaza un apóstrofo, falla al menos una
bien  si la aplicación rechaza una tilde, falla al menos una
bien  si la aplicación rechaza un emoji, falla al menos una
Todo bien.
```

**Demuestra** que estas reglas se cumplen en la ruta que carga reparaciones, con los casos probados. **No demuestra** nada de otras rutas, ni que las reglas sean las que el taller necesita.

## 5. Un dato correcto, mal usado

```text
1. El apellido, pegado en la consulta:
   error: near "Ávila": syntax error
2. El apellido, como parámetro:
   [('Cambiar <b>vidrio</b>',)]
3. El título, pegado en la página:
   <h1>Cambiar <b>vidrio</b></h1>
4. El título, escapado como lo hace la plantilla:
   <h1>Cambiar &lt;b&gt;vidrio&lt;/b&gt;</h1>
```

`crear` guarda `D'Ávila` porque su `INSERT` usa `?` y pasa los valores aparte. La validación no tuvo nada que ver: dejó pasar el apellido, que era lo correcto.

Una respuesta posible: «Deja afuera a D'Ávila, a O'Connor y a quien escriba “pantalla < 5 pulgadas”. No cubre los demás textos que pueden cambiar una orden, ni los datos que ya están guardados. Los parámetros van en cada consulta y el escape va en cada página, que es donde se sabe cómo se va a leer el dato».

## 6. Sin ayuda: el alquiler de bicicletas

Corrimos las dos funciones con esos datos:

```text
A -> 18000
B -> ['plan']
C -> -18000
D -> -12000
E -> 18000
F -> 12000
```

| | Qué pasa |
| --- | --- |
| A | Se guarda bien: 3000 × 2 bicicletas × 3 días |
| B | Se rechaza por el plan |
| C | Se guarda con un total **negativo**: `-2` es un número y no es mayor que 4 |
| D | Se guarda con un total **negativo**: devuelve antes de retirar. Cada fecha, sola, es válida |
| E | Se guarda con 18000. El `total` que llegó no se usa |
| F | Se guarda con 12000, que parece normal: dos errores que se compensan |

**El dictamen.** Es cierto que el total lo calcula el servidor, y por eso E no logra nada. También es cierto que cada campo pasa por alguna comprobación. No se sigue que nadie pueda pagar de menos. Una cuenta hecha en el servidor con datos mal comprobados da un resultado malo: C, D y F entran.

**Las reglas que faltan.** La cantidad, entre 1 y 4. Y una regla que mira dos campos juntos: `hasta` no puede ser anterior a `desde`.

```python
if not 1 <= cantidad <= 4:
    errores.append("cantidad")
if desde < hoy or hasta < desde:
    errores.append("fechas")
```

La segunda también cubre `hasta < hoy`: si `desde` no es pasada y `hasta` no es anterior, `hasta` tampoco es pasada. Pedir solo un total mayor que cero frena C y D y deja pasar F. Mira el resultado de la cuenta, no los datos con los que se hizo.

**Qué dice esa prueba.** Que un envío que contesta 403 no se guarda. 403 quiere decir que el servidor entendió el pedido y no lo autoriza; por ejemplo, porque la prueba no entró con una cuenta. Como pasaba igual antes de `revisar`, no nota si la regla está o no. Le faltan tres cosas: que el pedido llegue hasta `revisar`, un control que mande A y espere que se guarde, y comparar el código con el del rechazo por validación. Después hay que verla fallar sin la regla.

**Qué no se puede saber:** si hay otra ruta que guarda alquileres, si ya hay alguno guardado con un total negativo, por qué contesta 403 y cuántos días se puede alquilar como máximo, porque nadie escribió esa regla.
