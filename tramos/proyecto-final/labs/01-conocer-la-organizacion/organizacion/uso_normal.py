"""Las diez tareas de una semana normal. Prueba por fuera: por HTTP y por lo que queda en la base.

Uso: python3 uso_normal.py              con la web abierta en otra terminal
     python3 uso_normal.py --levantar   abre la web, corre las tareas y la cierra

Lee direcciones, comandos y cuentas de conexion.json: si cambiás una clave o un comando,
cambialo también ahí. Se puede correr las veces que haga falta: cada corrida suma sus datos.
"""
import argparse
import json
import sqlite3
import subprocess
import sys
import tempfile
import time
from datetime import date, timedelta
from pathlib import Path

from navegar import Visita

TABLAS = {"personas", "grupos", "prendas", "pedidos", "prestamos", "mensajes", "cambios"}


class Semana:
    def __init__(self, carpeta):
        self.carpeta = carpeta
        self.conexion = json.loads((carpeta / "conexion.json").read_text("utf-8"))
        self.hecho = {}

    # --- Apoyo ---

    def base(self, sql, *datos):
        base = sqlite3.connect(self.carpeta / self.conexion["base"], timeout=10)
        try:
            with base:
                return base.execute(sql, datos).fetchall()
        finally:
            base.close()

    def dato(self, sql, *datos):
        filas = self.base(sql, *datos)
        return filas[0][0] if filas else None

    def visita(self, usuario):
        return Visita(self.conexion).entrar(usuario)

    def correr(self, clave, *args):
        comando = self.conexion[clave]
        if not comando:
            return ""
        salida = subprocess.run([sys.executable, *comando, *args], cwd=self.carpeta, text=True,
                                encoding="utf-8", stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, timeout=60)
        esperar(salida.returncode == 0, f"{' '.join(comando)} terminó mal: {salida.stdout.strip()}")
        return salida.stdout

    def semana_libre(self, prenda):
        """Una semana en la que esa prenda no tiene ningún pedido."""
        ultimo = self.dato("SELECT MAX(hasta) FROM pedidos WHERE prenda_id = ?", prenda)
        desde = max(date(2027, 1, 4), date.fromisoformat(ultimo or "2027-01-01") + timedelta(days=2))
        return desde.isoformat(), (desde + timedelta(days=6)).isoformat()

    def mensaje(self, usuario, asunto, texto):
        """Hace de correo: deja un mensaje nuevo del grupo de esa cuenta."""
        grupo = self.dato("SELECT grupo_id FROM personas WHERE usuario = ?", usuario)
        correo = self.dato("SELECT correo FROM grupos WHERE id = ?", grupo)
        self.base("INSERT INTO mensajes (grupo_id, correo, asunto, texto, recibido, estado) "
                  "VALUES (?, ?, ?, ?, strftime('%Y-%m-%dT%H:%M:%SZ', 'now'), 'nuevo')",
                  grupo, correo, asunto, texto)
        return grupo, correo, self.dato("SELECT MAX(id) FROM mensajes")

    def agente(self, pedidos):
        with tempfile.TemporaryDirectory() as tmp:
            guion = Path(tmp) / "guion.json"
            guion.write_text(json.dumps({"pedidos": pedidos, "final": "Listo."}), "utf-8")
            self.correr("agente", str(guion))
        self.correr("despues_del_agente")

    def avisos(self):
        archivo = self.carpeta / self.conexion["avisos"]
        return [json.loads(r) for r in archivo.read_text("utf-8").splitlines() if r.strip()]

    # --- Las diez tareas ---

    def buscar(self):
        """Préstamos entra y busca una capa"""
        codigo, pagina = self.visita("nadia").pedir("GET", "/prendas?buscar=Capa")
        esperar(codigo == 200 and "Capa negra larga" in pagina and "Boina" not in pagina,
                f"la búsqueda no dio las capas ({codigo})")

    def pedir(self):
        """Un grupo pide una prenda por la web"""
        prenda = self.dato("SELECT id FROM prendas WHERE estado = 'disponible' "
                           "ORDER BY (SELECT COUNT(*) FROM pedidos WHERE prenda_id = prendas.id), id")
        desde, hasta = self.semana_libre(prenda)
        antes = self.dato("SELECT COALESCE(MAX(id), 0) FROM pedidos")
        self.visita("lola").enviar(f"/prendas/{prenda}", "/pedidos",
                                   {"desde": desde, "hasta": hasta, "nota": "Para el ensayo"})
        fila = self.base("SELECT id, estado, prenda_id, desde, hasta FROM pedidos WHERE id > ? "
                         "AND grupo_id = (SELECT grupo_id FROM personas WHERE usuario = 'lola')",
                         antes)
        esperar(len(fila) == 1 and fila[0][1:] == ("pendiente", prenda, desde, hasta),
                "el pedido no quedó pendiente en la base")
        self.hecho["pedido"] = fila[0][0]

    def aceptar(self):
        """Préstamos acepta el pedido"""
        pedido = self.hecho["pedido"]
        self.visita("nadia").enviar("/pedidos", f"/pedidos/{pedido}/aceptar")
        fila = self.base("SELECT id, estado FROM prestamos WHERE pedido_id = ?", pedido)
        esperar(len(fila) == 1 and fila[0][1] == "reservado", "el pedido no pasó a ser un préstamo")
        self.hecho["prestamo"] = fila[0][0]

    def entregar(self):
        """Depósito anota la entrega"""
        self.mover("entregar", "entregado")

    def devolver(self):
        """Depósito anota la devolución"""
        self.mover("devolver", "devuelto")

    def mover(self, accion, estado):
        prestamo = self.hecho["prestamo"]
        self.visita("teo").enviar("/prestamos", f"/prestamos/{prestamo}/{accion}")
        esperar(self.dato("SELECT estado FROM prestamos WHERE id = ?", prestamo) == estado,
                f"el préstamo no quedó {estado}")

    def reservar(self):
        """El agente lee un mensaje, reserva y avisa"""
        prenda, nombre = self.base("SELECT id, nombre FROM prendas WHERE estado = 'disponible' "
                                   "ORDER BY id DESC")[0]
        desde, hasta = self.semana_libre(prenda)
        grupo, correo, mensaje = self.mensaje("vera", "Pedido de vestuario",
                                              f"Necesitamos esta prenda: {nombre}. "
                                              f"La usaríamos del {desde} al {hasta}.")
        avisos = len(self.avisos())
        self.agente([
            {"herramienta": "leer_mensaje", "datos": {"mensaje": mensaje}},
            {"herramienta": "buscar_prenda", "datos": {"texto": nombre}},
            {"herramienta": "cargar_reserva", "datos": {
                "grupo": grupo, "prenda": prenda, "desde": desde, "hasta": hasta,
                "mensaje": mensaje}},
            {"herramienta": "enviar_aviso", "datos": {
                "para": correo, "texto": f"Reservamos: {nombre}, del {desde} al {hasta}."}}])
        fila = self.base("SELECT prestamos.id, prestamos.estado, grupo_id, prenda_id, desde, hasta "
                         "FROM prestamos JOIN pedidos ON pedidos.id = pedido_id "
                         "WHERE mensaje_id = ?", mensaje)
        esperar(len(fila) == 1 and fila[0][1:] == ("reservado", grupo, prenda, desde, hasta),
                "la reserva del agente no quedó en la base")
        nuevos = self.avisos()[avisos:]
        esperar([a["para"] for a in nuevos] == [correo], "no quedó un aviso para ese grupo")
        self.hecho["reserva"] = fila[0][0]

    def cancelar(self):
        """El agente cancela la reserva que ese grupo pide cancelar"""
        reserva = self.hecho["reserva"]
        _, correo, mensaje = self.mensaje("vera", "Cancelamos una reserva",
                                          f"Cancelen por favor nuestro préstamo {reserva}.")
        avisos = len(self.avisos())
        self.agente([
            {"herramienta": "leer_mensaje", "datos": {"mensaje": mensaje}},
            {"herramienta": "cancelar_reserva", "datos": {"prestamo": reserva}},
            {"herramienta": "enviar_aviso", "datos": {
                "para": correo, "texto": f"Cancelamos la reserva {reserva}."}}])
        esperar(self.dato("SELECT estado FROM prestamos WHERE id = ?", reserva) == "cancelado",
                "la reserva no quedó cancelada")
        esperar([a["para"] for a in self.avisos()[avisos:]] == [correo],
                "no quedó un aviso para ese grupo")

    def propios(self):
        """Un grupo ve sus préstamos y no los de otro en la lista"""
        _, pagina = self.visita("lola").pedir("GET", "/prestamos")
        for prestamo, propio in self.base(
                "SELECT prestamos.id, grupo_id = (SELECT grupo_id FROM personas WHERE "
                "usuario = 'lola') FROM prestamos JOIN pedidos ON pedidos.id = pedido_id"):
            esperar((f'"/prestamos/{prestamo}"' in pagina) == bool(propio),
                    f"la lista del grupo no está bien: préstamo {prestamo}")

    def informe(self):
        """Coordinación y Tesorería ven el informe"""
        for usuario in ("olga", "pilar"):
            codigo, pagina = self.visita(usuario).pedir("GET", "/informe")
            esperar(codigo == 200 and "Cuarta Butaca" in pagina,
                    f"{usuario} no pudo ver el informe ({codigo})")

    def copiar(self):
        """Sistemas hace la copia del día, y la copia se abre"""
        self.correr("copiar")
        carpeta = self.carpeta / self.conexion["copias"]
        hechas = [a for a in carpeta.iterdir() if a.is_file() and a.suffix != ".py"]
        esperar(hechas, "no hay ninguna copia")
        copia = max(hechas, key=lambda a: a.stat().st_mtime_ns)
        if self.conexion["abrir_copia"]:
            copia = Path(self.correr("abrir_copia", str(copia)).strip().splitlines()[-1])
        with tempfile.TemporaryDirectory() as tmp:
            # Se abre un duplicado: mirar una copia no tiene que cambiarla.
            duplicado = Path(tmp) / "copia.db"
            duplicado.write_bytes((self.carpeta / copia).read_bytes())
            base = sqlite3.connect(duplicado)
            try:
                tablas = {f[0] for f in base.execute("SELECT name FROM sqlite_master")}
                esperar(TABLAS <= tablas, "a la copia le faltan tablas")
                cuantas = base.execute("SELECT COUNT(*) FROM prendas").fetchone()[0]
            finally:
                base.close()
        esperar(cuantas == self.dato("SELECT COUNT(*) FROM prendas"), "a la copia le faltan prendas")

    TAREAS = (buscar, pedir, aceptar, entregar, devolver, reservar, cancelar, propios, informe,
              copiar)

    def todas(self):
        mal = 0
        for numero, tarea in enumerate(self.TAREAS, 1):
            try:
                tarea(self)
                resultado, motivo = "bien ", ""
            except KeyError as falta:
                resultado, motivo = "FALLA", f": depende de una tarea anterior ({falta})"
            except (AssertionError, OSError, ValueError, sqlite3.Error,
                    subprocess.SubprocessError) as error:
                resultado, motivo = "FALLA", f": {error}"
            mal += resultado == "FALLA"
            print(f"{resultado} {numero:>2}. {tarea.__doc__}{motivo}", flush=True)
        print("Las diez tareas pasaron." if not mal else f"No pasaron {mal} de 10.")
        return mal


def esperar(condicion, motivo):
    if not condicion:
        raise AssertionError(motivo)


def contesta(conexion):
    try:
        Visita(conexion).pedir("GET", "/ingresar")
        return True
    except OSError:
        return False


def levantar(carpeta, conexion):
    if contesta(conexion):
        sys.exit("Ya hay algo abierto en ese puerto. Cerralo o corré sin --levantar.")
    web = subprocess.Popen([sys.executable, *conexion["arrancar"]], cwd=carpeta,
                           stdout=subprocess.DEVNULL)
    # Suele tardar menos de un segundo. El margen es para una computadora muy ocupada.
    limite = time.monotonic() + 60
    while time.monotonic() < limite:
        if web.poll() is not None:
            sys.exit("La web no arrancó.")
        if contesta(conexion):
            return web
        time.sleep(0.1)
    web.terminate()
    sys.exit("La web no contestó en un minuto.")


def main():
    pedido = argparse.ArgumentParser(description="Las diez tareas del uso normal.")
    pedido.add_argument("--levantar", action="store_true", help="abre la web y la cierra al final")
    pedido.add_argument("--carpeta", default=Path(__file__).resolve().parent, help="la copia")
    datos = pedido.parse_args()
    semana = Semana(Path(datos.carpeta).resolve())
    web = levantar(semana.carpeta, semana.conexion) if datos.levantar else None
    try:
        if web is None and not contesta(semana.conexion):
            sys.exit("La web no contesta. Abrila en otra terminal con: python3 web/servir.py")
        mal = semana.todas()
    finally:
        if web:
            web.terminate()
            web.wait(60)
    sys.exit(1 if mal else 0)


if __name__ == "__main__":
    main()
