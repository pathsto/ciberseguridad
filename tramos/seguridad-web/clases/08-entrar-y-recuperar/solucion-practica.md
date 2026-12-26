# Solución: de la falla a la prueba, en las dos puertas

Las salidas de las partes 1 a 5 son reales: salen del registro de la prueba automática de este laboratorio, el 23 de diciembre de 2026, en Ubuntu 24.04 con Python 3.12.3 y Flask 3.1.3. Esa prueba vuelve a correr los programas de esta página y compara. No se probó en Windows ni en Mac, y las páginas no se abrieron en un navegador.

Tu programa no tiene que ser igual a este. Importa qué se ve desde afuera, qué queda guardado y qué deja de servir.

## 1. Qué ve quien prueba

1. Porque si la cuenta no existe termina antes, sin calcular el hash: la demora es distinta aunque el mensaje sea el mismo.
2. A la cuenta. Quien ataca puede mandar los intentos desde muchas direcciones IP.
3. Escrita en la configuración, o comprobada contra una lista de dominios de confianza. No con la cabecera `Host` tal como llega.

La salida de `explorar.py`:

```text
1. Entrar con una clave equivocada
   ana    código 401, 1 hash, «La clave no es correcta.»
   nadie  código 404, 0 hash, «Esa cuenta no existe.»
2. Ocho claves equivocadas seguidas, y al final la buena
   ana    401 401 401 401 401 401 401 401 303
   nadie  404 404 404 404 404 404 404 404 404
3. Pedir el enlace
   ana    código 200, 0 hash, «Te mandamos un enlace.»
   nadie  código 404, 0 hash, «Esa cuenta no existe.»
   mensaje para ana@correo.example: Para elegir otra clave: http://127.0.0.1:8018/restablecer?token=1-1804680000
4. Usar el enlace de ana, con el nombre de bruno en el campo oculto
   código 303
   ¿ana entra con la clave nueva? no
   ¿bruno entra con la clave nueva? sí
```

- **Al entrar** se distinguen por las tres cosas: código, texto y trabajo. **Al pedir el enlace**, por el código y el texto. Ahí no se calcula ningún hash en ninguno de los dos casos.
- **No hay límite:** ocho claves equivocadas, y la novena, que es la buena, entra.
- **El enlace era de `ana` y le cambió la clave a `bruno`.** `cambiar_clave` comprueba que el enlace exista y después busca la cuenta con `request.form.get("nombre", "")`, que viene del formulario.
- **El token** es el número de cuenta, un guion y la hora en segundos. Quien sabe la hora con un minuto de margen para cada lado tiene 121 para probar.

**Demuestra** que alguien sin cuenta puede saber quién tiene una, y que con un enlace propio se cambia la clave ajena. **No demuestra** que alguien lo haya hecho.

## 2. Igualar el ingreso

En `taller/cuenta.py`, arriba:

```python
import secrets
```

Y debajo de `rutas = …`:

```python
# El hash de una clave que nadie conoce, para hacer el mismo trabajo cuando la cuenta no existe.
CLAVE_DE_NADIE = generate_password_hash(secrets.token_urlsafe())
```

La función `entrar`, solo con lo de esta parte:

```python
@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")
    clave = request.form.get("clave", "")
    cuenta = buscar_cuenta(nombre)
    guardada = cuenta["clave"] if cuenta else CLAVE_DE_NADIE
    coincide = check_password_hash(guardada, clave)
    if cuenta is None or not coincide:
        return render_template("ingresar.html", aviso="El nombre o la clave no coinciden."), 401
    return dar_sesion(cuenta["id"])
```

La prueba de la lectura se va cortando cada vez más abajo: primero en la línea del código, después en la de la página y después en la de los hashes. Estos son los tres motivos:

```text
AssertionError: 401 != 404
- <p role="alert">La clave no es correcta.</p>
+ <p role="alert">Esa cuenta no existe.</p>
AssertionError: 1 != 0
```

En el del medio, `assertEqual` muestra las dos páginas enteras; acá quedaron solo los renglones que cambian.

**`CLAVE_DE_NADIE` se calcula una vez** porque hacerla también cuesta un hash. Adentro de la función, depende de dónde la pongas. Si movés la línea entera, se calcula siempre: la prueba cuenta 2 con `ana` y 2 con `nadie`, y pasa, pero cada ingreso cuesta el doble. Si la calculás solo cuando la cuenta no existe, cuenta 1 con `ana` y 2 con `nadie`: la diferencia sigue, al revés.

## 3. El límite, con un reloj simulado

Las pruebas, dentro de `Entrar`:

```python
    def test_despues_de_tres_fallos_espera_hasta_la_clave_buena(self):
        for _ in range(3):
            self.assertEqual(self.taller.entrar("ana", "no es esta").codigo, 401)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 429)

    def test_despues_de_varios_fallos_se_sigue_viendo_igual(self):
        for intento in range(1, 7):
            with self.subTest(intento=intento):
                ana = self.taller.entrar("ana", "no es esta")
                nadie = self.taller.entrar("nadie", "no es esta")
                self.assertEqual(ana.codigo, nadie.codigo)
                self.assertEqual(ana, nadie)

    def test_la_espera_crece_y_se_termina(self):
        for _ in range(3):
            self.taller.entrar("ana", "no es esta")
        self.taller.reloj.avanzar(30)
        self.assertEqual(self.taller.entrar("ana", "no es esta").codigo, 401)
        self.taller.reloj.avanzar(30)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 429)
        self.taller.reloj.avanzar(30)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 303)

    def test_mientras_ana_espera_bruno_entra(self):
        for _ in range(3):
            self.taller.entrar("ana", "no es esta")
        self.assertEqual(self.taller.entrar("bruno", CLAVES["bruno"]).codigo, 303)
```

`subTest` marca cada vuelta del bucle como un caso: si uno falla, dice cuál y sigue con los demás.

Los renglones que importan de `antes-limite.txt`, sin el tiempo:

```text
FAIL: test_despues_de_tres_fallos_espera_hasta_la_clave_buena (test_cuenta.Entrar.test_despues_de_tres_fallos_espera_hasta_la_clave_buena)
AssertionError: 303 != 429
FAIL: test_la_espera_crece_y_se_termina (test_cuenta.Entrar.test_la_espera_crece_y_se_termina)
AssertionError: 303 != 429
Ran 7 tests
FAILED (failures=2)
```

**Pasan dos sin que haya límite.** La de `bruno`, porque nadie espera, y la que compara `ana` con `nadie`, porque las dos dan siempre 401. No muestran que falte el límite: cuidan que, al ponerlo, no rompa otra cosa.

El límite, arriba de `entrar`:

```python
def fallos():
    """Por nombre escrito, exista o no: cuántos fallos seguidos van y hasta cuándo hay que esperar."""
    return current_app.extensions.setdefault("fallos", {})


def espera(cantidad):
    """Los segundos que hay que esperar después de esa cantidad de fallos seguidos."""
    if cantidad < 3:
        return 0
    return min(30 * 2 ** (cantidad - 3), 15 * 60)
```

Y `entrar`, completa:

```python
@rutas.post("/ingresar")
def entrar():
    nombre = request.form.get("nombre", "")
    clave = request.form.get("clave", "")
    cantidad, hasta = fallos().get(nombre, (0, 0))
    if ahora() < hasta:
        return render_template("ingresar.html", aviso="Hubo varios intentos. Esperá y probá de nuevo."), 429
    # Se anota como fallo antes de calcular el hash, que es lento. Si sale bien, se borra.
    fallos()[nombre] = (cantidad + 1, ahora() + espera(cantidad + 1))
    cuenta = buscar_cuenta(nombre)
    guardada = cuenta["clave"] if cuenta else CLAVE_DE_NADIE
    coincide = check_password_hash(guardada, clave)
    if cuenta is None or not coincide:
        return render_template("ingresar.html", aviso="El nombre o la clave no coinciden."), 401
    fallos().pop(nombre, None)
    return dar_sesion(cuenta["id"])
```

Anotar el fallo después de comparar también cumple las reglas. Anotarlo antes ayuda si llegan muchos intentos a la vez: mientras se calcula el primer hash, los demás ya encuentran el fallo anotado.

Con esto pasan las siete pruebas.

**Rompelo.** Si se anota solo cuando la cuenta existe, falla la comparación, y recién en el cuarto intento:

```text
FAIL: test_despues_de_varios_fallos_se_sigue_viendo_igual (test_cuenta.Entrar.test_despues_de_varios_fallos_se_sigue_viendo_igual) (intento=4)
AssertionError: 429 != 401
FAIL: test_despues_de_varios_fallos_se_sigue_viendo_igual (test_cuenta.Entrar.test_despues_de_varios_fallos_se_sigue_viendo_igual) (intento=5)
AssertionError: 429 != 401
FAIL: test_despues_de_varios_fallos_se_sigue_viendo_igual (test_cuenta.Entrar.test_despues_de_varios_fallos_se_sigue_viendo_igual) (intento=6)
AssertionError: 429 != 401
Ran 7 tests
FAILED (failures=3)
```

**`taller2027` contra 500 cuentas:** ninguna vez. Cada nombre suma un fallo y hacen falta tres. Dos medidas posibles: rechazar las contraseñas muy usadas cuando se eligen, que deja pasar las que no están en la lista y las que ya estaban puestas; y pedir un segundo factor, que protege solo a las cuentas que lo tienen. También sirve contar los fallos de todo el sitio y avisar: no frena el primer acierto, pero permite enterarse.

**Demuestra** que el límite se cumple con un nombre por vez y que no distingue a `nadie`. **No demuestra** que ande con varios procesos: el diccionario vive en la memoria de uno solo, se pierde al reiniciar y crece con cada nombre que alguien inventa. En un sitio real va en un lugar compartido, y los nombres viejos se borran.

## 4. El enlace

Las pruebas, dentro de `Recuperar`:

```python
    def test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana(self):
        ana = self.taller.pedir_enlace("ana")
        nadie = self.taller.pedir_enlace("nadie")
        self.assertEqual(ana.codigo, nadie.codigo)
        self.assertEqual(ana, nadie)
        self.assertEqual([m["para"] for m in self.taller.mensajes()], ["ana@correo.example"])

    def test_la_direccion_no_sale_de_la_cabecera_host(self):
        self.taller.pedir_enlace("ana", {"Host": "otro.example"})
        self.assertTrue(self.taller.enlace().startswith("http://127.0.0.1:8018/"), self.taller.enlace())

    def test_el_token_no_esta_a_la_vista_en_la_base(self):
        self.taller.pedir_enlace("ana")
        token = self.taller.enlace().partition("token=")[2]
        self.assertNotIn(token, [fila["huella"] for fila in self.taller.restablecimientos()])

    def test_un_enlace_usado_no_cambia_la_clave(self):
        self.taller.pedir_enlace("ana")
        self.taller.restablecer(self.taller.enlace(), "ana", NUEVA)
        segunda = self.taller.restablecer(self.taller.enlace(), "ana", "una tercera clave larga")
        self.assertEqual(self.taller.entrar("ana", NUEVA).codigo, 303)
        self.assertEqual(segunda.codigo, 400)

    def test_un_enlace_vencido_no_cambia_la_clave(self):
        self.taller.pedir_enlace("ana")
        self.taller.reloj.avanzar(31 * 60)
        tarde = self.taller.restablecer(self.taller.enlace(), "ana", NUEVA)
        self.assertEqual(self.taller.entrar("ana", CLAVES["ana"]).codigo, 303)
        self.assertEqual(tarde.codigo, 400)

    def test_el_enlace_de_ana_no_cambia_la_clave_de_bruno(self):
        self.taller.pedir_enlace("ana")
        self.taller.restablecer(self.taller.enlace(), "bruno", NUEVA)
        self.assertEqual(self.taller.entrar("bruno", CLAVES["bruno"]).codigo, 303)
```

Los renglones que importan de `antes-enlace.txt`: fallan las seis nuevas y pasan las siete de antes.

```text
FAIL: test_el_enlace_de_ana_no_cambia_la_clave_de_bruno (test_cuenta.Recuperar.test_el_enlace_de_ana_no_cambia_la_clave_de_bruno)
AssertionError: 401 != 303
FAIL: test_el_token_no_esta_a_la_vista_en_la_base (test_cuenta.Recuperar.test_el_token_no_esta_a_la_vista_en_la_base)
AssertionError: '1-1804680000' unexpectedly found in ['1-1804680000']
FAIL: test_la_direccion_no_sale_de_la_cabecera_host (test_cuenta.Recuperar.test_la_direccion_no_sale_de_la_cabecera_host)
AssertionError: False is not true : http://otro.example/restablecer?token=1-1804680000
FAIL: test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana (test_cuenta.Recuperar.test_pedir_el_enlace_se_ve_igual_y_solo_escribe_a_ana)
AssertionError: 200 != 404
FAIL: test_un_enlace_usado_no_cambia_la_clave (test_cuenta.Recuperar.test_un_enlace_usado_no_cambia_la_clave)
AssertionError: 401 != 303
FAIL: test_un_enlace_vencido_no_cambia_la_clave (test_cuenta.Recuperar.test_un_enlace_vencido_no_cambia_la_clave)
AssertionError: 401 != 303
Ran 13 tests
FAILED (failures=6)
```

El arreglo. Arriba, `huella` se suma a lo que ya se importa de `ingreso`:

```python
from .ingreso import ahora, cortar_sesiones, dar_sesion, huella
```

Después, las tres funciones:

```python
@rutas.post("/recuperar")
def pedir_enlace():
    cuenta = buscar_cuenta(request.form.get("nombre", ""))
    if cuenta is not None:
        token = secrets.token_urlsafe(32)
        con = abierta()
        con.execute("INSERT INTO restablecimientos (huella, cuenta_id, vence) VALUES (?, ?, ?)",
                    (huella(token), cuenta["id"], ahora() + 30 * 60))
        con.commit()
        escribir(cuenta["correo"],
                 f"Para elegir otra clave: {current_app.config['DIRECCION']}/restablecer?token={token}")
    return render_template("recuperar.html", aviso="Si esa cuenta existe, le mandamos un enlace.")
```

```python
def buscar_enlace(token):
    """A qué cuenta pertenece ese enlace, o None si no sirve."""
    return abierta().execute(
        "SELECT huella, cuenta_id, nombre, vence FROM restablecimientos"
        " JOIN cuentas ON cuentas.id = cuenta_id WHERE huella = ? AND vence > ?",
        (huella(token), ahora())).fetchone()
```

```python
@rutas.post("/restablecer")
def cambiar_clave():
    enlace = buscar_enlace(request.args.get("token", ""))
    if enlace is None:
        return enlace_malo()
    clave = request.form.get("clave", "")
    if not 15 <= len(clave) <= 200:
        return render_template("restablecer.html", enlace=enlace,
                               aviso="La clave lleva entre 15 y 200 caracteres."), 400
    nueva = generate_password_hash(clave)
    con = abierta()
    gastado = con.execute("DELETE FROM restablecimientos WHERE huella = ?", (enlace["huella"],))
    if gastado.rowcount != 1:
        return enlace_malo()
    con.execute("DELETE FROM restablecimientos WHERE cuenta_id = ?", (enlace["cuenta_id"],))
    con.execute("UPDATE cuentas SET clave = ? WHERE id = ?", (nueva, enlace["cuenta_id"]))
    cortar_sesiones(enlace["cuenta_id"])
    con.commit()
    fallos().pop(enlace["nombre"], None)
    return redirect(url_for("cuenta.ingresar"), 303)
```

- **La cuenta** sale siempre de `enlace`. El campo oculto ya no se usa: podés sacarlo de `restablecer.html`. Si preferiste rechazar cuando no coincide, también está bien.
- **El enlace se gasta** en la misma operación que cambia la clave. Si dos pedidos llegan juntos, uno solo borra la fila; el otro recibe `rowcount` 0.
- **La clave corta** se rechaza antes de tocar la base.

La salida de `despues-enlace.txt`, menos el tiempo:

```text
.............
----------------------------------------------------------------------
Ran 13 tests

OK
```

Y `explorar.py`, con el token recortado porque cambia cada vez:

```text
1. Entrar con una clave equivocada
   ana    código 401, 1 hash, «El nombre o la clave no coinciden.»
   nadie  código 401, 1 hash, «El nombre o la clave no coinciden.»
2. Ocho claves equivocadas seguidas, y al final la buena
   ana    401 401 401 429 429 429 429 429 429
   nadie  401 401 401 429 429 429 429 429 429
3. Pedir el enlace
   ana    código 200, 0 hash, «Si esa cuenta existe, le mandamos un enlace.»
   nadie  código 200, 0 hash, «Si esa cuenta existe, le mandamos un enlace.»
   mensaje para ana@correo.example: Para elegir otra clave: http://127.0.0.1:8018/restablecer?token=Ab3xYz…
4. Usar el enlace de ana, con el nombre de bruno en el campo oculto
   código 303
   ¿ana entra con la clave nueva? sí
   ¿bruno entra con la clave nueva? no
```

En el punto 2, `ana` y `nadie` dan los mismos códigos, también con la clave buena. En el 4, el enlace de `ana` cambia la clave de `ana`, aunque el formulario diga `bruno`.

## 5. El verificador y lo que falta

Desde «Tus pruebas»:

```text
== Tus pruebas
bien  con tu aplicación pasan las 13
bien  si la aplicación contesta otro código si la cuenta no existe, falla al menos una
bien  si la aplicación calcula un hash de más si la cuenta existe, falla al menos una
bien  si la aplicación no pone ningún límite, falla al menos una
bien  si la aplicación solo hace esperar a las cuentas que existen, falla al menos una
bien  si la aplicación deja entrar con la clave buena durante la espera, falla al menos una
bien  si la aplicación espera siempre 30 segundos, falla al menos una
bien  si la aplicación bloquea para siempre, falla al menos una
bien  si la aplicación hace esperar también a las demás cuentas, falla al menos una
bien  si la aplicación contesta otro código al pedir el enlace de una cuenta que no existe, falla al menos una
bien  si la aplicación escribe un mensaje aunque la cuenta no exista, falla al menos una
bien  si la aplicación arma el enlace con la cabecera Host, falla al menos una
bien  si la aplicación guarda el token a la vista, falla al menos una
bien  si la aplicación acepta un enlace usado, falla al menos una
bien  si la aplicación acepta un enlace vencido, falla al menos una
bien  si la aplicación cambia la clave de la cuenta que dice el formulario, falla al menos una
Todo bien.
```

Algunas cosas que estas pruebas no muestran:

- **El tiempo.** Cuentan hashes. Al pedir un enlace, si la cuenta existe se escribe una fila y un mensaje, y si no existe, nada: es trabajo distinto y las pruebas no lo ven.
- **Lo que pasa cuando `ana` entra.** Al entrar bien, su cuenta de fallos vuelve a cero; la de un nombre inventado nunca. Quien provoca la espera y vuelve a probar un rato después puede notar esa diferencia. Es chica, y el límite no la cierra.
- **Los pedidos de enlace en cantidad.** Alguien puede llenar el correo de `ana` pidiendo uno detrás de otro. OWASP recomienda limitarlos por cuenta, y acá no está hecho.
- **Muchas cuentas con una misma contraseña,** como en la parte 3.
- **El correo.** El mensaje va a un archivo. Quién más puede leer el correo de `ana` no se prueba acá.

## 6. Sin ayuda: el club de ajedrez

Corrimos las dos funciones con esos pedidos:

```text
A -> 401, 401, 401, 429
B -> 401, 401, 401, 429
C -> 401, 401, 401, 401
D -> 400, 400
E -> 200, 200
```

**El dictamen.**

1. «Reciben los mismos códigos, también después de varios fallos»: **se sostiene** con A y B, en los cuatro intentos. Cuenta por lo escrito y siempre llama a `comprobar`. Si anotaste que, cuando Irene entra bien, su cuenta de fallos vuelve a cero y la de `nadie` no, también es cierto: es la diferencia de la parte 5, y ninguno de estos renglones la prueba.
2. «Nadie puede probar cuatro claves seguidas contra una socia»: **falsa**, por C. Las cuatro escrituras llegan a la misma ficha, porque `buscar` recibe el nombre ya arreglado, y suman en cuatro cuentas distintas. Con un espacio más cada vez, no hay límite.
3. «Cada enlace sirve una sola vez, porque se borra»: **falsa**, por E. Se borra, pero en el lugar equivocado: solo cuando la contraseña se rechaza por corta. D muestra el otro lado del mismo error: Irene se equivoca una vez y se queda sin enlace.

**Los cambios.** En `entrar`, arreglar el nombre una sola vez, al principio, y usarlo para contar y para buscar: `escrito = escrito.strip().lower()`. En `cambiar_clave`, mover el `del` al final, justo antes de `return 200`.

**Las pruebas.** Repetir C y esperar 401, 401, 401, 429. Repetir E y esperar 200, 400, y mirar que siga valiendo la primera contraseña. Repetir D y esperar 400, 200.

**Qué no se puede saber:** qué contesta la página al pedir el enlace con un nombre que no existe, de dónde sale la dirección, cuánto dura el enlace y si se cierran las sesiones al cambiar la contraseña. El código que lo haría no está.
