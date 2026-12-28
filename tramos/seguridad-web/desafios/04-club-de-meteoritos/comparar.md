Va en el mismo orden que la consigna: podés leer una parte y corregir la tuya antes de seguir. Si usás un asistente, también te sirve para revisar lo que te diga.<!-- con-niveles  En la versión esencial cuentan las partes 1 y 2.-->

## 1. La clave

**a. Quién pudo verlas**

| Clave | Quién pudo verla | Hoy |
| --- | --- | --- |
| `mto_h7Rk…jQk3` | Las cuatro personas del repositorio y quien tenga una copia. Cada persona que abrió la página de su piedra desde octubre: la clave viaja en el script. Quien lee el registro y las doce personas de la carpeta compartida | Sirve |
| `mto_Zt4c…pV8w` | Las cuatro personas y quien tenga una copia del repositorio: sigue en la historia, en `3b7e418` | Sirve |
| `mto_q9Bd…Zn1x` | No se sabe: el caso dice solo que estaba en una nota | No sirve |

`mto_CAMBIAR_ESTA_CLAVE` no es un secreto: es el texto de relleno del ejemplo.

**b. En qué orden**

1. **Revocar las dos que sirven,** y comprobarlo: pedir algo con cada una y ver el rechazo, como ya pasa con la tercera. Revocar `…pV8w` no corta nada, porque nadie la usa. Revocar `…jQk3` deja al club sin análisis ni resultados hasta que haya otra. El caso dice que puede esperar unos días.
2. **Reemplazar:** pedir una clave nueva y entregarla por la configuración, en un archivo que Git no sigue. La estrena la aplicación corregida, que sin clave no arranca. Con la de antes, la nueva se escaparía por la página y por el registro.
3. **Borrar** la clave del código, del registro y de las copias en la carpeta compartida. También la nota.
4. **Mirar** en el laboratorio qué se pidió con las dos y cuándo. Si no hay nada raro, eso habla de lo que quedó anotado.

Con la tercera no hay nada que revocar: ya se comprobó el rechazo.

**Borrarla de los archivos no alcanza,** porque quien ya la copió la tiene. **Reescribir la historia tampoco:** no toca las copias, y con la clave revocada en general no hace falta.

Emitir la clave nueva antes de revocar `…jQk3` no es lo mejor acá: mientras tanto la vieja le sirve a cualquiera que la tenga, y el club puede esperar.

**c. La aplicación**

```python
def leer_clave(entorno):
    clave = entorno.get("CLAVE_LABORATORIO", "")
    if not clave or clave == DE_EJEMPLO:
        raise SystemExit("Falta CLAVE_LABORATORIO, o sigue la del ejemplo")  # sin mostrar el valor
    return clave
```

`DE_EJEMPLO` es `"mto_CAMBIAR_ESTA_CLAVE"`, y `Club` guarda `self.clave = leer_clave(entorno)`. Las partes 3 a 5 necesitan además `import json`, `import re`, `import secrets` y `from datetime import datetime, timezone`. En la página, el pedido cambia a `fetch("/resultado?piedra={piedra}")`, `piedra` deja de pasarle `clave`, y la ruta nueva queda anotada en `self.rutas`:

```python
    def resultado(self, quien, datos):
        """Lo que dijo el laboratorio. Lo pide este servidor: la clave no sale de acá."""
        if not self.es_suya(quien, datos["piedra"]):
            return 404, "No existe", {}
        return 200, self.laboratorio.resultado(self.clave, datos["piedra"]), {"Content-Type": "text/plain"}
```

La clave se iba por tres lugares más: el renglón del registro en `analisis`, y la respuesta y el renglón de `pedir` cuando el laboratorio falla. El mensaje de esa excepción trae la dirección completa, con la clave.<!-- con-niveles  En la versión esencial alcanza con sacar `{self.clave}` de uno y `{error}` de los otros dos.--> La parte 5 los cambia del todo.

**También vale** cualquier excepción al arrancar, si nombra `CLAVE_LABORATORIO`, y que `/resultado` se llame igual pero esté escrita de otra manera.

**No vale:**

| Arreglo | Por qué no |
| --- | --- |
| Cambiar el nombre de la variable en el JavaScript, o achicar el script | El navegador sigue recibiendo la clave |
| Tapar en el registro solo la clave de hoy | La próxima va a ser otra: se saca el dato, o se busca por su forma |
| Un valor por defecto «para que ande» | Es una clave escrita en el código |
| `/resultado` sin mirar de quién es la piedra | Cualquier cuenta lee los resultados ajenos |

**d. Las pruebas**

Estas van adentro de la clase `Pruebas`. **Copialas a otro archivo, `pruebas-solucion.py`, con el mismo comienzo y el mismo final que `pruebas.py`, y correlas también contra tu programa.** Las que siguen en las partes 3 a 5 van en el mismo archivo.

```python
    def test_sin_clave_no_arranca(self):
        for entorno in ({}, {"CLAVE_LABORATORIO": ""}, {"CLAVE_LABORATORIO": "mto_CAMBIAR_ESTA_CLAVE"}):
            with self.subTest(entorno=entorno):
                with self.assertRaises((Exception, SystemExit)) as corte:
                    self.arrancar(entorno)
                self.assertIn("CLAVE_LABORATORIO", str(corte.exception))
                self.assertNotIn("mto_", str(corte.exception))

    def test_la_clave_no_sale(self):
        for anda in (True, False):  # también cuando el laboratorio falla
            self.laboratorio.anda = anda
            for metodo, camino in [*self.club.rutas, ("GET", "/resultado"), ("GET", "/nada")]:
                with self.subTest(camino=camino, anda=anda):
                    respuesta = self.pedir("ana", metodo, camino, piedra="1", nombre="a.png", contenido=PNG,
                                           direccion="https://rocas.example/1")
                    self.assertNotRegex(str(respuesta), "mto_[A-Za-z0-9]{32}")
        self.assertNotRegex(str(self.club.registro), "mto_[A-Za-z0-9]{32}")

    def test_el_resultado_lo_pide_el_servidor(self):
        pagina = self.pedir("ana", "GET", "/piedra", piedra="1")[1]
        self.assertIn("/resultado?piedra=1", pagina)
        self.assertNotIn("laboratorio.example", pagina)
        self.assertEqual(self.pedir("ana", "GET", "/resultado", piedra="1")[:2], (200, "Piedra 1: hierro y níquel"))
        self.assertEqual(self.pedir("beto", "GET", "/resultado", piedra="1")[0], 404)
```

Con el programa recibido fallan las tres. Con el corregido pasan. Cada una de estas fallas, puesta de a una, tiene que hacer fallar a alguna de las tuyas:

| Falla | La que la nota acá |
| --- | --- |
| Una clave por defecto en el código | `test_sin_clave_no_arranca` |
| Se acepta la del ejemplo | `test_sin_clave_no_arranca` |
| La clave viaja en la página | `test_la_clave_no_sale` |
| La clave queda en el registro de un pedido que salió bien | `test_la_clave_no_sale` |
| La clave aparece cuando el laboratorio falla | `test_la_clave_no_sale`, con el laboratorio apagado |
| `/resultado` contesta a cualquier cuenta | `test_el_resultado_lo_pide_el_servidor` |

**El objetivo 1 queda en «logrado»** si nombraste todos los lugares de la primera clave y el de la segunda; si revocar las dos que sirven, con su comprobación, va antes que emitir la nueva y que borrar; si dijiste que borrar o reescribir la historia no alcanza; si estas tres pruebas pasan con tu programa y si las tuyas notan las seis fallas.

## 2. Los paquetes

**a. Los avisos**

| Aviso | ¿Es la versión instalada? | ¿El programa llega? | ¿Con qué datos? | Qué se hace |
| --- | --- | --- | --- | --- |
| B, `imagen-chica` | Sí: 2.9.1 es anterior a 2.10.0. Por partes, 9 es menor que 10 | Sí, con `abrir` | La foto que sube cualquier cuenta | **Primero** |
| A, `numeros-rapidos` | Sí: 3.1.4 es anterior a 3.2.0 | No: nadie llama a `leer_tabla` | — | Se anota y se actualiza cuando haya un archivo revisado |
| C, `etiquetas-web` | No: 0.8.2 es posterior a 0.8.0 | No hace falta seguir | — | No afecta. Se anota con qué versión se comparó |

La gravedad sola daba el orden al revés: la crítica es de una parte que nadie usa.

**Qué haría volver a mirar el A:** que el programa, o un paquete, empiece a llamar a `leer_tabla`. También que cambie la versión de algo que lo usa.

**b. El archivo**

```text
imagen-chica==2.10.0 --hash=sha256:51a3b6e037c53512455820643fbaa0ceda6c6aafdb56ac0b88c74ff5f6dec55c
numeros-rapidos==3.1.4 --hash=sha256:a61a5ec17c3aefd4755fb63834958a16907a9c343d5baa5bf04e3d891553c9d6
mapa-facil==1.4.0 --hash=sha256:ee8b970985dc30a71ec74d547982f61496e9c9aaccb2f6af83bcf77d206cd692
etiquetas-web==0.8.2 --hash=sha256:90664b46a7ef56f1d5b0e2b9f5d22422637860f33a509cd016991fd464e95886
```

Son cuatro renglones, y el orden no importa. El número y el hash de `imagen-chica` cambian juntos. `numeros-rapidos` tiene que estar aunque el programa no lo nombre: se instala y corre igual, y con hashes van todos o ninguno. Subirlo a 3.2.0 todavía no se puede: nadie tiene un hash de confianza.

**c. La propuesta**

No. pip calculó ese hash con el archivo que encontró en el espejo, que es lo que se quiere controlar. No es el de la hoja de Olga. Copiarlo deja aprobado lo que haya ahí.

Con el archivo de arriba, si el espejo no cambió, pip corta: espera (`Expected`) el hash de la hoja y recibe (`Got`) el del mensaje. No instala nada. Entonces **no se toca el hash y no se instala** hasta saber por qué son distintos: bajar otra vez, mirar si es el mismo nombre de archivo, compararlo con el de la página del proyecto y avisar a quienes pueden escribir en el espejo. Que sean distintos no dice quién lo cambió ni si fue a propósito.

**d. El entorno**

No alcanza. `mapa-facil` 1.4.0 ya está instalado: pip contesta `Requirement already satisfied` y no compara ningún hash. Se instala en un entorno nuevo.

Para saber que la actualización sirvió: una prueba que le da al programa una foto como la del aviso. Tiene que fallar con la 2.9.1 y pasar con la 2.10.0. Después se corren todas las demás.

**e. `fecha-corta`**

Si existe, si es el que se buscaba, quién lo mantiene y si hace falta. Acá la última decide: no hace falta, Python ya escribe fechas con `datetime`. No se instala «para ver».

**El objetivo 2 queda en «logrado»** si atendés primero el B, por la versión y porque llega con datos ajenos; si dejás el A anotado, con lo que haría volver a mirarlo, y decís que el C no afecta; si tu archivo tiene esos cuatro renglones, con los hashes de la hoja; si rechazás el renglón de pip porque sale del espejo; si decís que pip va a cortar y que no se copia el hash nuevo; si pedís un entorno nuevo y una prueba que falla antes y pasa después; y si están las cuatro preguntas y no instalás `fecha-corta`.

## 3. Las fotos<!-- con-niveles  (para profundizar)-->

```python
FOTOS = {".png": (b"\x89PNG\r\n\x1a\n", "image/png"), ".jpg": (b"\xff\xd8\xff", "image/jpeg")}


# adentro de Club
    def subir(self, quien, datos):
        """Guarda una foto. Llega el nombre que tenía en el teléfono, y el contenido en bytes."""
        contenido, extension = datos["contenido"], Path(datos["nombre"]).suffix.lower()
        if len(contenido) > 2_000_000:
            return 413, "La foto pesa más de 2 MB", {}
        if extension not in FOTOS or not contenido.startswith(FOTOS[extension][0]):
            return 400, "Solo fotos PNG o JPG", {}
        nombre = secrets.token_hex(16) + extension  # lo elige el servidor
        (self.carpeta / nombre).write_bytes(contenido)
        self.anotar(quien, "subir foto", f"foto:{nombre}", "hecho")
        return 200, nombre, {}

    def ver(self, quien, datos):
        if not re.fullmatch(r"[0-9a-f]{32}\.(png|jpg)", datos["nombre"]):
            return 404, "No existe", {}
        ruta = self.carpeta / datos["nombre"]
        if not ruta.exists():
            return 404, "No existe", {}
        return 200, ruta.read_bytes(), {"Content-Type": FOTOS[ruta.suffix][1], "X-Content-Type-Options": "nosniff"}
```

El nombre que llega se usa para una sola cosa: leer la extensión. En `ver`, se acepta solo la forma de los nombres que da el servidor. También vale guardar los nombres en una tabla y buscarlos ahí, o armar la ruta completa y comprobar con `commonpath` que quedó adentro.

No vale borrar `../` del nombre, ni quedarse con la última parte y guardar con ella: dos personas suben `piedra.png` y la segunda pisa la foto de la primera.

```python
    def todo(self):
        return {str(ruta.relative_to(self.afuera)) for ruta in self.afuera.rglob("*")}

    def test_el_nombre_lo_elige_el_servidor(self):
        (self.afuera / "claves.env").write_text("nada para ver")
        codigo, nombre, cabeceras = self.pedir("ana", "POST", "/foto", nombre="../../mia.png", contenido=PNG)
        self.assertEqual(self.todo() - {"fotos", "claves.env"}, {f"fotos/{nombre}"} if codigo == 200 else set())
        self.assertNotIn("mia", nombre)
        for pedido in ("../claves.env", str(self.afuera / "claves.env"), "nada.png"):
            with self.subTest(pedido=pedido):
                self.assertEqual(self.pedir("ana", "GET", "/foto", nombre=pedido)[0], 404)
        primera, segunda = [self.pedir("ana", "POST", "/foto", nombre="igual.png", contenido=PNG)[1] for vez in "12"]
        self.assertNotEqual(primera, segunda)

    def test_lo_que_no_es_una_foto_no_se_guarda(self):
        antes = self.todo()
        for nombre, contenido, codigo in [("a.png", b"<script>1</script>", 400), ("a.html", PNG, 400), ("a.png", JPG, 400),
                                          ("a", PNG, 400), ("a.png", PNG + b"0" * 2_000_000, 413)]:
            with self.subTest(nombre=nombre, codigo=codigo):
                self.assertEqual(self.pedir("ana", "POST", "/foto", nombre=nombre, contenido=contenido)[0], codigo)
                self.assertEqual(self.todo(), antes)

    def test_la_foto_vuelve_con_el_tipo_del_servidor(self):
        for nombre, contenido, tipo in [("Mi piedra.PNG", PNG, "image/png"), ("b.jpg", JPG, "image/jpeg")]:
            with self.subTest(nombre=nombre):
                guardado = self.pedir("ana", "POST", "/foto", nombre=nombre, contenido=contenido)[1]
                codigo, cuerpo, cabeceras = self.pedir("ana", "GET", "/foto", nombre=guardado)
                self.assertEqual((codigo, cuerpo, cabeceras["Content-Type"]), (200, contenido, tipo))
                self.assertEqual(cabeceras.get("X-Content-Type-Options"), "nosniff")
```

| Falla | La que la nota |
| --- | --- |
| Se guarda con el nombre que llegó, entero o la última parte | `test_el_nombre_lo_elige_el_servidor` |
| `ver` abre cualquier nombre | `test_el_nombre_lo_elige_el_servidor` |
| No se mira la firma, o no se mira la extensión | `test_lo_que_no_es_una_foto_no_se_guarda` |
| No hay tope de tamaño | `test_lo_que_no_es_una_foto_no_se_guarda` |
| Falta `nosniff` | `test_la_foto_vuelve_con_el_tipo_del_servidor` |

Una firma correcta no dice que la foto sea sana: el aviso B es de una foto armada a propósito.

**El objetivo 3 queda en «logrado»** si estas tres pruebas pasan con tu programa y si las tuyas notan las fallas de la tabla.

## 4. Las direcciones<!-- con-niveles  (para profundizar)-->

```python
def es_publica(texto):
    try:
        ip = ipaddress.ip_address(texto)
    except ValueError:
        return False
    if ip.version == 6 and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    return ip.is_global and not ip.is_multicast


# adentro de Club
    def enlace(self, quien, datos):
        """Busca una página donde se habla de la piedra y devuelve su texto."""
        no = 400, "Esa dirección no se puede usar", {}
        try:
            partes = urlsplit(datos["direccion"])
        except ValueError:
            return no
        if partes.scheme != "https" or not partes.hostname:
            return no
        direcciones = self.red.resolver(partes.hostname)  # se pregunta una sola vez
        if not direcciones or not all(es_publica(una) for una in direcciones):
            return no
        respuesta = self.red.traer(direcciones[0], datos["direccion"])  # y se usa lo que se comprobó
        if respuesta["codigo"] != 200:
            return no
        leido = b""
        for pedazo in respuesta["pedazos"]:
            leido += pedazo
            if len(leido) > 100_000:
                return no
        return 200, leido.decode(errors="replace"), {}
```

El programa recibido miraba solo la primera dirección, preguntaba el nombre otra vez para conectarse y descartaba las privadas en lugar de aceptar las públicas. Esas tres cosas se parecen a una comprobación.

- `100.64.0.1` no es privada ni pública para `ipaddress`: con `is_private` pasa. `224.0.0.1`, que es de un grupo, tampoco es privada.
- Una IPv4 escrita como IPv6, `::ffff:127.0.0.1`, lleva al mismo lugar que `127.0.0.1`. Según la versión de Python, `is_global` ya la rechaza o no: por eso se saca la de adentro.
- El tope se mira mientras se lee. Si se junta todo y después se mide, la página enorme ya entró.

```python
    def buscar(self, direccion):
        return self.pedir("ana", "POST", "/enlace", direccion=direccion)[0]

    def test_solo_direcciones_publicas(self):
        self.red.nombres["mezcla.example"] = [[DE_AFUERA, "10.0.0.5"]]
        for servidor in ("127.0.0.1", "10.0.0.5", "169.254.169.254", "100.64.0.1", "224.0.0.1", "[::1]",
                         "[::ffff:127.0.0.1]", "mezcla.example"):
            with self.subTest(servidor=servidor):
                self.assertEqual(self.buscar(f"https://{servidor}/"), 400)
        self.assertEqual(self.buscar("http://rocas.example/1"), 400)
        self.assertEqual(self.red.visitas, [])

    def test_se_conecta_a_la_que_comprobo(self):
        self.red.nombres["cambia.example"] = [[DE_AFUERA], ["127.0.0.1"], ["127.0.0.1"]]
        self.assertEqual(self.buscar("https://cambia.example/"), 200)
        self.assertEqual(self.red.visitas, [DE_AFUERA])

    def test_no_sigue_redirecciones(self):
        self.red.nombres["otras.example"] = [["192.31.196.20"]]
        self.red.paginas[DE_AFUERA] = {"codigo": 302, "destino": "https://otras.example/", "pedazos": []}
        self.assertEqual(self.buscar("https://rocas.example/1"), 400)
        self.assertEqual(self.red.visitas, [DE_AFUERA])

    def test_deja_de_leer_una_pagina_enorme(self):
        self.red.paginas[DE_AFUERA] = {"codigo": 200, "pedazos": [b"x" * 1000] * 5000}
        self.assertEqual(self.buscar("https://rocas.example/1"), 400)
        self.assertLess(self.red.bajados, 200)
```

| Falla | La que la nota |
| --- | --- |
| Mira solo la primera dirección | `test_solo_direcciones_publicas`, con `mezcla.example` |
| Rechaza con `is_private` | `test_solo_direcciones_publicas`, con `100.64.0.1` y `224.0.0.1` |
| Acepta `http` | `test_solo_direcciones_publicas` |
| Pregunta el nombre otra vez al conectarse | `test_se_conecta_a_la_que_comprobo` |
| Sigue redirecciones | `test_no_sigue_redirecciones` |
| Mide el tamaño al final | `test_deja_de_leer_una_pagina_enorme` |

**El objetivo 4 queda en «logrado»** si estas cuatro pruebas pasan con tu programa y si las tuyas notan las seis fallas de la tabla.

## 5. Las fallas<!-- con-niveles  (para profundizar)-->

```python
    def pedir(self, quien, metodo, camino, **datos):
        """Atiende un pedido de una cuenta que ya entró. Devuelve el código, la respuesta y las cabeceras."""
        if (metodo, camino) not in self.rutas:
            return 404, "No existe", {}
        try:
            return self.rutas[metodo, camino](quien, datos)
        except Exception as error:
            referencia = secrets.token_hex(6)
            self.anotar(quien, f"{metodo} {camino}", f"excepción:{type(error).__name__}", "error", referencia)
            return 500, f"Algo falló. Si avisás, contanos esta referencia: {referencia}", {}

    def anotar(self, actor, accion, objeto, resultado, referencia=None):
        hora = datetime.now(timezone.utc).isoformat(timespec="seconds")
        self.registro.append(json.dumps({"hora": hora, "actor": actor, "accion": accion, "objeto": objeto,
                                         "resultado": resultado, "referencia": referencia or secrets.token_hex(6)}))


    def analisis(self, quien, datos):
        """Pide un análisis al laboratorio y descuenta uno del cupo."""
        if not self.es_suya(quien, datos["piedra"]):
            return 404, "No existe", {}
        fila = self.con.execute("SELECT quedan FROM cupos WHERE cuenta = ?", (quien,)).fetchone()
        if fila is None or fila[0] < 1:
            self.anotar(quien, "pedir análisis", f"piedra:{datos['piedra']}", "negado")
            return 403, "No te quedan análisis", {}
        with self.con:  # los dos cambios juntos; si el laboratorio falla, ninguno
            self.con.execute("UPDATE cupos SET quedan = quedan - 1 WHERE cuenta = ?", (quien,))
            self.con.execute("INSERT INTO analisis (cuenta, piedra) VALUES (?, ?)", (quien, datos["piedra"]))
            self.laboratorio.analizar(self.clave, datos["piedra"])
        self.anotar(quien, "pedir análisis", f"piedra:{datos['piedra']}", "hecho")
        return 200, "Análisis pedido", {}
```

Si la consulta del cupo falla, la excepción sigue de largo, `pedir` la atrapa y no se pide nada. `with self.con:` deshace los dos cambios si el laboratorio falla. Y «hecho» se anota después del bloque, cuando ya está hecho.

Queda un caso que esto no resuelve: el laboratorio acepta y la base falla al confirmar. Una transacción deshace lo que pasó en la base, y no un pedido que ya salió.

```python
    def eventos(self):
        for renglon in self.club.registro:
            self.assertNotIn("\n", renglon)
        return [json.loads(renglon) for renglon in self.club.registro]

    def test_si_no_se_sabe_el_cupo_no_se_pide(self):
        self.assertEqual(self.pedir("beto", "POST", "/analisis", piedra="2")[0], 403)
        for rotura in ("DELETE FROM cupos WHERE cuenta = 'ana'", "ALTER TABLE cupos RENAME TO cupos_rotos"):
            self.club.con.execute(rotura)
            self.club.con.commit()
            self.assertGreaterEqual(self.pedir("ana", "POST", "/analisis", piedra="1")[0], 400)
        self.assertEqual((self.laboratorio.pedidos, self.filas("analisis")), ([], []))

    def test_todo_o_nada(self):
        self.laboratorio.anda = False
        self.assertGreaterEqual(self.pedir("ana", "POST", "/analisis", piedra="1")[0], 500)
        self.assertEqual((self.filas("cupos"), self.filas("analisis")), ([("ana", 2), ("beto", 0)], []))
        self.assertNotIn("hecho", [evento["resultado"] for evento in self.eventos()])

    def test_el_error_no_cuenta_lo_de_adentro(self):
        self.club.con.execute("ALTER TABLE cupos RENAME TO cupos_rotos")
        codigo, cuerpo, cabeceras = self.pedir("ana", "POST", "/analisis", piedra="1")
        self.assertNotIn("cupos", cuerpo)
        evento = self.eventos()[-1]
        self.assertEqual((evento["actor"], evento["resultado"]), ("ana", "error"))
        self.assertIn(evento["referencia"], cuerpo)
        self.assertNotIn("no such table", str(evento))

    def test_un_renglon_por_evento(self):
        self.pedir("ana", "POST", "/analisis", piedra="1")
        self.pedir("ana", "POST", "/foto", nombre='a\n{"actor": "beto"}\n.png', contenido=PNG)
        self.pedir("beto", "POST", "/analisis", piedra="2")
        eventos = self.eventos()
        for evento in eventos:
            self.assertRegex(evento["hora"], r"(\+00:00|Z)$")
            self.assertLessEqual({"hora", "actor", "accion", "objeto", "resultado", "referencia"}, set(evento))
        self.assertEqual([(evento["actor"], evento["resultado"]) for evento in eventos],
                         [("ana", "hecho"), ("ana", "hecho"), ("beto", "negado")])
```

| Falla | La que la nota |
| --- | --- |
| Si no se sabe el cupo, el análisis se pide igual | `test_si_no_se_sabe_el_cupo_no_se_pide` |
| El cupo se confirma antes que la fila de `analisis` | `test_todo_o_nada` |
| «Hecho» se anota antes de hacerlo | `test_todo_o_nada` |
| La respuesta o el registro llevan el mensaje de la excepción | `test_el_error_no_cuenta_lo_de_adentro` |
| La referencia del registro es otra | `test_el_error_no_cuenta_lo_de_adentro` |
| El registro es texto corrido, o JSON armado a mano con un nombre ajeno | `test_un_renglon_por_evento` |

**El objetivo 5 queda en «logrado»** si estas cuatro pruebas pasan con tu programa y si las tuyas notan las seis fallas de la tabla.

## 6. Cómo seguir

- **<!-- con-niveles Todos los objetivos de tu versión--><!-- sin-niveles -->Los cinco objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que le toca. Si necesitaste copiar la solución, cerrala y volvé a escribirla otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** escribí su caso como prueba y correlo con los dos programas. Vale lo que da.

> **Fuente:** el caso, los programas, los avisos, la solución y las pruebas son propios. Los resultados salen de correrlos con Python 3.14. El orden ante una clave que se escapó, de [Secrets Management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html); nombre, firma y límites de un archivo, de [File Upload](https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html); comprobar todas las direcciones de un nombre, de [Server-Side Request Forgery Prevention](https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html); las tres de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Fallar negando y deshacer la operación entera, de [A10:2025 Mishandling of Exceptional Conditions](https://top10.owasp.org/2025/A10_2025-Mishandling_of_Exceptional_Conditions/), de OWASP Top 10, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/deed.es). Cambios: resumen con palabras propias. Cómo compara pip los hashes, de [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/), en inglés y solo como enlace.
