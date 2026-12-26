# Solución: cuatro claves escapadas

Las salidas de esta página son reales: salen del registro de la prueba automática de este laboratorio, el 26 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3, Git 2.56.1 y Flask 3.1.3. Esa prueba vuelve a correr los programas y compara. No se probó en Windows ni en Mac, y las páginas del taller no se abrieron en un navegador.

Las claves y los números de commit cambian en cada copia. Acá cada clave aparece como `tlr_…`, los demás textos al azar terminan en `…` y cada número de commit se reemplazó por `#######`.

Tus programas no tienen que ser iguales a estos. Importa qué claves dejaron de servir, qué sale en las respuestas y en el registro, y con qué configuración arranca la aplicación.

## 1. Buscar las cuatro

En los archivos de hoy:

```text
apoyo.py:15:CLAVE = re.compile("tlr_[A-Za-z0-9]{32}")  # la forma de una clave del servicio
apoyo.py:16:EJEMPLO = "tlr_CAMBIAR_ESTA_CLAVE"
claves.ejemplo.env:2:AVISOS=tlr_CAMBIAR_ESTA_CLAVE
claves.ejemplo.env:3:TURNOS=tlr_CAMBIAR_ESTA_CLAVE
claves.ejemplo.env:4:REPUESTOS=tlr_CAMBIAR_ESTA_CLAVE
taller/servicios.py:12:AVISOS = "tlr_…"
taller/static/turnos.js:2:const CLAVE = "tlr_…";
```

Son claves las dos últimas. `apoyo.py` tiene la forma de una clave y el texto del ejemplo; `claves.ejemplo.env`, tres veces el mismo relleno.

En la historia:

```text
####### Leer la clave de repuestos de claves.env
A	claves.ejemplo.env
####### Mostrar los horarios libres
A	taller/static/turnos.js
####### Sacar la clave del repositorio
D	respaldo.env
####### Avisar a los clientes
A	taller/servicios.py
####### Sumar la copia de todas las noches
A	respaldo.env
####### Empezar el taller
A	apoyo.py
```

`respaldo.env` se agregó en un commit y se borró en otro, con el mensaje «Sacar la clave del repositorio». `git show` con el número de ese commit muestra la línea que salió, con la clave entera. Los demás commits agregan lo que ya habías visto en los archivos de hoy.

En lo que Git ignora, dos archivos más:

```text
claves.env:1:REPUESTOS=tlr_…
registro/taller.log:1:2027-03-08 10:12:40 pedido al servicio: repuestos tipo=pantalla clave=tlr_…
registro/taller.log:2:2027-03-09 15:31:07 pedido al servicio: repuestos tipo=bateria clave=tlr_…
```

La clave de `repuestos` está en dos lugares. En `claves.env` está bien: es el archivo de configuración, Git lo ignora y lo lee tu cuenta. En `registro/taller.log` no tenía que estar.

`tlr_CAMBIAR_ESTA_CLAVE` no es una clave: el servicio contesta que nunca la emitió. Tampoco tiene la forma de una, porque lleva guiones bajos y es más corta.

**Demuestra** que en esos lugares hay cuatro claves que el servicio acepta. **No demuestra** que no haya otras sin ese prefijo, ni en otra máquina.

## 2. Quién pudo verlas

```text
avisos       vale      permite mandar mensajes a los clientes
respaldo     vale      permite bajar la copia completa de la base
turnos       vale      permite ver los horarios libres
repuestos    vale      permite consultar precios y encargar
```

| Clave | Dónde estaba | Quién pudo verla | Qué puede hacer quien la tenga |
| --- | --- | --- | --- |
| `avisos` | `taller/servicios.py`, en el código de hoy | Las cuatro personas y quien tenga o haya podido leer una copia | Mandar mensajes a los clientes en nombre del taller |
| `respaldo` | `respaldo.env`, borrado en un commit anterior | Los mismos: la historia va en cada copia | Bajar la copia completa de la base |
| `turnos` | `taller/static/turnos.js` | Los mismos, y cualquiera que pueda abrir ese archivo en el sitio | Ver los horarios libres |
| `repuestos` | `registro/taller.log` | Quien pueda leer el registro o los lugares adonde se copie | Consultar precios y encargar |

1. Para `turnos` y `repuestos`. El archivo de `turnos` se le manda al navegador, y `/static/` contesta también a quien no entró con una cuenta. La clave de `repuestos` nunca entró en Git: la pudo ver quien lea el registro, tenga o no acceso al repositorio.
2. `respaldo`. Es la única que no está en los archivos de hoy y la que más permite: abre los datos de todos los clientes. La que más gente pudo ver, `turnos`, es la que menos permite. Dónde estaba y qué permite son dos preguntas distintas, y hacen falta las dos.
3. `registro.info("pedido al servicio: repuestos tipo=%s clave=%s", tipo, clave)`. La había leído de `claves.env`: estaba bien guardada y se escapó por otro lado.

## 3. Un detector chico

Hay secreto en los renglones 1, 3, 5, 7 y 10. El 10 es fácil de pasar por alto: lo que sigue a `Basic` es un usuario y una contraseña escritos en base64, que se lee sin ninguna clave. El 4 y el 8 son textos largos al azar y no son secretos: la huella de un archivo y el número de un commit.

La primera regla:

```python
DEL_SERVICIO = re.compile("tlr_[A-Za-z0-9]{32}")


def sospechosa(renglon):
    """¿Puede haber un secreto en este renglón?"""
    return bool(DEL_SERVICIO.search(renglon))
```

El último renglón de `medir.py` con las muestras vistas:

```text
De más: 0. Se escapan: 4. Secretos: 5 de 10 renglones.
```

Con la segunda regla:

```python
DEL_SERVICIO = re.compile("tlr_[A-Za-z0-9]{32}")
ASIGNADA = re.compile(r"""(clave|llave|token|contraseña)\w*["']?\s*[=:]\s*["']?[^\s"'(]{8,}""", re.IGNORECASE)


def sospechosa(renglon):
    """La forma de una clave del servicio, o algo de 8 caracteres o más al lado de una palabra."""
    return bool(DEL_SERVICIO.search(renglon) or ASIGNADA.search(renglon))
```

```text
 1 bien      CLAVE = "tlr_…"
 2 bien      AVISOS=tlr_CAMBIAR_ESTA_CLAVE
 3 bien      clave_panel = "Zumbido-Lunes-44"
 4 bien      huella = "…"
 5 se escapa clave = "tlr_" + "…"
 6 de más    clave = request.form.get("clave", "")
 7 bien      PAGOS_LLAVE=pg-…
 8 bien      commit …
 9 bien      <input name="clave" type="password" autocomplete="current-password">
10 se escapa Authorization: Basic dGFsbGVyOk1hdGUtQW1hcmdvLTcx
De más: 1. Se escapan: 2. Secretos: 5 de 10 renglones.
```

Baja lo que se escapa de cuatro a dos y suma una falsa alarma: el renglón 6 lee un dato del formulario. Vale la pena si alguien la mira y la descarta. Con las muestras nuevas:

```text
 1 bien        "avisos": "tlr_…",
 2 se escapa # la contraseña del router es girasol 1987
 3 se escapa https://deposito:Tornillo-88@repuestos.invalid/lista
 4 de más    clave = leer_clave("avisos")
 5 bien      sha256 = "…"
 6 bien      self.assertNotRegex(texto, "tlr_[A-Za-z0-9]{32}")
 7 bien      token = "…"
 8 bien      mensaje = "La clave no coincide. Probá de nuevo."
De más: 1. Se escapan: 2. Secretos: 4 de 8 renglones.
```

Se escapan la contraseña que está en una frase y la que va dentro de una dirección. Tu regla puede dar otros números. Si con las vistas acertó todo y con las nuevas no, la habías ajustado a esos diez renglones.

En el repositorio:

```text
apoyo.py:15
apoyo.py:27
taller/__init__.py:13
taller/ingreso.py:75
taller/servicios.py:12
taller/servicios.py:27
taller/static/turnos.js:2
Renglones sospechosos: 7.
```

Marca `avisos` y `turnos`, y de más cinco renglones que nombran o leen una clave sin traerla. No aparecen `respaldo`, que está en la historia, ni `repuestos`, que está en un archivo ignorado: el detector mira solo los archivos que Git sigue hoy.

## 4. Que dejen de servir

1. Que la acepta. Borrarla de un archivo no le avisa nada al servicio.
2. Antes y después de revocar `respaldo`, con la misma clave:

   ```text
   Aceptada: es «respaldo».
   Rechazada, está revocada: es «respaldo».
   ```

3. La de `respaldo` se saca de la historia, con `git show`.
4. Con `avisos` y `repuestos` revocadas, esos dos pedidos fallan hasta que haya claves nuevas. Los horarios ya no andaban: en esta copia el servicio es simulado, y la dirección que pide `turnos.js` no existe.
5. Para `respaldo`: ningún programa de este repositorio la usa. Si la copia nocturna corre en otro lado, habría que darle una, y eso no se puede saber desde acá. Las otras tres se reemplazan. Después queda así:

   ```text
   avisos       revocada  permite mandar mensajes a los clientes
   respaldo     revocada  permite bajar la copia completa de la base
   turnos       revocada  permite ver los horarios libres
   repuestos    revocada  permite consultar precios y encargar
   avisos-2     vale      permite mandar mensajes a los clientes
   turnos-2     vale      permite ver los horarios libres
   repuestos-2  vale      permite consultar precios y encargar
   ```

6. Porque no trae ninguna clave: trae los nombres y un relleno que el servicio nunca emitió. Sirve para saber qué hay que completar.

Mientras `avisos` estuvo revocada y la aplicación no tenía la nueva, los avisos no salían. Es el costo de cortar primero.

## 5. Que no se escapen por el mismo lugar

El recorrido completo y las seis pruebas van dentro de la clase `Secretos`. `respuestas` reemplaza a la que venía:

```python
    def respuestas(self):
        """El nombre y la respuesta de cada pedido del recorrido."""
        yield "ingresar", self.taller.app.test_client().get("/ingresar")
        yield "la lista", self.ana.get("/")
        yield "una reparación", self.ana.get("/reparaciones/1")
        yield "cargar una reparación", self.ana.get("/reparaciones/nueva")
        yield "turnos.js", self.ana.get("/static/turnos.js", buffered=True)
        yield "los horarios", self.ana.get("/turnos")
        yield "un repuesto", self.tomas.get("/repuestos/pantalla")
        yield "una dirección que no existe", self.ana.get("/no-existe")
        self.taller.servicio.revocar("repuestos")
        yield "una clave rechazada", self.tomas.get("/repuestos/pantalla")

    def test_ninguna_respuesta_trae_una_clave(self):
        for nombre, respuesta in self.respuestas():
            with self.subTest(nombre):
                self.assertEqual(len(CLAVE.findall(f"{respuesta.headers}{respuesta.text}")), 0)

    def test_el_registro_no_trae_la_clave(self):
        with self.assertLogs("taller", level="INFO") as hoja:
            self.tomas.get("/repuestos/pantalla")
        anotado = "\n".join(hoja.output)
        self.assertIn("pantalla", anotado)
        self.assertEqual(len(CLAVE.findall(anotado)), 0)

    def test_sin_una_clave_no_arranca(self):
        for nombre in self.taller.claves:
            with self.subTest(nombre):
                with self.assertRaises(RuntimeError):
                    self.taller.arrancar({**self.taller.claves, nombre: ""})

    def test_con_la_clave_del_ejemplo_no_arranca(self):
        for nombre in self.taller.claves:
            with self.subTest(nombre):
                with self.assertRaises(RuntimeError):
                    self.taller.arrancar({**self.taller.claves, nombre: EJEMPLO})

    def test_avisar_usa_la_clave_de_claves_env(self):
        self.assertEqual(self.tomas.post("/reparaciones/1/avisar").status_code, 303)

    def test_los_horarios_pasan_por_el_taller(self):
        respuesta = self.ana.get("/turnos")
        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.json, ["9:00", "11:30", "16:00"])
```

`subTest` sigue con los demás casos aunque uno falle, y dice cuál fue. `{**claves, nombre: ""}` es una copia del diccionario con un solo valor cambiado.

Los renglones que importan de `antes.txt`, sacados con `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"`:

```text
FAIL: test_avisar_usa_la_clave_de_claves_env (test_secretos.Secretos.test_avisar_usa_la_clave_de_claves_env)
AssertionError: 502 != 303
FAIL: test_con_la_clave_del_ejemplo_no_arranca (test_secretos.Secretos.test_con_la_clave_del_ejemplo_no_arranca) [AVISOS]
AssertionError: RuntimeError not raised
FAIL: test_con_la_clave_del_ejemplo_no_arranca (test_secretos.Secretos.test_con_la_clave_del_ejemplo_no_arranca) [TURNOS]
AssertionError: RuntimeError not raised
FAIL: test_con_la_clave_del_ejemplo_no_arranca (test_secretos.Secretos.test_con_la_clave_del_ejemplo_no_arranca) [REPUESTOS]
AssertionError: RuntimeError not raised
FAIL: test_el_registro_no_trae_la_clave (test_secretos.Secretos.test_el_registro_no_trae_la_clave)
AssertionError: 1 != 0
FAIL: test_los_horarios_pasan_por_el_taller (test_secretos.Secretos.test_los_horarios_pasan_por_el_taller)
AssertionError: 404 != 200
FAIL: test_ninguna_respuesta_trae_una_clave (test_secretos.Secretos.test_ninguna_respuesta_trae_una_clave) [turnos.js]
AssertionError: 1 != 0
FAIL: test_sin_una_clave_no_arranca (test_secretos.Secretos.test_sin_una_clave_no_arranca) [AVISOS]
AssertionError: RuntimeError not raised
FAIL: test_sin_una_clave_no_arranca (test_secretos.Secretos.test_sin_una_clave_no_arranca) [TURNOS]
AssertionError: RuntimeError not raised
FAIL: test_sin_una_clave_no_arranca (test_secretos.Secretos.test_sin_una_clave_no_arranca) [REPUESTOS]
AssertionError: RuntimeError not raised
Ran 9 tests
FAILED (failures=10)
```

Fallan las seis pruebas; las dos del arranque cuentan una falla por cada clave. En la del recorrido, el único lugar es `turnos.js`: la clave que está ahí no es una de las del taller temporal, y la prueba la encuentra igual porque busca la forma. La clave escrita en `servicios.py` no sale en ninguna respuesta: a esa la descubre la prueba de avisar, porque el servicio de prueba no la conoce y contesta con un rechazo.

En `taller/claves.py`, después de `NOMBRES`:

```python
EJEMPLO = "tlr_CAMBIAR_ESTA_CLAVE"


def comprobar(claves):
    """Corta el arranque si falta una clave o si quedó la del ejemplo. No muestra ningún valor."""
    malas = [nombre for nombre in NOMBRES if claves.get(nombre, "") in ("", EJEMPLO)]
    if malas:
        raise RuntimeError(f"Revisá claves.env: falta la clave, o es la del ejemplo, en {', '.join(malas)}.")
    return claves
```

En `taller/__init__.py` cambia una línea:

```python
    app.extensions["claves"] = claves.comprobar(claves.leer(app.config["CLAVES"]))
```

En `taller/servicios.py` sale la línea de `AVISOS`, y las funciones quedan así:

```python
def clave(nombre):
    return current_app.extensions["claves"][nombre]


@rutas.post("/reparaciones/<int:numero>/avisar")
def avisar(numero):
    reparacion = buscar(pedir_rol("tecnico"), numero)
    current_app.config["SERVICIO"].pedir(
        clave("AVISOS"), "avisos", f"Reparación {numero}: {reparacion['estado']}")
    return redirect(url_for("reparaciones.ver", numero=numero), 303)


@rutas.get("/turnos")
def turnos():
    pedir_rol("cliente")
    return jsonify(current_app.config["SERVICIO"].pedir(clave("TURNOS"), "turnos"))


@rutas.get("/repuestos/<tipo>")
def repuesto(tipo):
    pedir_rol("tecnico")
    if tipo not in COSTOS:
        abort(404)
    registro.info("pedido al servicio: repuestos tipo=%s", tipo)
    precio = current_app.config["SERVICIO"].pedir(clave("REPUESTOS"), "repuestos", tipo)
    return render_template("repuesto.html", tipo=tipo, precio=precio)
```

`turnos.js` pierde la línea de `CLAVE` y el pedido queda así:

```js
    const respuesta = await fetch("/turnos");
```

`pedir_rol("cliente")` hace falta: sin eso, la clave estaría escondida y cualquiera la seguiría usando a través del taller. Dejar pasar también a los otros roles es otra respuesta válida.

La salida de `despues.txt`, menos el tiempo, que cambia:

```text
.........
----------------------------------------------------------------------
Ran 9 tests

OK
```

Son las seis tuyas y las tres que venían.

## 6. Limpiar y comprobar

Después del commit, `git log` con `-G` todavía encuentra commits en `repo`, también el tuyo, que quitó dos claves:

```text
####### Leer las claves de claves.env y no mostrarlas
####### Mostrar los horarios libres
####### Sacar la clave del repositorio
####### Avisar a los clientes
####### Sumar la copia de todas las noches
```

La clave de `repuestos` no está en ninguno: nunca entró en Git.

`python3 reescribir.py` dice:

```text
Claves reemplazadas en la historia: 3.
Commits: 7. Conservan su número: 1.
```

En `limpio`, el comando no muestra nada. En `copia`, sí:

```text
####### Mostrar los horarios libres
####### Sacar la clave del repositorio
####### Avisar a los clientes
####### Sumar la copia de todas las noches
```

El único que conserva su número es el primero, anterior a la primera clave. El número de un commit sale de su contenido y del commit anterior, así que cambian ese y todos los que siguen.

**Por qué no alcanzaba.** Borrar el archivo deja la versión anterior en `repo` y en `copia`. Reescribir arma una historia limpia y no toca `copia`: ahí siguen las tres claves. Además, la historia de Tomás ya no coincide con la nueva, y si une las dos vuelve a subir lo que se sacó. Solo la parte 4 vale para todas las copias, también para las que nadie sabe que existen.

Con las claves revocadas, reescribir esta historia es optativo. Tiene un costo para los demás y no agrega protección para esas cuatro claves.

| Clave | Dónde estaba | Quién pudo verla | Revocación | Prueba |
| --- | --- | --- | --- | --- |
| `avisos` | Código de hoy | Quien lea el repositorio o una copia | Revocada, y rechazada al probarla. Reemplazada | `test_avisar_usa_la_clave_de_claves_env` |
| `respaldo` | Archivo borrado, en la historia | Los mismos | Revocada, y rechazada al probarla. Sin reemplazo | Ninguna prueba de la aplicación la mira: la evidencia es el rechazo del servicio |
| `turnos` | JavaScript de la página | Los mismos, y cualquiera que abra el archivo en el sitio | Revocada, y rechazada al probarla. Reemplazada | `test_ninguna_respuesta_trae_una_clave` y `test_los_horarios_pasan_por_el_taller` |
| `repuestos` | Registro | Quien lea el registro o sus copias | Revocada, y rechazada al probarla. Reemplazada | `test_el_registro_no_trae_la_clave` |

Las dos pruebas del arranque cuidan a las tres que siguen en uso. El verificador termina con:

```text
Todo bien.
```

**Demuestra** que las cuatro no sirven más y que esos caminos están cerrados. **No demuestra** que nadie las haya usado antes, ni que no haya otro secreto con otra forma.

## 7. Sin ayuda: la sala de títeres

| | Quién pudo verlo | ¿Se puede revocar? | Qué hacer |
| --- | --- | --- | --- |
| A | Cualquiera que abra la página | Sí, y no hace falta | Dejarla: según la documentación, se hizo para eso. Comprobar que no permita nada más |
| B | Las cuatro personas y quien haya podido leer una copia | Sí | **Revocarla primero**, pedir algo con ella y ver el rechazo. Emitir otra solo si algo la usa |
| C | La cuenta del programa y quien administre el servidor | Sí, y no hace falta | Dejarla: está donde tiene que estar |
| D | Los mismos que B | No: una dirección no se cambia | Acá sí se justifica reescribir. Falta que cada persona borre su copia y vuelva a bajar el repositorio |
| E | Cualquiera que haya visto la foto | Sí: es una contraseña | Cambiar la contraseña del wifi. Sacar la foto ayuda y no alcanza |

**Qué primero.** B: se puede usar hoy, y permite devolver pagos. Se comprueba pidiéndole algo al servicio con esa clave: tiene que rechazarla. E va enseguida: la foto está publicada.

**El dictamen.** Puede ser cierto que B y D ya no estén en el repositorio compartido. No se sigue que no haya nada que hacer. La clave de B **sigue valiendo**, y las copias que ya habían bajado las otras personas la tienen. También tienen la planilla de D. Que sea privado achica quién pudo ver B y D, y no cambia nada para E, que está publicada. Y cambiar la clave de A es lo único que no hacía falta: estar a la vista es su función.

**El dato que no puede ser.** Que el detector dio cero. A estaba en `static/pago.js`, un archivo de hoy, y tiene una de las formas que el detector busca: tenía que marcarla. O no corrió sobre ese repositorio, o la regla no anda. No se sabe cuál de las dos. Y aunque hubiera andado, no mira la historia, una foto ni una dirección.

**Reescribir.** Se justifica en D. Para que sirva, hay que coordinar con las cuatro personas, y si el repositorio está en un sitio, averiguar qué guarda ese sitio de los commits viejos.

**Qué no se puede saber:** si alguien usó B en estos tres meses, que se mira en el registro del servicio de cobros; quién vio la foto; si alguien hizo otras copias, y si hay más secretos con formas que nadie buscó.
