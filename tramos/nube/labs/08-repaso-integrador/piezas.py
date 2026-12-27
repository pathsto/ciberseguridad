"""Lo que ya viene hecho para comprobar.py. Se puede leer: no tiene las respuestas.

El evaluador es el de la clase 2, con el bloqueo general y las listas de acceso de la clase 5. Es para
estudiar: lee S3 en una sola cuenta y no reemplaza al del proveedor.
"""
import json
import re
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"

# Los cuatro resultados de evaluar un pedido.
PERMITIDO = "permitido"
PROHIBIDO = "está prohibido"
SIN_PERMISO = "no hay permiso"
NO_SE = "no lo puedo evaluar"

SIN_CUENTA = "sin cuenta"
LISTA = "lista"
GRUPO_TODOS = "http://acs.amazonaws.com/groups/global/AllUsers"
GRUPO_CON_CUENTA = "http://acs.amazonaws.com/groups/global/AuthenticatedUsers"
ELEMENTOS = ("Sid", "Effect", "Principal", "Action", "Resource", "Condition")
OPERADORES = ("StringEquals", "StringLike", "StringNotEquals")
# Lo que hace Docker cuando la configuración no dice nada (clase 6).
SI_FALTA = {
    "User": "", "Binds": [], "NetworkMode": "bridge", "Privileged": False, "CapAdd": [], "CapDrop": [],
    "SecurityOpt": [], "ReadonlyRootfs": False, "Tmpfs": {}, "Memory": 0, "PidsLimit": None,
}
INGLES = {
    PERMITIDO: "allowed", PROHIBIDO: "it is forbidden", SIN_PERMISO: "there is no permission", NO_SE: "I can't evaluate this",
    "rechazado": "rejected", "nadie de afuera": "nobody from outside", "cualquiera": "anyone",
    "cualquiera con cuenta": "anyone with an account", "prendido": "on", "apagado": "off", "entra": "gets in",
    "no entra": "does not get in", "existe": "exists", "no existe": "does not exist", SIN_CUENTA: "no account", LISTA: "list",
}
_lengua = ["es"]


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


class NoPude(Exception):
    """No se pudo mirar. Se puede lanzar, o guardar como lo observado de una fila: NoPude("falta tal archivo")."""


def elegir_lengua(lengua):
    _lengua[0] = lengua


def t(es, en):
    return en if _lengua[0] == "en" else es


def mostrar(valor):
    """Un valor de un JSON, para leer en el informe."""
    if isinstance(valor, bool):
        return t("sí", "yes") if valor else "no"
    if valor is None:
        return t("nada", "nothing")
    if isinstance(valor, list):
        return ", ".join(mostrar(v) for v in valor) or t("nada", "nothing")
    if isinstance(valor, dict):
        return json.dumps(valor, ensure_ascii=False)
    return t(str(valor), INGLES.get(str(valor), str(valor)))


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


def como_lista(valor):
    return valor if isinstance(valor, list) else [valor]


def sin_repetidas(pares):
    """json se queda con la última clave repetida sin avisar. Acá se avisa."""
    claves = [clave for clave, _ in pares]
    for clave in claves:
        if claves.count(clave) > 1:
            raise ValueError(t(f"la clave {clave} está dos veces en el mismo lugar", f"the key {clave} is twice in the same place"))
    return dict(pares)


def leer_json(ruta, nombre):
    try:
        return json.loads(Path(ruta).read_text(encoding="utf-8-sig"), object_pairs_hook=sin_repetidas)
    except FileNotFoundError:
        raise NoPude(t(f"falta {nombre}", f"{nombre} is missing"))
    except (ValueError, OSError) as error:
        raise NoPude(t(f"{nombre} no se puede leer: {error}", f"{nombre} can't be read: {error}"))


class Caso:
    """Un caso de trabajo/: decidido.json y, adentro de nube/, los archivos de una nube. Solo lee."""

    def __init__(self, nombre):
        idioma = TRABAJO / "idioma.txt"
        if idioma.is_file():
            elegir_lengua(idioma.read_text(encoding="utf-8").strip())
        self.carpeta = Path(nombre) if (Path(nombre) / "nube").is_dir() else TRABAJO / nombre
        if not (self.carpeta / "nube").is_dir():
            raise Aviso(t(f"No encuentro el caso «{nombre}» en trabajo/. Primero: python3 nube.py armar {nombre}", f"I can't find the case “{nombre}” in trabajo/. First: python3 nube.py armar {nombre} en"))
        self.decidido = leer_json(self.carpeta / "decidido.json", "decidido.json")
        self._leidos = {}
        self.sin_bloqueo = False  # revisar.py lo prende para preguntar qué pasaría con el bloqueo apagado

    def leer(self, nombre):
        """El contenido de un archivo de nube/. Si falta o está mal escrito, lanza NoPude."""
        if nombre not in self._leidos:
            self._leidos[nombre] = leer_json(self.carpeta / "nube" / nombre, nombre)
        return self._leidos[nombre]

    def bloqueo(self):
        return "apagado" if self.sin_bloqueo else self.leer("cuenta.json")["bloqueo"]

    def contenedor(self):
        """La configuración del contenedor, con lo que Docker pone donde no se eligió nada."""
        datos = self.leer("contenedor.json")
        ajenos = sorted(set(datos) - set(SI_FALTA) - {"Name"})
        if ajenos:
            raise NoPude(t(f"contenedor.json usa {', '.join(ajenos)}, que no sabemos leer", f"contenedor.json uses {', '.join(ajenos)}, which we can't read"))
        return {campo: valor if datos.get(campo) is None else datos[campo] for campo, valor in SI_FALTA.items()}

    def archivo(self, recurso):
        """La política del depósito y la ficha de un archivo. Si el archivo todavía no existe, la ficha no tiene nada."""
        deposito, _, nombre = recurso.partition("/")
        datos = self.leer(f"depositos/{deposito}.json")
        for ficha in datos["archivos"]:
            if ficha["archivo"] == nombre:
                return datos["politica"], ficha
        return datos["politica"], {"archivo": nombre, "etiquetas": {}, "lista": {"Grants": []}}

    def politicas_de(self, quien):
        """Las políticas puestas en una identidad, según adjuntas.json."""
        fin = ":" + quien
        return [self.leer(f"politicas/{nombre}.json") for nombre, donde in self.leer("politicas/adjuntas.json").items() if donde.endswith(fin)]


def coincide(patron, texto):
    """* es cualquier cantidad de caracteres, también ninguno, y ? es uno solo."""
    regla = "".join(".*" if c == "*" else "." if c == "?" else re.escape(c) for c in patron)
    return re.fullmatch(regla, texto, re.DOTALL) is not None


def comparacion_cumple(operador, valores, valor):
    """valor es lo que trae el pedido, o None si no lo trae."""
    if operador == "StringNotEquals":
        return valor not in valores
    if valor is None:
        return False
    if operador == "StringEquals":
        return valor in valores
    return any(coincide(patron, valor) for patron in valores)


def condicion_cumple(condicion, datos):
    datos = {clave.lower(): valor for clave, valor in datos.items()}
    return all(comparacion_cumple(operador, [str(v) for v in como_lista(valores)], datos.get(clave.lower()))
               for operador, claves in condicion.items() for clave, valores in claves.items())


def que_no_se_lee(politica, del_deposito):
    """Lo primero que la política trae y este evaluador no sabe leer, o None."""
    if not isinstance(politica, dict) or not set(politica) <= {"Version", "Id", "Statement"} or "Statement" not in politica:
        return "Statement"
    for sentencia in como_lista(politica["Statement"]):
        if not isinstance(sentencia, dict):
            return "Statement"
        for elemento in sentencia:
            if elemento not in ELEMENTOS:
                return elemento
        if sentencia.get("Effect") not in ("Allow", "Deny"):
            return "Effect"
        for elemento, comienzo in (("Action", "s3:"), ("Resource", "arn:aws:s3:::")):
            textos = como_lista(sentencia.get(elemento, []))
            if not textos:
                return elemento
            for texto in textos:
                if not isinstance(texto, str) or "${" in texto or (texto != "*" and not texto.lower().startswith(comienzo)):
                    return str(texto)
        if ("Principal" in sentencia) != del_deposito:
            return "Principal"
        if del_deposito:
            principal = sentencia["Principal"]
            if isinstance(principal, dict) and set(principal) != {"AWS"}:
                return "Principal"
            for nombre in como_lista(principal["AWS"] if isinstance(principal, dict) else principal):
                if nombre != "*" and not re.fullmatch(r"arn:aws:iam::\d{12}:(user|role)/[^*?]+", str(nombre)):
                    return "Principal"
        condicion = sentencia.get("Condition", {})
        if not isinstance(condicion, dict):
            return "Condition"
        for operador, claves in condicion.items():
            if operador not in OPERADORES or not isinstance(claves, dict):
                return operador
    return None


def nombra(sentencia, quien):
    """La política de una identidad no lleva Principal: ya es de quien pide."""
    if "Principal" not in sentencia:
        return True
    principal = sentencia["Principal"]
    nombres = como_lista(principal["AWS"] if isinstance(principal, dict) else principal)
    return "*" in nombres or any(nombre.endswith(":" + quien) for nombre in nombres)


def lineas(politicas, pedido, etiquetas):
    """Las líneas que coinciden con un pedido, como pares (efecto, Sid)."""
    datos = {f"s3:ExistingObjectTag/{clave}": valor for clave, valor in etiquetas.items()}
    for politica in politicas:
        for n, sentencia in enumerate(como_lista(politica["Statement"]), 1):
            if (nombra(sentencia, pedido["quien"])
                    and any(coincide(a.lower(), pedido["accion"].lower()) for a in como_lista(sentencia["Action"]))
                    and any(coincide(r, "arn:aws:s3:::" + pedido["recurso"]) for r in como_lista(sentencia["Resource"]))
                    and condicion_cumple(sentencia.get("Condition", {}), datos)):
                yield sentencia["Effect"], sentencia.get("Sid", f"línea {n}")


def lineas_que_deciden(caso, pedido):
    """El resultado y todas las líneas que lo sostienen. pedido lleva quien, accion y recurso."""
    try:
        del_deposito, ficha = caso.archivo(pedido["recurso"])
        propias = [] if pedido["quien"] == SIN_CUENTA else caso.politicas_de(pedido["quien"])
        abierto = caso.bloqueo() == "apagado"
    except NoPude as error:
        return NO_SE, [str(error)]
    for politica, es_del_deposito in [(p, False) for p in propias] + [(del_deposito, True)]:
        raro = que_no_se_lee(politica, es_del_deposito)
        if raro:
            return NO_SE, [raro]
    todas = list(lineas(propias + [del_deposito], pedido, ficha["etiquetas"]))
    prohiben = [sid for efecto, sid in todas if efecto == "Deny"]
    if prohiben:
        return PROHIBIDO, prohiben
    permiten = [sid for efecto, sid in todas if efecto == "Allow"]
    if pedido["quien"] == SIN_CUENTA and not abierto:
        permiten = []  # el bloqueo general tapa lo que se le abre a la gente de afuera
    if abierto and pedido["accion"] == "s3:GetObject":
        grupos = {GRUPO_TODOS} if pedido["quien"] == SIN_CUENTA else {GRUPO_TODOS, GRUPO_CON_CUENTA}
        if grupos_que_leen(ficha) & grupos:
            permiten.append(LISTA)
    return (PERMITIDO, permiten) if permiten else (SIN_PERMISO, [])


def decidir(caso, pedido):
    """Devuelve dos cosas: uno de los cuatro resultados y la línea que decidió. Con NO_SE, qué lo frenó."""
    resultado, sostienen = lineas_que_deciden(caso, pedido)
    return resultado, sostienen[0] if sostienen else None


def grupos_que_leen(ficha):
    """Los grupos a los que la lista de acceso de un archivo les deja leerlo."""
    return {g["Grantee"].get("URI") for g in ficha["lista"]["Grants"] if g["Permission"] in ("READ", "FULL_CONTROL")} & {GRUPO_TODOS, GRUPO_CON_CUENTA}


def de_afuera(caso, recurso):
    """A quién de afuera le llega un archivo hoy, con todas las reglas juntas. Devuelve un NoPude si no lo puede decir."""
    resultado, motivo = decidir(caso, {"quien": SIN_CUENTA, "accion": "s3:GetObject", "recurso": recurso})
    if resultado == NO_SE:
        return NoPude(motivo)
    if resultado == PERMITIDO:
        return "cualquiera"
    if resultado == SIN_PERMISO and caso.bloqueo() == "apagado" and GRUPO_CON_CUENTA in grupos_que_leen(caso.archivo(recurso)[1]):
        return "cualquiera con cuenta"
    return "nadie de afuera"


def entra(condicion, datos):
    """True si un token con esos datos cumple la condición de un rol (clase 4)."""
    for operador, claves in condicion.items():
        if operador not in OPERADORES or not isinstance(claves, dict):
            raise NoPude(t(f"la condición usa {operador}, que no sabemos leer", f"the condition uses {operador}, which we can't read"))
    return condicion_cumple(condicion, datos)


def lecturas_elegidas(registro):
    """Los depósitos cuyas lecturas anota el registro (clase 7), por orden alfabético."""
    elegidos = set()
    for selector in registro["eventSelectors"]:
        for recurso in selector["dataResources"]:
            elegidos |= {valor.split(":::", 1)[1].split("/")[0] for valor in recurso["values"]}
    return sorted(elegidos)
