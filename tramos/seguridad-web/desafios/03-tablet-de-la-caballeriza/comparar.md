Va en el mismo orden que la consigna: podés leer una parte y corregir la tuya antes de seguir. Si usás un asistente, también te sirve para revisar lo que te diga.<!-- con-niveles  En la versión esencial cuentan las partes 1, 2 y 3.-->

## 1. Las seis reglas

| Regla | Pasos que lo muestran | Qué lo permite | Qué puede hacer alguien |
| --- | --- | --- | --- |
| 1 | Un navegador trae la cookie `abc` y entra Irma. Otro, con `abc`, pide `/gastos` y recibe los de Irma | `sesion = trae or …`: usa el identificador que llegó | Dejar una cookie puesta en la tablet y esperar a que otra persona entre. Le alcanza con usar la tablet antes |
| 2 | Se copia la cookie, Irma sale y la copia sigue viendo los gastos | `/salir` solo le pide al navegador que borre la cookie. La fila queda | Seguir adentro con una cookie copiada antes |
| 3 | Irma entra en dos aparatos y cambia la clave en uno. El otro sigue | `/clave` no toca `sesiones` | Seguir adentro aunque Irma cambie la clave porque sospecha |
| 4 | Se entra, se suman nueve horas a `servidor.ahora` y `/gastos` contesta igual | `quien` busca por `id` y no mira `creada` ni `vista` | Usar una cookie copiada hace días |
| 5 | La tabla `sesiones` tiene en `id` el mismo texto que la cookie | `INSERT … VALUES (sesion, …)` guarda el identificador como es | Con una copia de la base, entrar en cada sesión abierta |
| 6 | `Set-Cookie: sesion=…; Path=/; Max-Age=1200` | Faltan `HttpOnly`, `Secure` y `SameSite` | Leer la cookie con un script metido en la página, verla en una conexión sin cifrar o hacerla viajar en un `POST` desde otro sitio |

**El comentario.** `Max-Age=1200` le dice al navegador cuándo borrar la cookie. Una copia no la borra nadie, y el servidor sigue aceptándola. Además cuenta desde que se entró, y no desde el último uso.

Algunos navegadores tratan una cookie sin `SameSite` como si fuera `Lax`, y otros no. Por eso se escribe.

**El objetivo 1 queda en «logrado»** si para las seis pusiste los pasos o el dato, el renglón o lo que falta, y qué puede hacer alguien con qué cosa en la mano. En la 6 tienen que estar los tres atributos. La explicación del comentario tiene que decir que lo cumple el navegador y no el servidor.

## 2. El arreglo

```python
def huella(valor):
    """Para buscar un identificador al azar sin guardarlo."""
    return hashlib.sha256(valor.encode()).hexdigest()


# adentro de Servidor
    def quien(self, trae):
        """La sesión de quien hace el pedido, si no venció, o None. Anota que se usó."""
        self.con.execute("DELETE FROM sesiones WHERE vista <= ? OR creada <= ?",
                         (self.ahora - SIN_USO, self.ahora - EN_TOTAL))
        self.con.execute("UPDATE sesiones SET vista = ? WHERE id = ?", (self.ahora, huella(trae)))
        return self.con.execute("SELECT * FROM sesiones WHERE id = ?", (huella(trae),)).fetchone()

    def cerrar_sesion(self, trae):
        self.con.execute("DELETE FROM sesiones WHERE id = ?", (huella(trae),))

    def cerrar_todas(self, cuenta):
        self.con.execute("DELETE FROM sesiones WHERE cuenta = ?", (cuenta,))

    def abrir_sesion(self, cuenta, trae):
        """Anota una sesión nueva y devuelve la cabecera con la cookie."""
        self.cerrar_sesion(trae)
        sesion = secrets.token_urlsafe(32)
        self.con.execute("INSERT INTO sesiones VALUES (?, ?, ?, ?)", (huella(sesion), cuenta, self.ahora, self.ahora))
        return {"Set-Cookie": f"sesion={sesion}; Path=/; HttpOnly; Secure; SameSite=Lax"}
```

`SIN_USO` es `20 * 60` y `EN_TOTAL` es `6 * 60 * 60`. En las rutas cambian dos cosas. `/salir` llama a `servidor.cerrar_sesion(trae)` antes de contestar. Y el final de `/clave` queda así:

```python
    servidor.guardar_clave(cuenta["id"], datos["nueva"])
    servidor.cerrar_todas(cuenta["id"])
    return 200, "Clave cambiada", servidor.abrir_sesion(cuenta["id"], trae)
```

El identificador es un valor al azar y largo: con SHA-256 alcanza, porque no se puede ir probando como una clave.

**También vale:** guardar la hora en que vence en lugar de la hora en que se creó; no borrar las vencidas y rechazarlas al buscarlas; marcar una sesión como cerrada en lugar de borrar la fila; `SameSite=Strict`; o dejar el `Max-Age` además del control del servidor.

**No vale:**

| Arreglo | Por qué no |
| --- | --- |
| Cambiar el identificador y dejar viva la fila anterior | La cookie que traía el navegador sigue sirviendo |
| Al salir, borrar todas las sesiones de la cuenta | La regla 2 deja abiertas las de otros aparatos |
| Al cambiar la clave, cerrar todas y no abrir una nueva | La regla 3 dice que quien la cambió sigue adentro |
| Actualizar `creada` en cada uso | Una sesión usada seguido no vence nunca |
| Usar `lenta` para el identificador, con una sal distinta por fila | Hay que recorrer toda la tabla en cada pedido, y no hace falta |

**El objetivo 2 queda en «logrado»** si las seis pruebas de la parte 3 pasan con tu programa.

## 3. Las pruebas

Estas van adentro de la clase `Pruebas`. **Copialas a otro archivo, `pruebas-solucion.py`, con el mismo comienzo y el mismo final que `pruebas.py`, y correlas también contra tu programa.** Las que siguen en las partes 4 y 5 van en el mismo archivo.

```python
    def test_entrar_da_un_identificador_nuevo(self):
        tablet = self.navegador("puesto-por-otra-persona")
        self.assertEqual(tablet.entrar(IRMA)[0], 200)
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 200)
        self.assertEqual(self.navegador("puesto-por-otra-persona").pedir("GET", "/gastos")[0], 401)
        anterior = tablet.cookie
        tablet.entrar(SAUL)
        self.assertEqual(self.navegador(anterior).pedir("GET", "/gastos")[0], 401)

    def test_salir_cierra_en_el_servidor(self):
        tablet, telefono = self.adentro(), self.adentro()
        copia = self.navegador(tablet.cookie)
        self.assertEqual(copia.pedir("GET", "/gastos")[0], 200)
        self.assertEqual(tablet.pedir("POST", "/salir")[0], 200)
        self.assertEqual(copia.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(telefono.pedir("GET", "/gastos")[0], 200)

    def test_cambiar_la_clave_cierra_las_demas(self):
        tablet, telefono, de_saul = self.adentro(), self.adentro(), self.adentro(SAUL)
        anterior = telefono.cookie
        self.assertEqual(telefono.pedir("POST", "/clave", actual=CLAVES[IRMA], nueva="otra")[0], 200)
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(self.navegador(anterior).pedir("GET", "/gastos")[0], 401)
        self.assertEqual(telefono.pedir("GET", "/gastos")[0], 200)
        self.assertEqual(de_saul.pedir("GET", "/gastos")[0], 200)

    def test_la_sesion_vence_en_el_servidor(self):
        minuto = 60
        quieto, activo = self.adentro(), self.adentro()
        self.servidor.ahora += 19 * minuto
        self.assertEqual(activo.pedir("GET", "/gastos")[0], 200)
        self.servidor.ahora += 2 * minuto  # 21 minutos sin usar la primera
        self.assertEqual(quieto.pedir("GET", "/gastos")[0], 401)
        for vuelta in range(22):  # la otra se usa cada 15 minutos, hasta 5 horas y 51
            self.assertEqual(activo.pedir("GET", "/gastos")[0], 200)
            self.servidor.ahora += 15 * minuto
        self.assertEqual(activo.pedir("GET", "/gastos")[0], 200)
        self.servidor.ahora += 10 * minuto
        self.assertEqual(activo.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(activo.entrar(IRMA)[0], 200)

    def test_la_tabla_no_sirve_para_entrar(self):
        tablet = self.adentro()
        for fila in self.servidor.con.execute("SELECT * FROM sesiones"):
            for valor in fila:
                self.assertEqual(self.navegador(str(valor)).pedir("GET", "/gastos")[0], 401)
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 200)

    def test_los_atributos_de_la_cookie(self):
        tablet = self.adentro()
        al_entrar = tablet.ultima
        tablet.pedir("POST", "/clave", actual=CLAVES[IRMA], nueva="otra")
        for cabecera in (al_entrar, tablet.ultima):
            cookie = SimpleCookie(cabecera)["sesion"]
            self.assertTrue(cookie["httponly"])
            self.assertTrue(cookie["secure"])
            self.assertIn(cookie["samesite"].lower(), ("lax", "strict"))
```

Con el programa recibido fallan las seis. Con el corregido pasan.

**Para probar tus pruebas,** volvé a poner una falla por vez en tu programa. Cada una tiene que hacer fallar a alguna:

| Falla | La que la nota acá |
| --- | --- |
| Al entrar, usa el identificador que llegó | `test_entrar_da_un_identificador_nuevo` |
| `/salir` solo borra la cookie | `test_salir_cierra_en_el_servidor` |
| `/salir` cierra todas las de la cuenta | `test_salir_cierra_en_el_servidor`, con el teléfono |
| `/clave` no cierra las otras | `test_cambiar_la_clave_cierra_las_demas` |
| `/clave` cierra también las de la otra cuenta | `test_cambiar_la_clave_cierra_las_demas`, con Saúl |
| No vence por falta de uso | `test_la_sesion_vence_en_el_servidor` |
| No vence a las 6 horas | `test_la_sesion_vence_en_el_servidor`, con la que se usa cada 15 minutos |
| La tabla guarda el identificador como es | `test_la_tabla_no_sirve_para_entrar` |
| Falta un atributo de la cookie | `test_los_atributos_de_la_cookie` |

Para notar que falta el plazo de 6 horas no alcanza con sumar nueve horas de golpe: ahí la sesión ya venció por falta de uso. Hay que usarla en el medio.

**El objetivo 3 queda en «logrado»** si tus pruebas fallan con el programa recibido por la falla que buscan, pasan con el tuyo y notan las nueve de la tabla. No hace falta que cada prueba compruebe todo: cuenta lo que notan juntas.

## 4. Entrar y recuperar<!-- con-niveles  (para profundizar)-->

```python
def espera(fallas):
    return 0 if fallas < 3 else min(20 * 2 ** (fallas - 3), 10 * 60)


@ruta("POST", "/entrar")
def entrar(servidor, datos, trae):
    correo = datos["correo"].strip().lower()
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE correo = ?", (correo,)).fetchone()
    intento = servidor.con.execute("SELECT * FROM intentos WHERE correo = ?", (correo,)).fetchone()
    if intento and servidor.ahora < intento["hasta"]:
        return 429, "Esperá un rato y probá de nuevo", {}
    # Sin cuenta se hace el mismo trabajo, contra una huella que no es de nadie.
    sal, guardada = (cuenta["sal"], cuenta["clave"]) if cuenta else ("de nadie", "")
    if servidor.lenta(datos["clave"], sal) != guardada:
        fallas = (intento["fallas"] if intento else 0) + 1
        servidor.con.execute("INSERT OR REPLACE INTO intentos VALUES (?, ?, ?)",
                             (correo, fallas, servidor.ahora + espera(fallas)))
        return 401, "El correo o la clave no son esos", {}
    servidor.con.execute("DELETE FROM intentos WHERE correo = ?", (correo,))
    return 200, "Entraste", servidor.abrir_sesion(cuenta["id"], trae)


@ruta("POST", "/olvide")
def olvide(servidor, datos, trae):
    correo = datos["correo"].strip().lower()
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE correo = ?", (correo,)).fetchone()
    if cuenta is not None:
        codigo = secrets.token_urlsafe(32)
        servidor.con.execute("INSERT INTO enlaces VALUES (?, ?, ?)",
                             (huella(codigo), cuenta["id"], servidor.ahora + 15 * 60))
        servidor.correos.append({"para": correo, "cuenta": cuenta["id"], "codigo": codigo})
    return 200, "Si hay una cuenta con ese correo, te mandamos un enlace", {}


@ruta("POST", "/recuperar")
def recuperar(servidor, datos, trae):
    enlace = servidor.con.execute("SELECT * FROM enlaces WHERE codigo = ? AND vence > ?",
                                  (huella(datos["codigo"]), servidor.ahora)).fetchone()
    if enlace is None:
        return 400, "El enlace no sirve", {}
    cuenta = servidor.con.execute("SELECT * FROM cuentas WHERE id = ?", (enlace["cuenta"],)).fetchone()
    servidor.guardar_clave(cuenta["id"], datos["nueva"])
    servidor.cerrar_todas(cuenta["id"])
    servidor.con.execute("DELETE FROM enlaces WHERE cuenta = ?", (cuenta["id"],))
    servidor.con.execute("DELETE FROM intentos WHERE correo = ?", (cuenta["correo"],))
    return 200, "Clave cambiada", {}
```

Cuatro cuidados:

- la función lenta se usa también cuando no hay cuenta. Si no, la respuesta llega antes y eso ya contesta;
- se cuenta por el correo escrito, exista o no, y en minúsculas y sin espacios, igual que se busca;
- la cuenta que se cambia sale de la fila del enlace. El dato `cuenta` del pedido no se mira;
- la espera se compara antes de probar la clave.

```python
    def test_no_se_sabe_quien_tiene_cuenta(self):
        nadie = "nadie@correo.example"
        for vuelta in range(5):  # también cuando ya hay que esperar
            dichos = []
            for correo in (IRMA, nadie):
                antes = self.servidor.trabajo
                dicho = self.navegador().entrar(correo, "mala")
                dichos.append((dicho, self.servidor.trabajo - antes))
            self.assertEqual(dichos[0], dichos[1])
        self.assertEqual(self.navegador().pedir("POST", "/olvide", correo=IRMA),
                         self.navegador().pedir("POST", "/olvide", correo=nadie))
        self.assertEqual([correo["para"] for correo in self.servidor.correos], [IRMA])

    def test_la_espera(self):
        def probar(clave, correo=IRMA):
            return self.navegador().entrar(correo, clave)[0]

        self.assertEqual([probar("mala"), probar("mala"), probar("mala", " Irma@Correo.example ")], [401] * 3)
        self.assertEqual(probar(CLAVES[IRMA]), 429)
        self.assertEqual(probar(CLAVES[SAUL], SAUL), 200)
        self.servidor.ahora += 19
        self.assertEqual(probar("mala"), 429)  # no suma ni alarga
        self.servidor.ahora += 1
        self.assertEqual(probar("mala"), 401)  # la cuarta falla: 40 segundos
        self.servidor.ahora += 39
        self.assertEqual(probar(CLAVES[IRMA]), 429)
        self.servidor.ahora += 1
        self.assertEqual(probar(CLAVES[IRMA]), 200)
        self.assertEqual([probar("mala"), probar("mala"), probar(CLAVES[IRMA])], [401, 401, 200])

    def test_la_espera_tiene_tope(self):
        for vuelta in range(12):
            self.servidor.ahora += 24 * 60 * 60
            self.assertEqual(self.navegador().entrar(IRMA, "mala")[0], 401)
        self.servidor.ahora += 599
        self.assertEqual(self.navegador().entrar(IRMA)[0], 429)
        self.servidor.ahora += 1
        self.assertEqual(self.navegador().entrar(IRMA)[0], 200)

    def pedir_codigo(self, correo=IRMA):
        self.navegador().pedir("POST", "/olvide", correo=correo)
        return self.servidor.correos[-1]["codigo"]

    def recuperar(self, codigo, **mas):
        return self.navegador().pedir("POST", "/recuperar", codigo=codigo, **{"nueva": "nueva", **mas})[0]

    def test_el_enlace_sirve_una_vez_y_para_su_cuenta(self):
        tablet, otro = self.adentro(), self.pedir_codigo()
        codigo = self.pedir_codigo()
        for vuelta in range(3):
            self.navegador().entrar(IRMA, "mala")
        self.assertEqual(self.recuperar(codigo), 200)
        self.assertEqual(self.navegador().entrar(IRMA, "nueva")[0], 200)  # también termina la espera
        self.assertEqual(tablet.pedir("GET", "/gastos")[0], 401)
        self.assertEqual(self.recuperar(codigo, nueva="tercera"), 400)
        self.assertEqual(self.recuperar(otro, nueva="tercera"), 400)

    def test_el_enlace_no_cambia_otra_cuenta(self):
        self.recuperar(self.pedir_codigo(), cuenta="2")
        self.assertEqual(self.navegador().entrar(SAUL)[0], 200)
        self.assertEqual(self.navegador().entrar(SAUL, "nueva")[0], 401)

    def test_el_enlace_vence_y_no_queda_en_la_tabla(self):
        codigo = self.pedir_codigo()
        for fila in self.servidor.con.execute("SELECT * FROM enlaces"):
            self.assertNotIn(codigo, [str(valor) for valor in fila])
        self.servidor.ahora += 16 * 60
        self.assertEqual(self.recuperar(codigo), 400)
        self.assertEqual(self.navegador().entrar(IRMA)[0], 200)
```

| Falla | La que la nota |
| --- | --- |
| Sin cuenta, no se usa la función lenta | `test_no_se_sabe_quien_tiene_cuenta` |
| Solo se cuentan las fallas de cuentas que existen | `test_no_se_sabe_quien_tiene_cuenta`, desde la cuarta vuelta |
| Durante la espera, la clave correcta entra | `test_la_espera` |
| La espera no se duplica | `test_la_espera` |
| El enlace cambia la cuenta que dice el pedido | `test_el_enlace_no_cambia_otra_cuenta` |
| El enlace sirve dos veces | `test_el_enlace_sirve_una_vez_y_para_su_cuenta` |
| El enlace no vence | `test_el_enlace_vence_y_no_queda_en_la_tabla` |
| Recuperar la clave no cierra las sesiones | `test_el_enlace_sirve_una_vez_y_para_su_cuenta` |

Este límite mira un correo por vez. No frena a quien prueba una sola clave muy común contra muchos correos: la clase 8 dice qué más hace falta.

**El objetivo 4 queda en «logrado»** si estas pruebas pasan con tu programa y si las tuyas notan las ocho fallas de la tabla.

## 5. El pedido que no quiso<!-- con-niveles  (para profundizar)-->

Una función compara, y `pedir` la llama antes de llegar a cualquier ruta:

```python
def sale_de_aca(cabeceras):
    sitio = cabeceras.get("Sec-Fetch-Site")
    if sitio is not None:
        return sitio == "same-origin"
    return cabeceras.get("Origin") == SITIO


# en Servidor.pedir, antes de mirar la cookie
        if metodo != "GET" and not sale_de_aca(cabeceras):
            return 403, "El pedido no salió de esta aplicación", {}
```

`/autorizar` pasa a ser `@ruta("POST", "/autorizar")`.

**No vale:**

| Arreglo | Por qué no |
| --- | --- |
| Solo agregar `SameSite` a la cookie | Es otra capa. `/entrar` se pide sin cookie, y otra página del mismo sitio la manda igual |
| Aceptar `same-site` | Pasa una página de otro subdominio |
| Aceptar cuando faltan las dos cabeceras | La regla 11 dice que se rechaza |
| `Origin` que **empieza** con la dirección propia | `https://caballeriza.example.premios.example` también empieza así |
| Mirar `Origin` aunque `Sec-Fetch-Site` diga otra cosa | La regla 11 le hace caso a la primera cuando viene |
| Una comprobación escrita en cada función | Anda hoy, y la próxima ruta nace sin ella |

```python
    def datos_guardados(self):
        return [tuple(fila) for tabla in ("gastos", "cuentas")
                for fila in self.servidor.con.execute(f"SELECT * FROM {tabla}")]

    def test_un_get_no_cambia_nada(self):
        irma, antes = self.adentro(), self.datos_guardados()
        for metodo, camino in caballeriza.RUTAS:
            if metodo == "GET":
                irma.pedir("GET", camino, id="1", actual=CLAVES[IRMA], nueva="otra")
        irma.pedir("GET", "/autorizar", id="1")
        self.assertEqual(self.datos_guardados(), antes)

    def test_un_pedido_de_otro_sitio_no_pasa(self):
        irma, antes = self.adentro(), self.datos_guardados()
        for cabeceras in ({"Sec-Fetch-Site": "cross-site"}, {"Sec-Fetch-Site": "same-site"},
                          {"Sec-Fetch-Site": "cross-site", "Origin": caballeriza.SITIO},
                          {"Origin": "https://premios.example"}, {"Origin": caballeriza.SITIO + ".premios.example"},
                          {"Origin": "null"}, {}):
            for metodo, camino in caballeriza.RUTAS:
                if metodo == "POST":
                    with self.subTest(cabeceras=cabeceras, camino=camino):
                        codigo, cuerpo = irma.pedir("POST", camino, cabeceras, id="1", correo=SAUL, clave=CLAVES[SAUL],
                                                    actual=CLAVES[IRMA], nueva="otra", codigo="x")
                        self.assertEqual(codigo, 403)
        self.assertEqual(self.datos_guardados(), antes)
        self.assertEqual(irma.pedir("GET", "/gastos", {"Sec-Fetch-Site": "cross-site"})[0], 200)

    def test_un_pedido_propio_pasa(self):
        for cabeceras in ({"Sec-Fetch-Site": "same-origin"}, {"Origin": caballeriza.SITIO}):
            with self.subTest(cabeceras=cabeceras):
                self.servidor = caballeriza.Servidor()
                irma = self.adentro()
                self.assertEqual(irma.pedir("POST", "/autorizar", cabeceras, id="1")[0], 200)
                self.assertEqual(irma.pedir("GET", "/gastos")[1], [("Herraje de Tormenta", "autorizado")])
```

| Falla | La que la nota |
| --- | --- |
| `/autorizar` sigue siendo `GET` | `test_un_get_no_cambia_nada` |
| Se comprueba solo en `/autorizar` | `test_un_pedido_de_otro_sitio_no_pasa`, en las otras rutas |
| Se acepta `same-site` | `test_un_pedido_de_otro_sitio_no_pasa` |
| Se acepta sin ninguna cabecera | `test_un_pedido_de_otro_sitio_no_pasa` |

**El objetivo 5 queda en «logrado»** si estas tres pruebas pasan con tu programa, si la comprobación está en un solo lugar y si las tuyas notan las cuatro fallas de la tabla y comprueban que un pedido propio pasa.

## 6. Cómo seguir

- **<!-- con-niveles Todos los objetivos de tu versión--><!-- sin-niveles -->Los cinco objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que le toca. Si necesitaste copiar la solución, cerrala y volvé a escribirla otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su caso como prueba y correlo con los dos programas. Vale lo que da.

> **Fuente:** el caso, el programa, la solución y las pruebas son propios. Los resultados salen de correrlos con Python 3.14. La respuesta igual para todas las cuentas y la espera, de [Authentication](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html); el enlace de un solo uso, de [Forgot Password](https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html); comparar de dónde sale el pedido, de [Cross-Site Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html); las tres de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los atributos de la cookie, de [Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie), de colaboradores de MDN, [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/deed.es). Cambios: resumen con palabras propias.
