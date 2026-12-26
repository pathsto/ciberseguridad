from werkzeug.security import generate_password_hash

import sesiones
from apoyo import Caso

ENVIO = {"titulo": "Portón que no cierra", "detalle": "Queda abierto.", "sector": "Garaje"}


class PruebasDeArreglos(Caso):
    def test_lista(self):
        self.poner("Luz quemada", creado_en="2026-12-01 08:00:00")
        self.poner("Canilla que gotea", creado_en="2026-12-02 18:25:00")
        self.poner("Baldosa floja", de="omar")
        pagina = self.como("vera").get("/arreglos").text
        self.assertLess(pagina.index("Canilla que gotea"), pagina.index("Luz quemada"))
        self.assertIn("2026-12-02", pagina)
        self.assertNotIn("Baldosa floja", pagina)

    def test_lista_de_mantenimiento(self):
        self.poner("Luz quemada")
        self.poner("Baldosa floja", de="omar")
        pagina = self.como("taller").get("/arreglos").text
        self.assertIn("Luz quemada", pagina)
        self.assertIn("Baldosa floja", pagina)

    def test_envio_valido(self):
        respuesta = self.como("vera").post("/arreglos", data=ENVIO)
        self.assertEqual(respuesta.status_code, 303)
        fila = self.guardados()[0]
        self.assertEqual({campo: fila[campo] for campo in ENVIO}, ENVIO)
        self.assertEqual((fila["estado"], fila["creado_por"]), ("nuevo", 1))

    def test_titulo_largo(self):
        vera = self.como("vera")
        self.assertEqual(vera.post("/arreglos", data={**ENVIO, "titulo": "a" * 80}).status_code, 303)
        self.assertEqual(vera.post("/arreglos", data={**ENVIO, "titulo": "a" * 81}).status_code, 422)
        self.assertEqual(len(self.guardados()), 1)

    def test_sector_que_no_existe(self):
        respuesta = self.como("vera").post("/arreglos", data={**ENVIO, "sector": "Azotea"})
        self.assertEqual(respuesta.status_code, 422)
        self.assertIn("Portón que no cierra", respuesta.text)
        self.assertEqual(self.guardados(), [])

    def test_detalle(self):
        propio, ajeno = self.poner("Canilla que gotea"), self.poner("Baldosa floja", de="omar")
        vera = self.como("vera")
        self.assertIn("Canilla que gotea", vera.get(f"/arreglos/{propio}").text)
        self.assertEqual(vera.get(f"/arreglos/{ajeno}").status_code, 404)
        self.assertEqual(vera.get("/arreglos/99").status_code, 404)

    def test_cambiar_estado(self):
        numero = self.poner("Canilla que gotea")
        respuesta = self.como("taller").post(f"/arreglos/{numero}/estado", data={"estado": "en_curso"})
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(self.leer(numero)["estado"], "en_curso")

    def test_quien_vive_no_cambia_el_estado(self):
        numero = self.poner("Canilla que gotea")
        respuesta = self.como("vera").post(f"/arreglos/{numero}/estado", data={"estado": "cerrado"})
        self.assertEqual(respuesta.status_code, 403)
        self.assertEqual(self.leer(numero)["estado"], "nuevo")

    def test_entrar(self):
        self.sql("UPDATE personas SET hash_clave = ? WHERE usuario = 'vera'", generate_password_hash("una de prueba"))
        cliente = self.app.test_client()
        self.assertEqual(cliente.get("/arreglos").status_code, 303)
        self.assertEqual(cliente.post("/entrar", data={"usuario": "vera", "clave": "otra"}).status_code, 422)
        self.assertEqual(cliente.post("/entrar", data={"usuario": "vera", "clave": "una de prueba"}).status_code, 303)
        self.assertEqual(cliente.get("/arreglos").status_code, 200)

    def test_salir(self):
        vera = self.como("vera")
        token = vera.get_cookie(sesiones.COOKIE).value
        self.assertEqual(vera.get("/arreglos").status_code, 200)
        respuesta = vera.post("/salir")
        self.assertEqual(respuesta.status_code, 303)
        self.assertEqual(vera.get("/arreglos").status_code, 303)
        self.assertEqual(self.con_token(token).get("/arreglos").status_code, 303)
