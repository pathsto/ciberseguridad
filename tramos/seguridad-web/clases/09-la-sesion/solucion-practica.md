# Solución: que el servidor pueda cortar la sesión

Las salidas de las partes 1 a 6 son reales: salen del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara. No se probó en Windows ni en Mac, y nada se abrió en un navegador: lo que un navegador hace con cada atributo sale de la documentación de MDN.

Tus programas no tienen que ser iguales a estos. Importa quién entra en cada momento.

## 1. Una copia de la cookie firmada

1. Puede leer lo que lleva. No puede cambiarlo sin la clave con la que se firma.
2. En el servidor. Borrar la cookie del navegador también se hace, y no alcanza.
3. No limita a quien ya la tiene y la usa seguido: con cada pedido la mantiene abierta.

`ver_cookie.py`:

```text
nombre: sesion
datos: eyJjdWVudGFfaWQiOjF9
momento y firma: 6 y 27 caracteres
contenido: {'cuenta_id': 1}
con los datos cambiados, ¿entra? no
```

La clave no aparece en ningún lado. La primera parte de la cookie es texto en base64, que es una forma de escribir y no un cifrado. La firma hizo su trabajo: cambiar los datos no sirvió.

`firmada.txt`:

```text
sesión: sesion_firmada
momento                         copia     navegador de Ana
copiada antes de entrar         no entra  entra
recién entró                    entra     entra
31 minutos sin uso              entra     entra
8 horas y 1 minuto, con uso     entra     entra
salió                           entra     no entra
cambió la clave                 entra     entra
cambió la clave en el teléfono  entra     entra
salió en el teléfono            entra     entra
```

Al salir, la respuesta le dijo al navegador de Ana que borrara su cookie, y la borró. La copia no recibió esa respuesta. Sigue teniendo una cookie completa, con una firma correcta, y el servidor no guardó ningún dato que diga que esa sesión terminó.

**Demuestra** que esa copia entra después de la salida y del cambio de contraseña. **No demuestra** que sirva para siempre: Flask rechaza las firmas de más de 31 días, si no se cambia su configuración.

## 2. La tabla, como viene

El navegador guarda un identificador al azar. La base guarda su huella SHA-256, de qué cuenta es y dos horas: cuándo se creó y cuándo se usó por última vez.

`tabla.txt`:

```text
sesión: sesion_tabla
momento                         copia     navegador de Ana
copiada antes de entrar         entra     entra
recién entró                    entra     entra
31 minutos sin uso              entra     entra
8 horas y 1 minuto, con uso     entra     entra
salió                           entra     no entra
cambió la clave                 entra     entra
cambió la clave en el teléfono  entra     entra
salió en el teléfono            entra     entra
```

Cambió una sola fila, y para peor. Con la cookie firmada, lo que recuerda la sesión viaja adentro: la copia de antes decía «quería ver la reparación 1» y no se enteró de que Ana entró. Con la tabla, la copia y Ana presentan el mismo identificador. Cuando `entrar` le puso la cuenta de Ana a esa fila, se la puso también a la copia.

La tabla no arregla nada por estar. Le da al servidor algo que puede borrar, y todavía nadie lo borra.

## 3. Un identificador nuevo al entrar

Según OWASP, el identificador anterior se destruye y se ignora. La prueba:

```python
    def test_al_entrar_la_cookie_de_antes_deja_de_servir(self):
        ana = self.taller.navegador()
        ana.pedir("GET", "/")
        copia = ana.copiar()
        ana.ingresar("ana")
        self.assertTrue(ana.adentro())
        self.assertFalse(copia.adentro())
```

Antes del arreglo. Son los renglones que importan de `antes.txt`, sacados con `grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"` y sin el tiempo:

```text
FAIL: test_al_entrar_la_cookie_de_antes_deja_de_servir (test_sesion.Sesion.test_al_entrar_la_cookie_de_antes_deja_de_servir)
AssertionError: True is not false
Ran 3 tests
FAILED (failures=1)
```

`True is not false` viene de la última línea: la copia entró. El arreglo, en `sesion_tabla.py`:

```python
def entrar(cuenta_id):
    """La contraseña estaba bien. g.sesion es la sesión que ya tenía este navegador, o None."""
    if g.sesion is not None:
        abierta().execute("DELETE FROM sesiones WHERE huella = ?", (g.sesion["huella"],))
    crear(cuenta_id)
```

El `commit` lo hace `crear`, así que las dos cosas se guardan juntas. También sirve conservar la fila y cambiarle la huella por la de un identificador nuevo, si además ponés en `creada` la hora del ingreso. Si no, las 8 horas se cuentan desde la visita sin cuenta.

## 4. Dos vencimientos, sin esperar

```python
    def test_vence_si_pasan_mas_de_treinta_minutos_sin_uso(self):
        ana = self.taller.navegador("ana")
        self.taller.reloj.adelantar(29 * MINUTO)
        self.assertTrue(ana.adentro())
        self.taller.reloj.adelantar(31 * MINUTO)
        self.assertFalse(ana.adentro())

    def test_vence_a_las_ocho_horas_aunque_se_use(self):
        ana = self.taller.navegador("ana")
        for _ in range(23):
            self.taller.reloj.adelantar(20 * MINUTO)
            self.assertTrue(ana.adentro())
        self.taller.reloj.adelantar(21 * MINUTO)
        self.assertFalse(ana.adentro())

    def test_despues_de_vencer_se_puede_volver_a_entrar(self):
        ana = self.taller.navegador("ana")
        self.taller.reloj.adelantar(9 * HORA)
        ana.ingresar("ana")
        self.assertTrue(ana.adentro())
```

```text
FAIL: test_vence_a_las_ocho_horas_aunque_se_use (test_sesion.Sesion.test_vence_a_las_ocho_horas_aunque_se_use)
AssertionError: True is not false
FAIL: test_vence_si_pasan_mas_de_treinta_minutos_sin_uso (test_sesion.Sesion.test_vence_si_pasan_mas_de_treinta_minutos_sin_uso)
AssertionError: True is not false
Ran 6 tests
FAILED (failures=2)
```

La tercera pasa desde el principio: cuida que el arreglo no rompa nada.

Adelantar 9 horas de golpe no separa los dos vencimientos. Cualquiera de los dos alcanza para cerrar, así que la prueba pasaría aunque faltara uno. Para mirar el total hay que mantener la sesión en uso; para mirar la falta de uso, hay que quedarse lejos de las 8 horas.

En `leer` cambia solo la consulta:

```python
    fila = con.execute("SELECT * FROM sesiones WHERE huella = ? AND usada >= ? AND creada >= ?",
                       (huella(valor), ahora - SIN_USO, ahora - TOTAL)).fetchone()
```

La fila vencida queda en la tabla hasta que alguien la borre. No permite entrar, pero ocupa lugar. En una aplicación en uso conviene una tarea que limpie las vencidas cada tanto.

## 5. Salir y cambiar la contraseña

```python
    def test_al_salir_termina_esa_sesion_y_ninguna_otra(self):
        ana, telefono = self.taller.navegador("ana"), self.taller.navegador("ana")
        copia = ana.copiar()
        ana.salir()
        self.assertFalse(copia.adentro())
        self.assertTrue(telefono.adentro())

    def test_al_cambiar_la_clave_termina_todo_lo_anterior(self):
        ana, telefono = self.taller.navegador("ana"), self.taller.navegador("ana")
        bruno = self.taller.navegador("bruno")
        copia = ana.copiar()
        ana.cambiar_clave("ana")
        self.assertFalse(copia.adentro())
        self.assertFalse(telefono.adentro())
        self.assertTrue(ana.adentro())
        self.assertTrue(bruno.adentro())
```

```text
FAIL: test_al_cambiar_la_clave_termina_todo_lo_anterior (test_sesion.Sesion.test_al_cambiar_la_clave_termina_todo_lo_anterior)
AssertionError: True is not false
FAIL: test_al_salir_termina_esa_sesion_y_ninguna_otra (test_sesion.Sesion.test_al_salir_termina_esa_sesion_y_ninguna_otra)
AssertionError: True is not false
Ran 8 tests
FAILED (failures=2)
```

Si las pruebas miraran solo lo que se corta, un arreglo que vacía la tabla entera las pasaría todas, y dejaría afuera también a Bruno.

```python
def salir():
    """La persona apretó «Salir»."""
    if g.sesion is not None:
        con = abierta()
        con.execute("DELETE FROM sesiones WHERE huella = ?", (g.sesion["huella"],))
        con.commit()
    g.borrar_cookie = True


def cambio_de_clave(cuenta_id):
    """La persona acaba de cambiar su contraseña desde este navegador."""
    abierta().execute("DELETE FROM sesiones WHERE cuenta_id = ?", (cuenta_id,))
    crear(cuenta_id)
```

Con «todas menos la mía» quedaría adentro quien tenga una copia de la cookie de ese navegador. Para el servidor, la copia y Ana son la misma fila. Por eso se borran todas y se crea una nueva, que solo recibe el navegador que mandó el cambio. Con `crear`, las 8 horas vuelven a empezar: acaba de escribir su contraseña, y acá eso cuenta como un ingreso. Conservar la `creada` anterior también es válido.

## 6. Lo que se le pide al navegador

| Atributo | Qué limita | Un caso que no evita |
| --- | --- | --- |
| `HttpOnly` | Que un script de la página lea la cookie | Que ese script mande pedidos: la cookie viaja igual |
| `Secure` | Que la cookie viaje por HTTP sin cifrar | Que la lea quien puede leer el disco de esa computadora |
| `SameSite=Lax` | Que viaje en pedidos que salen de otro sitio, salvo al seguir un enlace | Un pedido que sale de otra página del mismo sitio |
| `__Host-` | Que la ponga otro subdominio, o que viaje a otro host | Que alguien use una copia de esa cookie |

Las pruebas:

```python
    def test_la_cookie_de_produccion_lleva_sus_atributos(self):
        ana = self.taller.navegador("ana")
        ana.salir()
        self.assertEqual(len(ana.recibidas), 2)
        for renglon in ana.recibidas:
            nombre, *atributos = renglon.split("; ")
            for atributo in ("Secure", "HttpOnly", "SameSite=Lax", "Path=/"):
                self.assertIn(atributo, atributos)
            self.assertNotIn("Domain", renglon)
            self.assertTrue(nombre.startswith("__Host-"))

    def test_la_configuracion_local_va_aparte(self):
        local = Taller(COOKIE_NOMBRE="sesion", COOKIE_SEGURA=False)
        self.addCleanup(local.cerrar)
        ana = local.navegador("ana")
        self.assertTrue(ana.adentro())
        atributos = ana.recibidas[0].split("; ")[1:]
        self.assertNotIn("Secure", atributos)
        self.assertIn("HttpOnly", atributos)
```

```text
FAIL: test_la_configuracion_local_va_aparte (test_sesion.Sesion.test_la_configuracion_local_va_aparte)
AssertionError: 'HttpOnly' not found in ['Path=/']
FAIL: test_la_cookie_de_produccion_lleva_sus_atributos (test_sesion.Sesion.test_la_cookie_de_produccion_lleva_sus_atributos)
AssertionError: 'Secure' not found in ['Path=/']
Ran 10 tests
FAILED (failures=2)
```

En `sesion_tabla.py`:

```python
def escribir_cookie(respuesta):
    """Corre al final de cada pedido."""
    nombre = current_app.config["COOKIE_NOMBRE"]
    atributos = {"path": "/", "secure": current_app.config["COOKIE_SEGURA"],
                 "httponly": True, "samesite": "Lax"}
    if g.get("borrar_cookie"):
        respuesta.delete_cookie(nombre, **atributos)
    elif "identificador_nuevo" in g:
        respuesta.set_cookie(nombre, g.identificador_nuevo, **atributos)
```

Y en `taller/__init__.py`:

```python
        COOKIE_NOMBRE="__Host-sesion",
        COOKIE_SEGURA=True,
```

Lo seguro queda como valor por defecto. Quien se olvide de configurar algo obtiene la cookie de producción, y para tenerla sin `Secure` hay que escribirlo, como hace `servir.py`.

`despues.txt`, sin el tiempo:

```text
..........
----------------------------------------------------------------------
Ran 10 tests

OK
```

`reglas.txt`:

```text
sesión: sesion_tabla
momento                         copia     navegador de Ana
copiada antes de entrar         no entra  entra
recién entró                    entra     entra
31 minutos sin uso              no entra  no entra
8 horas y 1 minuto, con uso     no entra  no entra
salió                           no entra  no entra
cambió la clave                 no entra  entra
cambió la clave en el teléfono  no entra  no entra
salió en el teléfono            entra     entra
```

La copia entra en dos filas, y ninguna es un error del arreglo. Mientras la sesión está abierta, quien tenga una copia de la cookie entra. Las reglas acortan ese tiempo y le dan a Ana cómo cortarlo. Los atributos hacen más difícil que alguien consiga la copia.

Si sacás `AND creada >= ?` de la consulta, con su valor, tiene que fallar la prueba de las ocho horas y ninguna otra:

```text
FAIL: test_vence_a_las_ocho_horas_aunque_se_use (test_sesion.Sesion.test_vence_a_las_ocho_horas_aunque_se_use)
AssertionError: True is not false
Ran 10 tests
FAILED (failures=1)
```

El verificador, desde tus pruebas:

```text
== Tus pruebas
bien  con tu aplicación pasan las 10
bien  si la aplicación deja viva la cookie de antes de entrar, falla al menos una
bien  si la aplicación no vence por falta de uso, falla al menos una
bien  si la aplicación no vence por tiempo total, falla al menos una
bien  si la aplicación no corta la sesión al salir, falla al menos una
bien  si la aplicación al cambiar la contraseña deja abiertos los otros navegadores, falla al menos una
bien  si la aplicación al cambiar la contraseña deja viva la copia de ese navegador, falla al menos una
bien  si la aplicación vence a los 10 minutos sin uso, falla al menos una
bien  si la aplicación al salir cierra todos los navegadores de la cuenta, falla al menos una
bien  si la aplicación al cambiar la contraseña deja afuera a quien la cambió, falla al menos una
bien  si la aplicación manda la cookie sin HttpOnly, falla al menos una
bien  si la aplicación manda la cookie sin Secure, falla al menos una
bien  si la aplicación manda la cookie sin SameSite, falla al menos una
bien  si la aplicación manda la cookie sin el prefijo __Host-, falla al menos una
Todo bien.
```

**Demuestra** que el servidor corta en esos momentos y que manda esa cabecera. **No demuestra** qué hace un navegador con ella: el cliente de prueba no aplica `Secure`, `SameSite` ni `HttpOnly`.

## 7. El estudio de grabación

**A las 12:00.** El programa deja entrar a A, B y C. Según lo que quiere el estudio, tendría que entrar solo A.

| | Sin uso | En total | Programa | Lo que quiere el estudio |
| --- | --- | --- | --- | --- |
| A | 10 minutos | 3 horas | entra | entra |
| B | 20 minutos | 12 horas y 30 | entra | no entra: pasó el total |
| C | 1 hora y 55 | 2 horas | entra | no entra: pasó el tiempo sin uso |
| D | 15 horas | 16 horas | no entra | no entra |

La causa es el `or`. Una sesión sirve si cumple los dos plazos, así que va `and`.

**A las 12:06.** Se borraron B, C y D, y quedó A con el mismo identificador. Siguen adentro Lía **y quien copió la cookie de la notebook a las 9:30**, justo la persona por la que cambió la contraseña. Hay que borrar también A y darle a ese navegador una sesión nueva.

**A las 12:11.** Las dos pueden borrar reservas. `quitar_coordinacion` cambió la cuenta, y el permiso se mira en la copia del rol que quedó en la sesión. Dos arreglos: leer el rol de `cuentas` en cada pedido, o terminar las sesiones de esa cuenta al cambiarle el rol, para que la copia se haga de nuevo. El primero no depende de que alguien se acuerde de borrar.

**La nota.** Es cierto que hay dos cuentas de tiempo en el programa, que esa prueba pasa y que se cierran las otras sesiones. No se sigue lo demás:

- «Los dos están probados»: a las 13 horas sin uso están pasados los dos plazos, y por eso `or` también da falso. La prueba no nota la diferencia. Hacen falta dos: 2 horas sin uso, y 13 horas con uso seguido.
- «Quien haya copiado una cookie queda afuera»: vale para una copia de B, C o D. No vale para una copia de A.

**No se puede saber** si quien copió la cookie llegó a usarla: a la hora de `usada` la pudo poner Lía. Tampoco se sabe cómo la copió, ni qué atributos lleva esa cookie.
