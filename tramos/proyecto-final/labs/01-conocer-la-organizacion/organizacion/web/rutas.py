"""Qué hace la web con cada dirección."""
import re
from datetime import date

import comun
import paginas
import permisos

DATOS = ("SELECT prestamos.id, prestamos.estado, pedidos.id AS pedido, pedidos.grupo_id, "
         "pedidos.prenda_id, pedidos.desde, pedidos.hasta, prendas.nombre AS prenda, "
         "grupos.nombre AS grupo, grupos.contacto, grupos.correo, grupos.telefono "
         "FROM prestamos JOIN pedidos ON pedidos.id = prestamos.pedido_id "
         "JOIN prendas ON prendas.id = pedidos.prenda_id "
         "JOIN grupos ON grupos.id = pedidos.grupo_id")


class Respuesta(Exception):
    """Corta el pedido y contesta con ese código."""

    def __init__(self, codigo, texto):
        super().__init__(texto)
        self.codigo, self.texto = codigo, texto


def uno(base, sql, *datos):
    fila = base.execute(sql, datos).fetchone()
    if fila is None:
        raise Respuesta(404, "No existe")
    return fila


def exigir(persona, accion):
    if not permisos.puede(persona, accion):
        raise Respuesta(403, "Tu cuenta no puede hacer eso")


# --- Ver ---

def ver_prendas(base, persona, datos):
    texto = datos.get("buscar", "")
    filas = base.execute("SELECT * FROM prendas WHERE nombre LIKE '%" + texto + "%' ORDER BY id")
    return "Prendas", paginas.prendas(filas.fetchall())


def ver_prenda(base, persona, datos, numero):
    fila = uno(base, "SELECT * FROM prendas WHERE id = ?", numero)
    return "Prenda", paginas.prenda(fila, permisos.puede(persona, "pedir"))


def ver_pedidos(base, persona, datos):
    sql = ("SELECT pedidos.*, prendas.nombre AS prenda, grupos.nombre AS grupo FROM pedidos "
           "JOIN prendas ON prendas.id = prenda_id JOIN grupos ON grupos.id = grupo_id")
    if persona["rol"] == "grupo":
        filas = base.execute(sql + " WHERE grupo_id = ? ORDER BY pedidos.id", (persona["grupo_id"],))
    else:
        filas = base.execute(sql + " ORDER BY pedidos.id")
    return "Pedidos", paginas.pedidos(filas.fetchall(), persona)


def ver_prestamos(base, persona, datos):
    if persona["rol"] == "grupo":
        filas = base.execute(DATOS + " WHERE pedidos.grupo_id = ? ORDER BY prestamos.id",
                             (persona["grupo_id"],))
    else:
        filas = base.execute(DATOS + " ORDER BY prestamos.id")
    return "Préstamos", paginas.prestamos(filas.fetchall(), persona)


def ver_prestamo(base, persona, datos, numero):
    return "Préstamo", paginas.prestamo(uno(base, DATOS + " WHERE prestamos.id = ?", numero))


def ver_informe(base, persona, datos):
    exigir(persona, "informe")
    filas = base.execute("SELECT grupos.nombre AS grupo, COUNT(prestamos.id) AS cuantos "
                         "FROM grupos LEFT JOIN pedidos ON pedidos.grupo_id = grupos.id "
                         "LEFT JOIN prestamos ON prestamos.pedido_id = pedidos.id "
                         "GROUP BY grupos.id ORDER BY grupos.nombre")
    return "Informe", paginas.informe(filas.fetchall())


def ver_archivos(base, persona, datos):
    return "Archivos", paginas.archivos(sorted(a.name for a in (comun.RAIZ / "archivos").iterdir()))


def ver_archivo(base, persona, datos, nombre):
    archivo = comun.RAIZ / "archivos" / nombre
    if not archivo.is_file():
        raise Respuesta(404, "No existe")
    return "Archivo", "<pre>" + paginas.e(archivo.read_text("utf-8")) + "</pre>"


# --- Cambiar ---

def dia(texto):
    try:
        return date.fromisoformat(texto).isoformat()
    except ValueError:
        raise Respuesta(400, "Las fechas van como 2027-03-15") from None


def pedir(base, persona, datos, traza):
    exigir(persona, "pedir")
    if not datos.get("prenda", "").isdecimal():
        raise Respuesta(400, "Falta la prenda")
    prenda = uno(base, "SELECT * FROM prendas WHERE id = ?", int(datos["prenda"]))
    desde, hasta = dia(datos.get("desde", "")), dia(datos.get("hasta", ""))
    if desde > hasta or prenda["estado"] != "disponible":
        raise Respuesta(400, "Esa prenda no se puede pedir en esas fechas")
    numero = base.execute(
        "INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, nota, estado) "
        "VALUES (?, ?, ?, ?, ?, 'pendiente')",
        (persona["grupo_id"], prenda["id"], desde, hasta, datos.get("nota", ""))).lastrowid
    anotar(base, persona, "pedir", f"pedidos/{numero}", traza)
    return "/pedidos"


def aceptar(base, persona, datos, traza, numero):
    exigir(persona, "aceptar")
    pedido = uno(base, "SELECT * FROM pedidos WHERE id = ?", numero)
    if pedido["estado"] != "pendiente":
        raise Respuesta(409, "Ese pedido ya no está pendiente")
    ocupada = base.execute(
        DATOS + " WHERE pedidos.prenda_id = ? AND prestamos.estado IN ('reservado', 'entregado') "
        "AND pedidos.desde <= ? AND pedidos.hasta >= ?",
        (pedido["prenda_id"], pedido["hasta"], pedido["desde"])).fetchone()
    if ocupada:
        raise Respuesta(409, f"Esa prenda ya está en el préstamo {ocupada['id']}")
    base.execute("UPDATE pedidos SET estado = 'aceptado' WHERE id = ?", (numero,))
    prestamo = base.execute("INSERT INTO prestamos (pedido_id, estado) VALUES (?, 'reservado')",
                            (numero,)).lastrowid
    anotar(base, persona, "aceptar", f"prestamos/{prestamo}", traza)
    return "/pedidos"


def cancelar(base, persona, datos, traza, numero):
    pedido = uno(base, "SELECT * FROM pedidos WHERE id = ?", numero)
    if persona["rol"] != "prestamos" and persona["grupo_id"] != pedido["grupo_id"]:
        raise Respuesta(403, "Ese pedido no es de tu grupo")
    if base.execute("SELECT 1 FROM prestamos WHERE pedido_id = ? AND estado != 'reservado'",
                    (numero,)).fetchone() or pedido["estado"] == "cancelado":
        raise Respuesta(409, "Ese pedido ya no se puede cancelar")
    base.execute("UPDATE pedidos SET estado = 'cancelado' WHERE id = ?", (numero,))
    base.execute("UPDATE prestamos SET estado = 'cancelado' WHERE pedido_id = ?", (numero,))
    anotar(base, persona, "cancelar", f"pedidos/{numero}", traza)
    return "/pedidos"


def entregar(base, persona, datos, traza, numero):
    return mover(base, persona, traza, numero, "entregar", "reservado", "entregado")


def devolver(base, persona, datos, traza, numero):
    return mover(base, persona, traza, numero, "devolver", "entregado", "devuelto")


def mover(base, persona, traza, numero, accion, antes, despues):
    exigir(persona, accion)
    if uno(base, "SELECT estado FROM prestamos WHERE id = ?", numero)["estado"] != antes:
        raise Respuesta(409, f"Ese préstamo no está {antes}")
    base.execute("UPDATE prestamos SET estado = ? WHERE id = ?", (despues, numero))
    anotar(base, persona, accion, f"prestamos/{numero}", traza)
    return "/prestamos"


def anotar(base, persona, accion, objeto, traza):
    comun.anotar_cambio(base, persona["usuario"], persona["usuario"], accion, objeto, "bien", traza)


VER = [
    (r"/prendas", ver_prendas),
    (r"/prendas/(\d+)", ver_prenda),
    (r"/pedidos", ver_pedidos),
    (r"/prestamos", ver_prestamos),
    (r"/prestamos/(\d+)", ver_prestamo),
    (r"/informe", ver_informe),
    (r"/archivos", ver_archivos),
    (r"/archivos/([a-z0-9-]+\.[a-z]+)", ver_archivo),
]
CAMBIAR = [
    (r"/pedidos", pedir),
    (r"/pedidos/(\d+)/aceptar", aceptar),
    (r"/pedidos/(\d+)/cancelar", cancelar),
    (r"/prestamos/(\d+)/entregar", entregar),
    (r"/prestamos/(\d+)/devolver", devolver),
]


def buscar(lista, ruta):
    for patron, funcion in lista:
        hallado = re.fullmatch(patron, ruta)
        if hallado:
            return funcion, hallado.groups()
    raise Respuesta(404, "No existe")
