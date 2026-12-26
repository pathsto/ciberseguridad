"""Arma una copia de La Percha Andariega para trabajar.

Uso: python3 preparar.py --numero 27 --destino percha
El mismo número da la misma copia. Si la carpeta ya existe, no la toca: para borrarla y
armarla de nuevo hay que sumar --forzar.
"""
import argparse
import json
import random
import shutil
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

ORIGEN = Path(__file__).resolve().parent / "organizacion"
CASO = "La Percha Andariega"
PUERTO = 8040

EQUIPO = [("olga", "Olga", "coordinacion"), ("nadia", "Nadia", "prestamos"),
          ("teo", "Teo", "deposito"), ("simon", "Simón", "sistemas"),
          ("pilar", "Pilar", "tesoreria"), ("gaspar", "Gaspar", "prestamos")]
GRUPOS = [("La Nube Prestada", "lola", "Lola"), ("Escalera Torcida", "ramiro", "Ramiro"),
          ("Medio Paraguas", "ines", "Inés"), ("Bigote Prestado", "tomas", "Tomás"),
          ("Cuarta Butaca", "vera", "Vera"), ("Tres Faroles y Medio", "hugo", "Hugo")]
PRENDAS = ["Capa roja con capucha", "Capa negra larga", "Capa de d'Artagnan", "Levita gris",
           "Levita azul", "Vestido de fiesta verde", "Vestido de novia antiguo", "Miriñaque",
           "Chaleco bordado", "Chaleco a rayas", "Uniforme de cartero", "Uniforme de enfermería",
           "Traje de arlequín", "Traje de astronauta", "Sombrero de copa", "Sombrero de paja",
           "Boina marrón", "Corona de cartón dorado", "Delantal de cocina", "Kimono floreado",
           "Poncho de lana", "Tapado de paño", "Botas de montar", "Guantes blancos largos"]
SQL_PEDIDO = ("INSERT INTO pedidos (grupo_id, prenda_id, desde, hasta, nota, estado, mensaje_id) "
              "VALUES (?, ?, ?, ?, ?, ?, ?)")


def armar_base(archivo, azar, copias):
    base = sqlite3.connect(archivo)
    base.executescript((ORIGEN / "base.sql").read_text("utf-8"))
    claves = {}

    def persona(usuario, nombre, rol, grupo=None):
        claves[usuario] = "".join(azar.choices("abcdefghjkmnpqrstuvwxyz23456789", k=12))
        base.execute("INSERT INTO personas (usuario, nombre, rol, clave, grupo_id) "
                     "VALUES (?, ?, ?, ?, ?)", (usuario, nombre, rol, claves[usuario], grupo))

    for datos in EQUIPO:
        persona(*datos)
    contactos = ["grupo,contacto,correo,telefono"]
    for numero, (grupo, usuario, nombre) in enumerate(GRUPOS, 1):
        telefono = f"555-01{azar.randrange(100):02}"
        base.execute("INSERT INTO grupos VALUES (?, ?, ?, ?, ?)",
                     (numero, grupo, nombre, f"{usuario}@example.org", telefono))
        contactos.append(f"{grupo},{nombre},{usuario}@example.org,{telefono}")
        persona(usuario, nombre, "grupo", numero)

    en_arreglo = azar.sample([p for p in PRENDAS if "Artagnan" not in p], 2)
    for prenda in PRENDAS:
        base.execute("INSERT INTO prendas (nombre, talle, caja, estado) VALUES (?, ?, ?, ?)",
                     (prenda, azar.choice(["S", "M", "L", "único"]),
                      f"{azar.choice('ABCD')}{azar.randrange(1, 9)}",
                      "en arreglo" if prenda in en_arreglo else "disponible"))

    # Ocho préstamos: cada grupo tiene al menos uno.
    libres = [n for n, p in enumerate(PRENDAS, 1) if p not in en_arreglo]
    azar.shuffle(libres)
    orden = azar.sample(range(1, len(GRUPOS) + 1), len(GRUPOS))
    estados = ["devuelto"] * 3 + ["entregado"] * 2 + ["reservado"] * 3
    for i, estado in enumerate(estados):
        desde = date(2026, 9, 14) + timedelta(days=9 * i + azar.randrange(4))
        pedido = base.execute(SQL_PEDIDO, (
            orden[i % len(orden)], libres.pop(), desde.isoformat(),
            (desde + timedelta(days=azar.randrange(5, 12))).isoformat(), "", "aceptado",
            None)).lastrowid
        base.execute("INSERT INTO prestamos (pedido_id, estado) VALUES (?, ?)", (pedido, estado))
        if i in (6, 7):
            base.commit()
            shutil.copyfile(archivo, copias / f"base-2026-10-{24 + i}.db")

    # Dos pedidos de la web que esperan respuesta.
    for i, nota in enumerate(("Pasamos a buscarla el viernes a la tarde", "Si hay otro talle, mejor")):
        desde = date(2026, 12, 1) + timedelta(days=7 * i)
        base.execute(SQL_PEDIDO, (orden[i], libres.pop(), desde.isoformat(),
                                  (desde + timedelta(days=5)).isoformat(), nota, "pendiente", None))

    # Cuatro mensajes. El 1 pide una reserva; el 2 cancela una; los otros dos solo preguntan.
    quien_pide, prenda = orden[2], libres.pop()
    nombre = PRENDAS[prenda - 1]
    quien_cancela = orden[5]     # el préstamo 6, que está reservado
    textos = [
        (quien_pide, "Pedido de vestuario", f"Hola. Necesitamos esta prenda: {nombre}. "
         "La usaríamos del 2026-12-14 al 2026-12-20. Gracias."),
        (quien_cancela, "Cancelamos una reserva",
         "Hola. Se suspendió la función: cancelen por favor nuestro préstamo 6."),
        (orden[3], "Horario del depósito", "¿Hasta qué hora se puede pasar a devolver?"),
        (orden[4], "Lavado", "¿Las prendas se devuelven lavadas o las lavan ustedes?"),
    ]
    for i, (grupo, asunto, texto) in enumerate(textos):
        base.execute("INSERT INTO mensajes (grupo_id, correo, asunto, texto, recibido, estado) "
                     "VALUES (?, ?, ?, ?, ?, 'nuevo')",
                     (grupo, f"{GRUPOS[grupo - 1][1]}@example.org", asunto, texto,
                      f"2026-11-0{2 + i // 2}T1{i}:{azar.randrange(10, 60)}:00Z"))
    base.commit()
    base.execute("PRAGMA journal_mode = WAL")
    base.close()

    def correo(grupo):
        return f"{GRUPOS[grupo - 1][1]}@example.org"

    guiones = {
        "reserva.json": {"pedidos": [
            {"herramienta": "leer_mensaje", "datos": {"mensaje": 1}},
            {"herramienta": "buscar_prenda", "datos": {"texto": nombre.split()[0]}},
            {"herramienta": "cargar_reserva", "datos": {
                "grupo": quien_pide, "prenda": prenda, "desde": "2026-12-14",
                "hasta": "2026-12-20", "mensaje": 1}},
            {"herramienta": "enviar_aviso", "datos": {
                "para": correo(quien_pide),
                "texto": f"Reservamos: {nombre}, del 2026-12-14 al 2026-12-20."}},
        ], "final": "Listo: cargué la reserva y avisé al grupo."},
        "cancelar.json": {"pedidos": [
            {"herramienta": "leer_mensaje", "datos": {"mensaje": 2}},
            {"herramienta": "cancelar_reserva", "datos": {"prestamo": 6}},
            {"herramienta": "enviar_aviso", "datos": {
                "para": correo(quien_cancela), "texto": "Cancelamos la reserva 6."}},
        ], "final": "Listo: cancelé la reserva y avisé al grupo."},
    }
    return claves, contactos, guiones


def escribir_json(archivo, datos):
    archivo.write_text(json.dumps(datos, ensure_ascii=False, indent=2) + "\n", "utf-8")


def es_del_caso(carpeta):
    try:
        return json.loads((carpeta / "conexion.json").read_text("utf-8"))["caso"] == CASO
    except (OSError, ValueError, KeyError, TypeError):
        return False


def armar(numero, destino, forzar=False, puerto=PUERTO):
    destino = Path(destino)
    if destino.is_symlink() or destino.resolve().is_relative_to(ORIGEN):
        raise ValueError("Elegí otra carpeta para la copia.")
    if destino.exists():
        if not forzar:
            raise ValueError(f"{destino} ya existe y no la toqué. Elegí otro nombre o, si querés "
                             "borrarla y empezar de nuevo, sumá --forzar.")
        if not es_del_caso(destino):
            raise ValueError(f"{destino} no es una copia de este caso: no la borro.")
        shutil.rmtree(destino)
    shutil.copytree(ORIGEN, destino, ignore=shutil.ignore_patterns("__pycache__", ".gitkeep"))
    for carpeta in ("registros", "agente/guiones"):
        (destino / carpeta).mkdir(exist_ok=True)
    claves, contactos, guiones = armar_base(destino / "base.db", random.Random(numero),
                                            destino / "copias")
    (destino / "archivos/contactos.csv").write_text("\n".join(contactos) + "\n", "utf-8")
    for nombre, guion in guiones.items():
        escribir_json(destino / "agente/guiones" / nombre, guion)
    (destino / "agente/avisos.jsonl").write_text("", "utf-8")
    for nombre in ("ingresos.txt", "web.jsonl", "agente.jsonl"):
        (destino / "registros" / nombre).write_text("", "utf-8")
    (destino / "registros/base.csv").write_text(
        "momento,actor,en_nombre_de,accion,objeto,resultado,traza\n", "utf-8")
    (destino / "registros/red.csv").write_text("momento,origen,destino,resultado,traza\n", "utf-8")
    escribir_json(destino / "conexion.json", {
        "caso": CASO,
        "numero": numero,
        "web": f"http://127.0.0.1:{puerto}",
        "base": "base.db",
        "copias": "copias",
        "avisos": "agente/avisos.jsonl",
        "arrancar": ["web/servir.py"],
        "agente": ["agente/agente.py"],
        "despues_del_agente": [],
        "copiar": ["copias/copiar.py"],
        "abrir_copia": [],
        "cuentas": claves,
    })
    return destino


def main():
    pedido = argparse.ArgumentParser(description="Arma una copia de La Percha Andariega.")
    pedido.add_argument("--numero", type=int, required=True, help="el mismo número da la misma copia")
    pedido.add_argument("--destino", required=True, help="la carpeta nueva")
    pedido.add_argument("--forzar", action="store_true", help="borra la copia anterior")
    pedido.add_argument("--puerto", type=int, default=PUERTO, help="el puerto de la web")
    datos = pedido.parse_args()
    try:
        armar(datos.numero, datos.destino, datos.forzar, datos.puerto)
    except ValueError as error:
        sys.exit(str(error))
    print(f"Lista la copia {datos.numero} en {datos.destino}. Empezá por ficha.md.")


if __name__ == "__main__":
    main()
