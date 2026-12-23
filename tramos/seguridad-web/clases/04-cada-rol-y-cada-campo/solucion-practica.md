# Solución: la matriz completa, celda por celda

Las salidas son reales: salen del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. No se probó en Windows ni en Mac, y ninguna página se abrió en un navegador.

Tus programas no tienen que ser iguales a estos. Importa quién pasa, quién no y qué queda guardado.

## 1. La matriz, antes de mirar el código

1. Decidir igual, y negar. Si ninguna regla coincide, la respuesta es no.
2. Porque alcanza con olvidar una sola función para que alguien entre por ahí.
3. Que no alcanza como única defensa: un campo nuevo, o uno que nadie recordó, queda abierto. Y una lista de campos no reemplaza el permiso sobre el objeto y la operación.

```python
RUTAS = {
    # ruta            sin entrar  cliente  tecnico  coordinacion
    "salud":         (SI,         SI,      SI,      SI),
    "lista":         (NO,         SI,      SI,      SI),
    "ver":           (NO,         SI,      SI,      SI),
    "nueva":         (NO,         SI,      NO,      NO),
    "editar":        (NO,         SI,      SI,      SI),
    "asignar":       (NO,         NO,      NO,      SI),
    "costos":        (NO,         NO,      NO,      SI),
    "perfil":        (NO,         SI,      SI,      SI),
    "editar_perfil": (NO,         SI,      SI,      SI),
}

CAMPOS = {
    # campo        cliente  tecnico  coordinacion
    "titulo":     (SI,      NO,      SI),
    "detalle":    (SI,      NO,      SI),
    "estado":     (NO,      SI,      SI),
    "costo":      (NO,      NO,      SI),
    "tecnico_id": (NO,      NO,      NO),
    "cuenta_id":  (NO,      NO,      NO),
    "nombre":     (SI,      SI,      SI),
    "telefono":   (SI,      SI,      SI),
    "rol":        (NO,      NO,      NO),
}
```

Son 14 «no» en la primera tabla y 14 en la segunda. Dos celdas suelen hacer dudar. `nueva` con coordinación es «no»: «las cargan los clientes», y nadie dijo que también coordinación. `tecnico_id` con coordinación es «no» aunque esa persona sí asigne: la regla dice que se cambia **solo** con la ruta de asignar.

La fila que no alcanza es `editar`: tiene tres «sí», y cada uno vale para campos distintos. Con `editar_perfil` pasa lo mismo, por el rol.

## 2. Qué puede hacer Alma

Según la matriz: 1, pasa y no muestra el botón; 2 y 3, no; 4, no; 5, no; 6, no.

```text
1. La página de la reparación 1 contesta 200. ¿Muestra el botón «Asignar»? no
2. POST /reparaciones/1/asignar con {'tecnico': '3'} contesta 200. En la base, tecnico_id: None -> 3
3. POST /reparaciones/1/editar con {'costo': '1'} contesta 200. En la base, costo: 12000 -> 1
4. GET /costos contesta 403
5. POST /perfil con {'rol': 'coordinacion'} contesta 200. En la base, rol: cliente -> coordinacion
6. GET /costos contesta 200
```

`costos` está bien escrita: pregunta el rol y lo lee de la base. Contesta distinto porque entre un pedido y el otro el rol cambió, y lo cambió Alma. Una comprobación correcta sobre un dato que cualquiera puede escribir no protege nada.

**Demuestra** que esos pedidos se aceptan en esta copia. **No demuestra** que alguien los haya mandado antes.

## 3. Las pruebas, primero en rojo

Van en la clase `Matriz`, debajo del modelo:

```python
    def test_rutas(self):
        for ruta, celdas in RUTAS.items():
            for quien, pasa in zip(QUIENES, celdas):
                with self.subTest(ruta=ruta, quien=quien):
                    if pasa:
                        self.assertLess(codigo(quien, ruta), 400)
                    else:
                        self.assertIn(codigo(quien, ruta), (401, 403))

    def test_campos(self):
        for campo, celdas in CAMPOS.items():
            for rol, puede in zip(ROLES, celdas):
                with self.subTest(campo=campo, rol=rol):
                    self.assertEqual(cambia(rol, campo), puede)
```

`antes.txt` es largo. Estos son los renglones que importan, sacados con `grep -E "^(FAIL|Ran)" antes.txt`, sin el tiempo:

```text
FAIL: test_campos (__main__.Matriz.test_campos) (campo='titulo', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='detalle', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='estado', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='costo', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='costo', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='tecnico_id', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='tecnico_id', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='tecnico_id', rol='coordinacion')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='cuenta_id', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='cuenta_id', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='cuenta_id', rol='coordinacion')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='rol', rol='cliente')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='rol', rol='tecnico')
FAIL: test_campos (__main__.Matriz.test_campos) (campo='rol', rol='coordinacion')
FAIL: test_rutas (__main__.Matriz.test_rutas) (ruta='asignar', quien='cliente')
FAIL: test_rutas (__main__.Matriz.test_rutas) (ruta='asignar', quien='tecnico')
Ran 4 tests
FAILED (failures=16)
```

Son 16 celdas: 2 de rutas y las 14 «no» de los campos. Ninguna celda de campos con «no» se cumplía. En `asignar`, quien no entró no pasa: `la_reparacion` busca la cuenta y corta con `401`. Alcanza para esa celda y no para las otras dos.

**Demuestra** que las pruebas notan las dos fallas. **No demuestra** nada de rutas o campos que no estén en la matriz.

## 4. Las dos causas

```python
TODOS = {"cliente", "tecnico", "coordinacion"}
PUBLICA = "pública"
REGLAS = {
    "salud": PUBLICA,
    "lista": TODOS,
    "ver": TODOS,
    "nueva": {"cliente"},
    "editar": TODOS,
    "asignar": {"coordinacion"},
    "costos": {"coordinacion"},
    "perfil": TODOS,
    "editar_perfil": TODOS,
}


def autorizar():
    """Corre antes de cada pedido, para todas las rutas. Lo que no tiene regla, no pasa."""
    if request.endpoint is None:
        return  # ninguna ruta coincide: Flask contesta 404 o 405
    regla = REGLAS.get(request.endpoint)
    if regla == PUBLICA:
        return
    rol = cuenta_actual()["rol"]
    if regla is None or rol not in regla:
        abort(403)
```

Con esto se arreglan las dos celdas de `asignar` y quedan las 14 de los campos: `Ran 4 tests`, `FAILED (failures=14)`. Al sacar `exigir_rol` no cambia ningún resultado, porque `autorizar` corre antes y ya decidió.

```python
EDITABLES = {
    "reparaciones": {
        "cliente": {"titulo", "detalle"},
        "tecnico": {"estado"},
        "coordinacion": {"titulo", "detalle", "estado", "costo"},
    },
    "cuentas": {
        "cliente": {"nombre", "telefono"},
        "tecnico": {"nombre", "telefono"},
        "coordinacion": {"nombre", "telefono"},
    },
}


def cambios_permitidos(tabla):
    """El formulario que llegó, si todos sus campos son editables para ese rol. Si no, 403."""
    cambios = request.form.to_dict()
    if not set(cambios) <= EDITABLES[tabla].get(cuenta_actual()["rol"], set()):
        abort(403)
    return cambios
```

Entre dos conjuntos, `<=` pregunta si todos los elementos del primero están en el segundo. En las funciones cambia una línea de cada una:

```python
guardar("reparaciones", numero, cambios_permitidos("reparaciones"))
guardar("cuentas", cuenta_actual()["numero"], cambios_permitidos("cuentas"))
```

Acá se rechaza el pedido entero. Ignorar el campo también sirve:

```python
    puede = EDITABLES[tabla].get(cuenta_actual()["rol"], set())
    return {campo: valor for campo, valor in cambios.items() if campo in puede}
```

Con el arreglo, `Ran 4 tests`, `OK`. Y `explorar.py`, rechazando:

```text
1. La página de la reparación 1 contesta 200. ¿Muestra el botón «Asignar»? no
2. POST /reparaciones/1/asignar con {'tecnico': '3'} contesta 403. En la base, tecnico_id: None -> None
3. POST /reparaciones/1/editar con {'costo': '1'} contesta 403. En la base, costo: 12000 -> 12000
4. GET /costos contesta 403
5. POST /perfil con {'rol': 'coordinacion'} contesta 403. En la base, rol: cliente -> cliente
6. GET /costos contesta 403
```

Si elegiste ignorar, los renglones 3 y 5 contestan `400`: sin el campo prohibido no queda ninguno, y `guardar` no acepta un formulario vacío. La base tampoco cambia. Si llega además un campo permitido, contesta `200`.

**Rompelo.** Con `"costo"` entre los campos del cliente falla una sola celda, `campo='costo', rol='cliente'`. La matriz no cambió, y por eso lo nota.

## 5. Lo que todavía no existe, y lo que dejó de valer

```python
    def test_una_ruta_sin_regla_queda_cerrada(self):
        self.taller.app.add_url_rule("/informe", "informe", lambda: "costos del mes")
        for quien, cuenta in QUIENES.items():
            with self.subTest(quien=quien):
                self.assertIn(self.taller.entrar(cuenta).get("/informe").status_code, (401, 403))

    def test_un_rol_retirado_ya_no_pasa(self):
        cora = self.taller.entrar(CORA)
        self.assertEqual(cora.get("/costos").status_code, 200)
        self.taller.cambiar_rol(CORA, None)
        self.assertEqual(cora.get("/costos").status_code, 403)
```

`cora` es un cliente de prueba que guarda su cookie, así que los dos pedidos llevan la misma sesión. El primero tiene que pasar. Sin esa línea, la prueba también saldría bien si Cora nunca hubiera podido.

Se recorre también a quien coordina porque negar por defecto vale para todos los roles. Una comprobación que diga «coordinación puede todo» dejaría pasar la ruta que nadie decidió.

**Si lo que no tiene regla pasa** (`if regla is None or regla == PUBLICA: return`), fallan las cuatro cuentas:

```text
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='sin entrar')
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='cliente')
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='tecnico')
FAIL: test_una_ruta_sin_regla_queda_cerrada (__main__.Permisos.test_una_ruta_sin_regla_queda_cerrada) (quien='coordinacion')
Ran 6 tests
FAILED (failures=4)
```

Si en tu versión se busca la cuenta antes de mirar la regla, fallan tres: quien no entró recibe `401` igual.

**Si el rol sale de la sesión**, falla una:

```text
FAIL: test_un_rol_retirado_ya_no_pasa (__main__.Permisos.test_un_rol_retirado_ya_no_pasa)
AssertionError: 200 != 403
Ran 6 tests
FAILED (failures=1)
```

En los dos casos, `test_rutas` y `test_campos` siguen en verde. La matriz completa no ve ninguna de las dos fallas: una está en una ruta que la matriz no tiene, y la otra aparece solo cuando algo cambia con la sesión abierta.

**El botón.** La plantilla pregunta `session.rol`, que dice el rol del momento en que entró. Probamos pasar a Cora al rol `tecnico`: la página le sigue mostrando el botón, y si lo usa recibe `403`. No abre nada, porque la ruta decide. Conviene arreglarlo igual, para no ofrecer algo que no va a andar: la función `ver` puede pasarle a la plantilla el rol leído de la base.

El verificador, con todo resuelto, termina así:

```text
== Tu matriz.py y tu pruebas.py
bien     si una ruta contesta al revés: tus pruebas avisan en las 36 celdas
bien     si un campo se guarda al revés: tus pruebas avisan en las 27 celdas
bien     si una ruta sin regla queda abierta: tus pruebas avisan
bien     si un rol retirado sigue pasando: tus pruebas avisan
bien     si el permiso sobre el dato se pierde: tus pruebas avisan
Todo coincide.
```

**Demuestra** que esta aplicación cumple esta matriz. **No demuestra** que la matriz sea la que el taller necesita, ni que no haya otras fallas.

## 6. Sin ayuda: el banco de herramientas

Corrimos la aplicación con esos pedidos. Después de la flecha va el código y, en la ficha, el valor antes y después:

```text
A -> 403
B -> 401
C -> 200
D -> 200 {'rol': 'mostrador'} -> {'rol': 'tesoreria'}
E -> 200 {'vence': '2027-01-31'} -> {'vence': '2030-12-31'}
F -> 200
G -> 200
H -> 200 {'multa': 900} -> {'multa': 900}
```

**El dictamen.** Es cierto que todos los pedidos pasan por `autorizar`. También puede ser cierto que las 20 celdas pasen. No se sigue que niegue por defecto: lo que decide eso es qué hace la función cuando no encuentra regla, y esta anota un aviso y deja seguir. B se rechaza por otro motivo: `cuenta_actual` corta a quien no entró. Cualquiera que haya entrado ve lo que debe cada socio.

**Las causas:**

1. **Lo que no tiene regla pasa (C).** Cambiar el `return` por `abort(403)`. Después, decidir quién usa `/informe` y anotarlo. Escribir solo la regla de `/informe` arregla esta ruta y deja abierta la próxima.
2. **La ficha usa una lista de prohibidos (D y E).** Es la misma causa dos veces: en `mostrador` nadie anotó `rol`, y en ningún rol se anotó `vence`. Se cambia por una lista de permitidos: `nombre` y `telefono`. Sumar `rol` y `vence` a los prohibidos cierra estos dos casos y no la próxima columna.
3. **El rol sale de la sesión (F).** `cuenta` ya trae el rol de la base: usar `cuenta["rol"]`.

A y G están bien. H también: no cambia la multa. Contesta «guardado» sin haber guardado, que confunde y no abre nada.

**Por qué las 20 celdas no encontraron nada.** Salen de `REGLAS`, así que recorren las rutas que alguien anotó y esperan lo que la propia tabla dice. No está `/informe`, no se miran campos y todas las sesiones son recién abiertas. Si `REGLAS` tuviera un error, lo esperado lo tendría también.

**Tres pruebas para agregar:** una ruta sin regla, pedida con los tres roles y sin entrar; una por cada campo y rol de la ficha, que mire la base, con una matriz escrita a partir de lo que dice el banco; y una cuenta de tesorería que ve las multas, pierde el rol y las vuelve a pedir con la misma sesión.

**Qué no se puede saber:** si alguien ya usó `/informe` o cambió su rol, quién tendría que ver ese informe, qué hacen por dentro las otras rutas y si `prestar` comprueba algo sobre la herramienta o el socio. Tampoco si hay otra ruta que escriba en la tabla de socios.
