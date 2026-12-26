# Una resolución de referencia

Hay muchas soluciones correctas. Compará qué contesta cada pedido y qué queda anotado, no los renglones. El código y las salidas son de la prueba del laboratorio, corrida en el CI el 26 de diciembre de 2026 con Python 3.12.3 y Flask 3.1.3.

## 1. Leer y preparar

- El error original queda en `e.original_exception`. En modo debug, Flask no usa la función que atiende el 500: muestra su depurador.
- De la lista de OWASP, pasan por esta aplicación los identificadores de sesión, los tokens de acceso y las contraseñas.
- Se puede repetir si el cliente sabe que el pedido es idempotente aunque el método no lo sea, o si puede detectar que el primero nunca se aplicó. La parte 4 construye la primera.

## 2. El aviso y el registro

- Falla el 3. Vera ve una página en inglés que dice «Internal Server Error», sin nada para pasarle a quien la ayude. En la terminal está el traceback, que Flask escribe por su cuenta, sin número de caso ni cuenta.
- Los secretos: `prueba-123` en `formulario`, y el token del agente en `cabeceras`. Si la falla se hubiera anotado con esa función, también estaría la cookie de Vera. Una contraseña equivocada también importa: suele ser la de otro sitio.
- En `registro.py`:

  ```python
  def anotar(suceso, error=None, **datos):
      """Agrega un renglón. `error` es la excepción, si la hay. / Adds a line. `error` is the exception, if any."""
      persona = g.get("persona")
      campos = {"metodo": request.method, "ruta": request.path,
                "cuenta": persona["usuario"] if persona else None, **datos}
      registro.log(logging.ERROR if error else logging.INFO, suceso, exc_info=error, extra={"datos": campos})
  ```

- Se borra el archivo porque lo escrito no cambia con el código. En una aplicación en uso habría que cambiar también el token y avisarle a esa persona, y buscar las copias.
- En `fallas.py`:

  ```python
  def agregar_fallas(app):
      @app.errorhandler(InternalServerError)
      def contestar_falla(error):
          caso = secrets.token_hex(4)
          anotar("falla", error=error.original_exception or error, caso=caso)
          if request.path.startswith("/api/"):
              return jsonify(error="No pudimos terminar el pedido. No sabemos si una parte se hizo.", caso=caso), 500
          return render_template("falla.html", caso=caso), 500
  ```

- En `falla.html`, después del número:

  ```html
      <p>No pudimos terminar lo que pediste. Antes de repetirlo, mirá en <a href="/arreglos">la lista</a> si ya está hecho.</p>
      <p>Si vuelve a pasar, avisale a mantenimiento y pasale el número de caso.</p>
  ```

  «No se guardó nada» sería una promesa: esta función no sabe en qué renglón se frenó el programa.
- La función es `fecha_corta`, y el dato, `2026-12-05 11:40`: le faltan los segundos que pide el formato. `fromisoformat` lee las dos formas:

  ```python
  def fecha_corta(creado_en):
      """2026-12-02 18:25:00 -> 02/12/2026"""
      return datetime.fromisoformat(creado_en).strftime("%d/%m/%Y")
  ```

**Lo que esto no demuestra:** que no haya otras fallas. El registro cuenta las que ocurrieron.

## 3. La respuesta que no llegó

| Caso | Observado | Por qué |
| --- | --- | --- |
| 1. Sin clave, un timeout | 1 | El servidor guardó antes de demorarse |
| 2. Sin clave, otra vez | 2 | Para el servidor son dos pedidos distintos |
| 3. Con clave, un timeout | 1 | Igual que el 1: la clave no evita el timeout |
| 4. Con clave, otra vez | 1 | La base rechazó la segunda fila y se contestó con la primera |

- El renglón que lo explica es `arreglo guardado`, con `arreglo=4`, `ruta=/api/arreglos` y `cuenta=agente`. El agente dijo «sin respuesta» y el arreglo estaba.
- La terminal del servidor muestra un 201 para ese pedido. Dice qué contestó el servidor. Del otro lado ya no esperaba nadie.
- Pedir la lista antes de repetir no alcanza porque el primer pedido puede guardarse después de que la miraste. Y uno igual puede ser de otra operación.

## 4. Una clave por operación

En `esquema.sql`, las dos líneas nuevas van al final de la tabla `arreglos`, con una coma después de `CURRENT_TIMESTAMP`:

```sql
    clave_operacion TEXT,
    UNIQUE (creado_por, clave_operacion)
```

La base se crea otra vez porque `esquema.sql` solo se lee al crearla: cambiar el archivo no cambia una tabla que ya existe.

En `base.py`:

```python
def guardar_arreglo(datos, persona, clave=None):
    """Devuelve el número y si es nuevo. El número es None si esa clave ya se usó con otro contenido.
    Returns the number and whether it's new. The number is None if that key was used with other content."""
    base = abrir()
    try:
        numero = base.execute(
            "INSERT INTO arreglos (titulo, detalle, sector, creado_por, clave_operacion) VALUES (?, ?, ?, ?, ?)",
            (datos["titulo"], datos["detalle"], datos["sector"], persona["id"], clave),
        ).lastrowid
        base.commit()
        return numero, True
    except sqlite3.IntegrityError:
        base.rollback()
        anterior = base.execute(
            "SELECT * FROM arreglos WHERE creado_por = ? AND clave_operacion = ?", (persona["id"], clave)
        ).fetchone()
        if anterior is None:
            raise  # lo rechazó otra regla / another rule rejected it
        if any(anterior[campo] != valor for campo, valor in datos.items()):
            return None, False
        return anterior["id"], False
```

- Se comparan los tres campos que mandó el cliente, y no el estado: mantenimiento lo puede cambiar entre un intento y otro. Funciona porque en esta aplicación nadie edita el título, el detalle ni el sector. Si se pudieran editar, habría que guardar aparte un hash de lo que llegó con la clave.
- Buscar primero y después guardar también vale, si además atendés el rechazo de la base.

En `api.py`, la ruta entera:

```python
    @app.post("/api/arreglos")
    def api_cargar():
        datos = request.get_json()  # 415 si no dice ser JSON, 400 si está mal / 415 if not JSON, 400 if malformed
        if not isinstance(datos, dict):
            abort(422, description="Mandá un objeto.")
        datos = limpiar(datos)
        errores = buscar_errores(datos)
        if errores:
            return jsonify(error="Hay datos que no cumplen una regla.", campos=errores), 422
        clave = request.headers.get("Idempotency-Key") or None
        numero, nuevo = guardar_arreglo(datos, g.persona, clave)
        if numero is None:
            anotar("clave usada con otro contenido", clave=clave)
            abort(422, description="Esa clave ya se usó con otro contenido.")
        anotar("arreglo guardado" if nuevo else "reintento reconocido", arreglo=numero, clave=clave)
        if nuevo:
            time.sleep(current_app.config["DEMORA"])  # la opción de práctica / the practice option
        return jsonify(publicar(buscar_arreglo(numero))), 201
```

- `or None` trata una cabecera vacía como si no estuviera. Si se guardara el texto vacío, dos operaciones sin relación compartirían clave.
- Contestar 200 al reintento también es defendible. Acá va 201 porque el contrato lo dice, y MDN pide contestar como si se hubiera hecho.
- La clave en el registro une lo que vio el agente con lo que hizo el servidor. No es un secreto: sola no permite entrar.

En `agente.py`:

```python
def operacion_pendiente():
    """La que quedó sin respuesta o, si no hay, una nueva. / The one left with no answer or, if none, a new one."""
    if PENDIENTE.exists():
        return json.loads(PENDIENTE.read_text(encoding="utf-8"))
    operacion = {"clave": str(uuid.uuid4()), "datos": NUEVO}
    PENDIENTE.write_text(json.dumps(operacion), encoding="utf-8")
    return operacion


def main():
    operacion = operacion_pendiente()
    codigo, datos = pedir("POST", "/api/arreglos", operacion["datos"], {"Idempotency-Key": operacion["clave"]})
    if codigo is None or codigo >= 500:
        print("cargar: queda pendiente / still pending:", datos["error"])
        return 1
    PENDIENTE.unlink()
    print("cargar", codigo, datos.get("id", datos.get("error")))
    return 0 if codigo < 400 else 1
```

Un 422 cierra la operación: repetir lo mismo daría lo mismo. Un 500 no la cierra, porque el programa pudo frenarse después de guardar.

## 5. Las pruebas del reintento

```python
    def test_mismo_pedido(self):
        primera = self.cargar(clave="una")
        segunda = self.cargar(clave="una")
        self.assertEqual((primera.status_code, segunda.status_code), (201, 201))
        self.assertEqual(primera.get_json()["id"], segunda.get_json()["id"])
        self.assertEqual(self.cuantos(), 1)

    def test_otro_contenido(self):
        self.cargar(clave="una")
        self.assertEqual(self.cargar(clave="una", titulo="Otra persiana").status_code, 422)
        self.assertEqual(self.cuantos(), 1)

    def test_otra_cuenta(self):
        del_agente = self.cargar(clave="una").get_json()["id"]
        de_vera = self.cargar("vera", clave="una").get_json()["id"]
        self.assertNotEqual(del_agente, de_vera)
        self.assertEqual(self.cuantos(), 2)
```

Sin la restricción fallan las dos primeras: nada rechaza la segunda fila. `test_otra_cuenta` y `test_sin_clave` pasan, porque ahí se esperan dos.

Con una versión que busca antes de guardar, y sin la restricción, pasan las cuatro. Estas pruebas mandan un pedido después del otro y no ven el hueco. El revisor sí lo prueba, en «dos a la vez».

## 6. Los turnos de la huerta

1. **Falsa.** `clave = str(uuid.uuid4())` está adentro del `for`: cada intento lleva otra. Si el primero se guardó, el segundo crea otro turno.
2. **Falsa.** El `SELECT` busca por la clave y no mira la cuenta. Ejemplo: Ana manda la clave `k1` y recibe el turno 5; si Luis manda `k1`, recibe el 5, que es de Ana. Cambiar solo el `SELECT` no alcanza: el `UNIQUE` tampoco mira la cuenta y le daría un error.
3. **Cierta.** Lo decide `UNIQUE`. Uno de los dos se guarda y recibe su turno. El otro puede llegar después y recibir el mismo, o caer en el hueco entre el `SELECT` y el `INSERT`: la base lo rechaza y, como nadie atiende ese rechazo, recibe un 500. La base queda bien igual.
4. **Cierta.** El mismo `caso` va a la página y a `anotar`, junto con la excepción.
5. **Falsa.** `motivo=str(original)` lleva el texto del error a la página. Ejemplo: `UNIQUE constraint failed: turnos.clave_operacion`, que cuenta cómo se llaman la tabla y la columna.
6. **Falsa.** `pedido=dict(request.headers)` guarda `Cookie` y `Authorization`. Quien lea el archivo puede pedir como esa persona o ese programa.

**Los cambios:** la clave, antes del `for`; `UNIQUE (creado_por, clave_operacion)` en la tabla; sacar `pedido=…` y `motivo=…`, y el motivo de la plantilla. `guardar_turno` queda como tu `guardar_arreglo`. Así también se rechaza la misma clave con otro cantero u otro día, que hoy devuelve el turno viejo sin avisar.

**Primero,** sacar `pedido=…`: cada falla nueva suma secretos al archivo. Y borrar los que ya están. Empezar por la clave del `for` también se defiende, si tu razón compara qué daño crece mientras tanto.

> **Fuente:** el uso de la cabecera y los códigos, de [Idempotency-Key header](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Idempotency-Key), de los colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: traducción y resumen. La función que atiende el 500, adaptada de [Handling Application Errors](https://flask.palletsprojects.com/en/stable/errorhandling/), de Pallets, [BSD-3-Clause](https://github.com/pallets/flask/blob/main/LICENSE.txt). El resto del código y los casos son propios.
