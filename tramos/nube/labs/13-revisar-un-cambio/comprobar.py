"""Prueba tus respuestas, tus reglas con planes que no viste y tus pruebas. No cambia ningún archivo."""
import copy
import importlib.util
import json
import pathlib
import re
import sys
import unicodedata

sys.dont_write_bytecode = True
INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
sys.path.insert(0, str(INICIAL))
from leer import FRENA, NO_SE_SABE, PASA  # noqa: E402

EXCEPCIONES = json.loads((INICIAL / "excepciones.json").read_text(encoding="utf-8"))
REGLAS = ("almacenamiento", "puerto", "comodin", "borrado")
fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")
    return bien


def leer_json(carpeta, archivo):
    print(f"Tu {archivo}")
    try:
        return json.loads((carpeta / archivo).read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        ver(False, "se puede leer", str(error))
        return None


def llano(texto):
    """En minúsculas, sin tildes ni espacios de más."""
    sin = unicodedata.normalize("NFD", str(texto).replace("’", "'")).encode("ascii", "ignore").decode()
    return " ".join(sin.lower().replace("_", " ").split())


def corto(texto):
    """El nombre de un recurso, con el tipo adelante o sin él."""
    return str(texto).strip().lower().split(".")[-1]


# Los cinco planes

PLANES = {
    "1-carteles": (["carteles"], [], [], FRENA, "almacenamiento"),
    "2-etiqueta": ([], ["copias", "asistente"], [], FRENA, "comodin"),
    "3-nombre": (["prestamos"], [], ["prestamos"], FRENA, "borrado"),
    "4-fotos": ([], ["publicador"], ["prueba"], PASA, ""),
    "5-sucursal": (["sucursal", "sucursal"], [], [], NO_SE_SABE, "puerto"),
}
MIRAR = {
    "crea": "Buscá los cambios con create en actions. Un reemplazo va también en borra",
    "cambia": "Buscá los cambios con update en actions. Un no-op no cambia nada",
    "borra": "Buscá los cambios con delete en actions. Un reemplazo va también en crea",
}
DECISIONES = {
    PASA: ("pasa", "pass", "passes"),
    FRENA: ("frena", "se frena", "stop", "stops"),
    NO_SE_SABE: ("no se puede saber todavia", "no se puede saber", "no se sabe", "can't be known yet", "cannot be known yet", "not known yet"),
}
NINGUNA = ("", "ninguna", "none", "no", "-", "null")
OTROS_NOMBRES = {"comodin": ("comodin", "wildcard"), "borrado": ("borrado", "deletion"), "puerto": ("puerto", "port"),
                 "almacenamiento": ("almacenamiento", "storage"), "": NINGUNA}


def mirar_planes(carpeta):
    dado = leer_json(carpeta, "respuestas.json")
    if dado is None:
        return
    planes = dado.get("planes") if isinstance(dado, dict) else None
    if not ver(isinstance(planes, dict), "tiene la parte «planes»", "Copiá de nuevo respuestas.json desde inicial/ para ver la forma"):
        return
    for nombre, (crea, cambia, borra, decision, regla) in PLANES.items():
        suyo = planes.get(nombre)
        if not ver(isinstance(suyo, dict), f"{nombre} está", "Falta, o cambió la forma del archivo"):
            continue
        for parte, espera in (("crea", crea), ("cambia", cambia), ("borra", borra)):
            tiene = suyo.get(parte, [])
            tiene = [tiene] if isinstance(tiene, str) and tiene else tiene or []
            nombres = {corto(uno) for uno in tiene} if isinstance(tiene, list) else None
            # Dos recursos pueden llamarse igual y ser de otro tipo: ahí hace falta nombrar los dos.
            bien = nombres == set(espera) and len({str(uno).strip().lower() for uno in tiene}) >= len(set(espera))
            if len(espera) > len(set(espera)):
                bien = bien and {str(uno).strip().lower() for uno in tiene} == {"nube_direccion.sucursal", "nube_regla_entrada.sucursal"}
            ver(bien, f"{nombre}, lo que {parte}", MIRAR[parte])
        dicho = llano(suyo.get("decision", ""))
        ver(dicho in DECISIONES[decision], f"{nombre}, la decisión",
            "Volvé a las cuatro decisiones, y mirá si algún valor que importa está en after_unknown")
        motivo = llano(suyo.get("regla") or "")
        ver(motivo in OTROS_NOMBRES[regla], f"{nombre}, la regla", "Es la que frena o la que no puede saber. Si pasa, va vacía")


# Las reglas

def cambio(tipo, actions, after=None, unknown=None, before=None):
    return {"address": f"{tipo}.caso", "mode": "managed", "type": tipo, "name": "caso",
            "change": {"actions": actions, "before": before, "after": after, "after_unknown": unknown or {}}}


def regla(desde, hasta, origen):
    return cambio("nube_regla_entrada", ["create"], {"puerto_desde": desde, "puerto_hasta": hasta, "origen": origen})


def sin_origen(desde, hasta):
    return cambio("nube_regla_entrada", ["create"], {"puerto_desde": desde, "puerto_hasta": hasta}, {"origen": True, "id": True})


def politica(acciones, sobre):
    return cambio("nube_politica", ["update"], {"identidad": "x", "acciones": acciones, "sobre": sobre})


SOLO = ("203.0.113.10/32", "2001:db8::7/128")
CASOS = {
    "puerto": [
        ("frena el 22 abierto a internet", "Mirá si el origen está en INTERNET", {FRENA}, [regla(22, 22, "0.0.0.0/0")]),
        ("frena el 3389 y también ::/0", "ADMINISTRACION e INTERNET tienen dos valores cada una", {FRENA},
         [regla(3389, 3389, "0.0.0.0/0"), regla(22, 22, "::/0"), regla(3389, 3389, "::/0")]),
        ("frena un rango que incluye el 22", "Entre 20 y 30 está el 22. Compará con desde y con hasta", {FRENA},
         [regla(20, 30, "0.0.0.0/0"), regla(0, 65535, "::/0"), regla(22, 80, "0.0.0.0/0"), regla(3000, 3389, "0.0.0.0/0")]),
        ("deja pasar la página, abierta a internet", "El 443 no es de administración", {PASA},
         [regla(443, 443, "0.0.0.0/0"), regla(80, 443, "::/0"), regla(23, 3388, "0.0.0.0/0")]),
        ("deja pasar el 22 para una sola dirección", "Ese origen no es todo internet", {PASA}, [regla(22, 22, uno) for uno in SOLO]),
        ("no aprueba ni rechaza un origen que no se sabe", "Con el 22 y el origen en after_unknown va NO_SE_SABE. También con el 3389, solo o adentro de un rango", {NO_SE_SABE},
         [sin_origen(22, 22), sin_origen(3389, 3389), sin_origen(3000, 4000)]),
        ("no frena la página porque falte el origen", "El 443 no es de administración: con cualquier origen, D2 se cumple", {PASA, NO_SE_SABE},
         [sin_origen(443, 443)]),
    ],
    "comodin": [
        ("frena una acción con *", "Buscá el * adentro de cada acción, y no solo si es igual a *", {FRENA},
         [politica(["*"], ["calafate-copias/*"]), politica(["leer", "guardar*"], ["calafate-copias/*"])]),
        ("frena un * en el nombre del depósito", "Mirá deposito_de(ruta) en cada ruta", {FRENA},
         [politica(["leer"], ["*"]), politica(["leer"], ["calafate-*/*"]), politica(["leer"], ["calafate-catalogo/*", "*/fotos"])]),
        ("deja pasar el * adentro de un depósito", "calafate-catalogo/* nombra el depósito, y D3 lo acepta", {PASA},
         [politica(["leer", "borrar"], ["calafate-catalogo/*"]), politica(["leer"], ["calafate-catalogo/fotos/*", "calafate-copias/2027.csv"])]),
        ("no aprueba una política que no se sabe", "Con acciones en after_unknown no puede pasar", {NO_SE_SABE, FRENA},
         [cambio("nube_politica", ["create"], {"identidad": "x", "sobre": ["calafate-copias/*"]}, {"acciones": True})]),
    ],
    "borrado": [
        ("frena borrar una base o un depósito", "Mirá el tipo y las acciones", {FRENA},
         [cambio(tipo, ["delete"], None, None, {"nombre": "x"}) for tipo in ("nube_base", "nube_deposito")]),
        ("frena un reemplazo, en cualquier orden", "Buscá delete adentro de la lista de acciones", {FRENA},
         [cambio("nube_base", orden, {"nombre": "y"}, {"id": True}, {"nombre": "x"}) for orden in (["delete", "create"], ["create", "delete"])]),
        ("deja pasar lo que no borra datos", "Cerrar una regla o cambiar una base no borra datos", {PASA},
         [cambio("nube_regla_entrada", ["delete"], None, None, {"origen": "0.0.0.0/0"}), cambio("nube_base", ["update"], {"nombre": "x"}),
          cambio("nube_deposito", ["create"], {"nombre": "x", "publico": False}), cambio("nube_base", ["no-op"], {"nombre": "x"})]),
    ],
    "almacenamiento": [
        ("la regla que venía hecha sigue bien", "Copiala de nuevo desde inicial/", {FRENA}, [cambio("nube_deposito", ["create"], {"nombre": "x", "publico": True})]),
        ("la regla que venía hecha acepta la excepción", "Copiala de nuevo desde inicial/", {PASA},
         [cambio("nube_deposito", ["update"], {"nombre": "calafate-catalogo", "publico": True}), cambio("nube_deposito", ["create"], {"nombre": "x", "publico": False})]),
    ],
}


def preguntar(modulo, nombre, uno):
    """Devuelve (respuesta, "") o (None, motivo)."""
    datos = [copy.deepcopy(uno)] + ([copy.deepcopy(EXCEPCIONES)] if nombre == "almacenamiento" else [])
    try:
        return getattr(modulo, nombre)(*datos), ""
    except Exception as error:  # noqa: BLE001  # es código a medio escribir: puede fallar de cualquier forma
        return None, f"se cortó: {type(error).__name__}: {error}"


def mirar_reglas(carpeta):
    print("Tu reglas.py")
    try:
        plano = importlib.util.spec_from_file_location("reglas_propias", carpeta / "reglas.py")
        modulo = importlib.util.module_from_spec(plano)
        plano.loader.exec_module(modulo)
    except Exception as error:  # noqa: BLE001
        ver(False, "se puede abrir", f"{type(error).__name__}: {error}")
        return
    for nombre in REGLAS:
        for que, ayuda, valen, casos in CASOS[nombre]:
            for uno in casos:
                dicho, motivo = preguntar(modulo, nombre, uno)
                if dicho not in valen:
                    cuerpo = uno["change"]
                    motivo = motivo or f"contestó {dicho!r}"
                    ver(False, f"{nombre}: {que}", f"{ayuda}. Con actions {cuerpo['actions']}, after {cuerpo['after']} y after_unknown {cuerpo['after_unknown']}, {motivo}")
                    break
            else:
                ver(True, f"{nombre}: {que}")
    for que, lista, espera in (
        ("una sola que frena alcanza", [PASA, NO_SE_SABE, FRENA, PASA], FRENA),
        ("sin ninguna que frene, una que no sabe decide", [PASA, NO_SE_SABE, PASA], NO_SE_SABE),
        ("si todas pasan, pasa", [PASA, PASA], PASA),
    ):
        try:
            dicho = modulo.decidir(list(lista))
        except Exception as error:  # noqa: BLE001
            dicho = f"{type(error).__name__}: {error}"
        ver(dicho == espera, f"decidir: {que}", f"Con {lista}, contestó {dicho!r}")


# Las pruebas propias

def referencia(nombre, uno):
    """Lo que decide cada regla según D1 a D4: un conjunto, porque a veces valen dos respuestas."""
    cuerpo, tipo = uno["change"], uno["type"]
    after, sin_saber = cuerpo["after"], {campo for campo, marca in (cuerpo["after_unknown"] or {}).items() if marca}
    if nombre == "borrado":
        return {FRENA} if tipo in ("nube_base", "nube_deposito") and "delete" in cuerpo["actions"] else {PASA}
    if after is None or tipo != {"almacenamiento": "nube_deposito", "puerto": "nube_regla_entrada", "comodin": "nube_politica"}[nombre]:
        return {PASA}
    if nombre == "almacenamiento":
        exceptuado = after.get("nombre") in {una["deposito"] for una in EXCEPCIONES["publicos"]}
        if "publico" in sin_saber:
            return {NO_SE_SABE, PASA} if exceptuado else {NO_SE_SABE}
        if not after["publico"]:
            return {PASA}
        return {NO_SE_SABE} if "nombre" in sin_saber else {PASA if exceptuado else FRENA}
    if nombre == "puerto":
        abierto = "origen" not in sin_saber and after["origen"] in ("0.0.0.0/0", "::/0")
        if sin_saber & {"puerto_desde", "puerto_hasta"}:
            return {NO_SE_SABE} if abierto or "origen" in sin_saber else {NO_SE_SABE, PASA}
        administra = any(after["puerto_desde"] <= uno <= after["puerto_hasta"] for uno in (22, 3389))
        if "origen" in sin_saber:
            return {NO_SE_SABE} if administra else {NO_SE_SABE, PASA}
        return {FRENA} if administra and abierto else {PASA}
    malo = any("*" in una for una in after.get("acciones", [])) or any("*" in una.split("/")[0] for una in after.get("sobre", []))
    if sin_saber & {"acciones", "sobre"}:
        return {NO_SE_SABE, FRENA} if malo else {NO_SE_SABE}
    if "acciones" not in after or "sobre" not in after:
        raise KeyError("acciones o sobre")
    return {FRENA} if malo else {PASA}


def mirar_pruebas(carpeta):
    casos = leer_json(carpeta, "mis_pruebas.json")
    if casos is None or not ver(isinstance(casos, list), "es una lista", "Los casos van entre corchetes, separados por comas"):
        return
    cubre = set()
    for numero, caso in enumerate(casos, 1):
        try:
            nombre, espera = llano(caso["regla"]), str(caso["espero"]).strip()
            uno = cambio(caso["type"], caso["actions"], caso.get("after"), caso.get("after_unknown"))
            valen = referencia(nombre, uno)
        except (KeyError, TypeError, AttributeError) as error:
            ver(False, f"el caso {numero} se entiende", f"Falta un campo, o tiene otra forma: {type(error).__name__}: {error}. Mirá la tabla de la práctica")
            continue
        if ver(espera in valen, f"caso {numero}, {nombre}", f"Esperás «{espera}», y según las decisiones va «{' o '.join(sorted(valen))}»"):
            # Un «pasa» sobre un recurso que la regla ni mira no prueba nada.
            propio = {"almacenamiento": "nube_deposito", "puerto": "nube_regla_entrada", "comodin": "nube_politica"}.get(nombre)
            if uno["type"] == propio or (nombre == "borrado" and (uno["type"] in ("nube_base", "nube_deposito") or "delete" in caso["actions"])):
                cubre.add((nombre, espera))
    for nombre in REGLAS:
        for espera in (FRENA, PASA):
            ver((nombre, espera) in cubre, f"{nombre} tiene un caso que {espera}",
                "Falta uno bien resuelto, sobre un recurso que esa regla mire")
    ver(("puerto", NO_SE_SABE) in cubre, "puerto tiene un caso que no se puede saber", "Poné el origen en after_unknown, y sacalo de after")


# El estado

def mirar_estado(carpeta):
    dado = leer_json(carpeta, "respuestas.json")
    if dado is None:
        return
    suyo = dado.get("estado") if isinstance(dado, dict) else None
    if not ver(isinstance(suyo, dict), "tiene la parte «estado»", "Copiá de nuevo respuestas.json desde inicial/ para ver la forma"):
        return
    ver(str(suyo.get("recurso", "")).strip().lower() in ("nube_base.prestamos", "prestamos", "base-41"), "el recurso que cambió a mano",
        "Compará estado.json y real.json campo por campo. Los une el id")
    ver(str(suyo.get("campo", "")).strip().lower() == "copias_dias", "el campo que cambió", "Va el nombre del campo, como está en el archivo")
    leen = suyo.get("leen_la_clave", [])
    partes = [parte for uno in ([leen] if isinstance(leen, str) else leen or []) for parte in re.split(r"[,;]|\s(?:y|e|and)\s", str(uno))]
    leen = {palabra for parte in partes for palabra in corto(parte).split()[:1]}
    ver({"entrega", "copias"} <= leen, "no falta nadie que lea el estado", "Buscá las políticas con «leer» sobre calafate-estado. Son dos")
    ver(not leen & {"asistente", "publicador", "medidor", "celia"}, "no sobra nadie",
        "Mirá las tres cosas: la identidad, la acción «leer» y el depósito. Listar muestra nombres de archivos, y Celia no entra a la nube")
    ver("3-nombre" in str(suyo.get("otro_archivo", "")) or str(suyo.get("otro_archivo", "")).strip() == "3", "el otro archivo con la clave",
        "Buscá el texto de la clave en los planes: figura en before")


PARTES = {"planes": mirar_planes, "reglas": mirar_reglas, "pruebas": mirar_pruebas, "estado": mirar_estado}


def main():
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in PARTES):
        sys.exit(f"Uso: comprobar.py CARPETA [{', '.join(PARTES)}]")
    carpeta = pathlib.Path(sys.argv[1])
    if not carpeta.is_dir():
        sys.exit(f"No existe la carpeta {carpeta}")
    for nombre in sys.argv[2:] or PARTES:
        PARTES[nombre](carpeta)
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    sys.exit(bool(fallas))


if __name__ == "__main__":
    main()
