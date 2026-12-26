"""Lo que el revisor le pide a la aplicación. No lo abras antes de terminar: resuelve la práctica.
What the checker asks of the application. Don't open it before you finish: it solves the practice.

Se importa desde la carpeta que se revisa: app, base y sesiones son los de esa carpeta.
"""
import importlib.util
import re
import sqlite3
from contextlib import closing
from datetime import datetime, timedelta, timezone
from pathlib import Path

INICIAL = Path(__file__).resolve().parent / "inicial"


def paquetes(ruta):
    return set(re.findall(r"^([\w.-]+)\s*[=<>~!]=", ruta.read_text(encoding="utf-8").lower(), re.M))


def clase(cual):
    # El apoyo de la versión inicial, aunque el tuyo haya cambiado. Importa tu app, tu base y tus sesiones.
    spec = importlib.util.spec_from_file_location("apoyo_del_revisor", INICIAL / "apoyo.py")
    apoyo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(apoyo)
    Caso = apoyo.Caso

    class A(Caso):
        def test(self):
            propio, ajeno = self.poner("Reja que chirría", estado="en_curso"), self.poner("Timbre mudo", de="omar")
            vera = self.como("vera")
            for cliente in (vera, self.como("taller")):
                r = cliente.get(f"/arreglos/{propio}/resumen")
                self.assertTrue(r.status_code == 200 and "Reja que chirría" in r.text and "en_curso" in r.text
                                and len(r.text.strip().splitlines()) == 1 and r.mimetype == "text/plain",
                                "el resumen no le llega, en una línea de texto, a quien puede ver el arreglo"
                                " / the summary doesn't reach, in one line of text, whoever can see the repair")
            self.assertEqual(vera.get(f"/arreglos/{ajeno}/resumen").status_code, 404,
                             "alguien ve por ahí algo que no puede ver / someone sees there something they can't see")
            self.assertEqual(vera.get("/arreglos/999/resumen").status_code, 404,
                             "un arreglo que no existe no da 404 / a repair that doesn't exist doesn't give a 404")
            self.assertEqual(self.app.test_client().get(f"/arreglos/{propio}/resumen").status_code, 303,
                             "sin sesión no lleva a entrar / with no session it doesn't lead to signing in")

    class B(Caso):
        def test(self):
            numero = self.poner("Reja que chirría", creado_en="2026-11-07 16:42:00")
            vera = self.como("vera")
            lista = vera.get("/arreglos").text
            self.assertTrue("2026-11-07" in lista and "16:42" not in lista,
                            "la lista no muestra solo el día / the list doesn't show only the day")
            self.assertIn("16:42", vera.get(f"/arreglos/{numero}").text,
                          "la página del arreglo perdió la hora / the repair's page lost the time")
            de_mas = ('name="sector"' in lista or "Reja que chirría" not in vera.get("/arreglos?sector=Garaje").text
                      or paquetes(Path("requirements.txt")) - paquetes(INICIAL / "requirements.txt")
                      or any("dateutil" in p.read_text(encoding="utf-8") for p in Path(".").glob("*.py")
                             if not p.name.startswith("test")))
            self.assertFalse(de_mas, "todavía hay algo que nadie pidió / there's still something nobody asked for")

    class C(Caso):
        def test(self):
            viejo = self.poner("v" * 75)
            vera = self.como("vera")
            envio = {"detalle": "", "sector": "Patio"}
            self.assertTrue(vera.post("/arreglos", data={**envio, "titulo": "b" * 60}).status_code == 303
                            and vera.post("/arreglos", data={**envio, "titulo": "b" * 61}).status_code == 422
                            and len(self.guardados()) == 2, "el máximo no es 60 / the maximum isn't 60")
            self.assertIn('maxlength="60"', vera.get("/arreglos/nuevo").text,
                          "el formulario dice otra cosa / the form says something else")
            self.assertIn("v" * 75, vera.get(f"/arreglos/{viejo}").text,
                          "un título viejo no se ve entero / an old title isn't shown whole")

    class D(Caso):
        def test(self):
            vera, otra = self.como("vera"), self.como("vera")
            token = vera.get_cookie("sesion").value
            self.assertIn("Saliste.", vera.post("/salir", follow_redirects=True).text,
                          "no aparece el aviso / the notice doesn't show")
            self.assertIsNone(vera.get_cookie("sesion"), "la cookie sigue en el navegador / the cookie is still in the browser")
            self.assertEqual(self.con_token(token).get("/arreglos").status_code, 303,
                             "salir ya no hace todo lo que hacía / signing out no longer does everything it did")
            self.assertEqual(otra.get("/arreglos").status_code, 200,
                             "salir cerró también otra sesión / signing out also closed another session")
            self.assertNotIn("Saliste.", self.app.test_client().get("/entrar").text,
                             "el aviso sale aunque nadie haya salido / the notice shows even if nobody signed out")

    class Cambio(Caso):
        FECHA = "2026-01-05 10:00:00"

        def guardar(self, numero, estado, quien="taller", **mas):
            return self.como(quien).post(f"/arreglos/{numero}/estado", data={"estado": estado, **mas}).status_code

        def cerrado(self, fecha):
            numero = self.poner("Reja que chirría", estado="cerrado")
            self.sql("UPDATE arreglos SET estado = 'cerrado', cerrado_en = ? WHERE id = ?", fecha, numero)
            return numero

        def pagina(self, numero, quien="vera"):
            r = self.como(quien).get(f"/arreglos/{numero}")
            self.assertEqual(r.status_code, 200, "la página del arreglo no anda / the repair's page doesn't work")
            return r.text

        def test_anota(self):
            for desde in ("nuevo", "en_curso"):
                numero = self.poner("Reja que chirría", estado=desde)
                self.assertEqual(self.guardar(numero, "cerrado", cerrado_en="1999-01-01 00:00:00"), 303,
                                 "mantenimiento no puede cerrar / maintenance can't close")
                fecha = self.leer(numero)["cerrado_en"]
                try:
                    anotada = datetime.strptime(fecha or "", "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
                except ValueError:
                    anotada = None
                self.assertTrue(anotada and abs(datetime.now(timezone.utc) - anotada) < timedelta(minutes=2),
                                "al cerrar no queda la fecha de ese momento, en UTC y con la forma de creado_en"
                                " / closing doesn't leave that moment's date, in UTC and in creado_en's form")
                self.assertIn(fecha, self.pagina(numero), "la página no muestra la fecha de cierre / the page doesn't show the closing date")

        def test_no_pisa(self):
            for fecha in (self.FECHA, None):
                numero = self.cerrado(fecha)
                self.assertEqual(self.guardar(numero, "cerrado"), 303, "guardar «cerrado» otra vez falla / saving “cerrado” again fails")
                self.assertEqual(self.leer(numero)["cerrado_en"], fecha,
                                 "guardar «cerrado» otra vez cambia la fecha, o inventa una que no se sabe"
                                 " / saving “cerrado” again changes the date, or makes up one that isn't known")

        def test_reabrir(self):
            for estado in ("nuevo", "en_curso"):
                numero = self.cerrado(self.FECHA)
                self.assertEqual(self.guardar(numero, estado), 303, "no se puede reabrir / it can't be reopened")
                self.assertEqual((self.leer(numero)["estado"], self.leer(numero)["cerrado_en"]), (estado, None),
                                 "al reabrir queda la fecha / the date stays after reopening")
            numero = self.poner("Reja que chirría")
            self.guardar(numero, "en_curso")
            self.assertIsNone(self.leer(numero)["cerrado_en"], "se anota una fecha sin cerrar / a date is recorded without closing")

        def test_quien(self):
            propio, ajeno = self.poner("Reja que chirría"), self.poner("Timbre mudo", de="omar")
            self.assertEqual((self.guardar(propio, "cerrado", "vera"), self.guardar(ajeno, "cerrado", "vera")), (403, 404),
                             "cambió quién puede cerrar / who can close has changed")
            for numero in (propio, ajeno):
                self.assertEqual((self.leer(numero)["estado"], self.leer(numero)["cerrado_en"]), ("nuevo", None),
                                 "un pedido rechazado cambió la base / a rejected request changed the database")
            self.assertEqual(self.guardar(propio, "roto"), 422, "un estado que no existe se acepta / a state that doesn't exist is accepted")
            self.assertIsNone(self.leer(propio)["cerrado_en"], "un pedido rechazado cambió la base / a rejected request changed the database")

        def test_no_se_sabe(self):
            texto = self.pagina(self.cerrado(None))
            fechas = set(re.findall(r"\d{4}-\d\d-\d\d", texto))
            self.assertTrue("sin fecha" in texto.lower() and "None" not in texto and fechas == {"2026-12-02"},
                            "un cerrado de antes no dice «sin fecha», o muestra otra cosa"
                            " / one closed before doesn't say “sin fecha”, or shows something else")
            self.assertIn(self.FECHA, self.pagina(self.cerrado(self.FECHA)),
                          "la página no muestra la fecha de cierre / the page doesn't show the closing date")
            abierto = self.pagina(self.poner("Reja que chirría"))
            self.assertTrue("None" not in abierto and "sin fecha" not in abierto.lower(),
                            "uno que no se cerró habla de su cierre como si faltara un dato"
                            " / one that wasn't closed talks about its closing as if something were missing")

    return {"a": A, "b": B, "c": C, "d": D, "cambio": Cambio}[cual]


def sabotear(cual):
    """Envuelve create_app: después de cada cambio de estado, rompe una regla en la base.
    Así se prueban las pruebas sin saber cómo está escrito el código."""
    import app as modulo
    from flask import g, request
    original = modulo.create_app

    def create_app(config=None):
        nueva = original(config)

        def fila():
            m = re.fullmatch(r"/arreglos/(\d+)/estado", request.path)
            if request.method != "POST" or not m:
                return None
            with closing(sqlite3.connect(nueva.config["DATABASE"])) as con:
                return con.execute("SELECT id, estado, cerrado_en FROM arreglos WHERE id = ?", (int(m[1]),)).fetchone()

        def mirar():
            g.previa = fila()

        nueva.before_request_funcs.setdefault(None, []).insert(0, mirar)

        @nueva.after_request
        def romper(respuesta):
            antes, ahora = g.get("previa"), fila()
            if not antes or not ahora:
                return respuesta
            ya = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
            bien = respuesta.status_code == 303
            nuevo = {}
            if cual == "no-anota" and bien and antes[1] != "cerrado" == ahora[1]:
                nuevo = {"cerrado_en": None}
            elif cual == "pisa" and bien and antes[1] == ahora[1] == "cerrado":
                nuevo = {"cerrado_en": ya}
            elif cual == "no-borra" and bien and antes[1] == "cerrado" != ahora[1]:
                nuevo = {"cerrado_en": antes[2] or ya}
            elif cual == "permite" and respuesta.status_code == 403:
                estado = request.form.get("estado", "")
                nuevo = {"estado": estado, "cerrado_en": ya if estado == "cerrado" else None}
                respuesta.status_code = 303
            with closing(sqlite3.connect(nueva.config["DATABASE"])) as con:
                for columna, valor in nuevo.items():
                    con.execute(f"UPDATE arreglos SET {columna} = ? WHERE id = ?", (valor, antes[0]))
                con.commit()
            return respuesta

        return nueva

    modulo.create_app = create_app
