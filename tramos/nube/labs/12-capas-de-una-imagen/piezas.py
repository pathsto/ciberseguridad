"""Lo que ya viene hecho: lee y escribe imágenes, y arma una con un Dockerfile corto. Se puede leer: no tiene las respuestas."""
import hashlib
import io
import json
import re
import shlex
import shutil
import tarfile
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
MARCA = ".wh."
OPACA = ".wh..wh..opq"
ETIQUETA = "catalogo-web:2027-05"
TIPO = "application/vnd.oci.image."


class Aviso(Exception):
    """Algo que quien estudia puede arreglar: se muestra sin el detalle del programa."""


def idioma():
    archivo = TRABAJO / "idioma.txt"
    return "en" if archivo.is_file() and archivo.read_text(encoding="utf-8").strip() == "en" else "es"


def t(es, en):
    return en if idioma() == "en" else es


def simple(texto):
    """Sin acentos, sin mayúsculas y con los espacios de a uno."""
    sin = unicodedata.normalize("NFD", texto.lower().replace("’", "'"))
    return " ".join("".join(c for c in sin if unicodedata.category(c) != "Mn").split())


# Para tu programa.

def partir(ruta):
    """La carpeta, con su barra, y el nombre: srv/app/a.txt da ("srv/app/", "a.txt"); a.txt da ("", "a.txt")."""
    corte = ruta.rfind("/") + 1
    return ruta[:corte], ruta[corte:]


def es_marca(ruta):
    """True si el nombre empieza con .wh."""
    return partir(ruta)[1].startswith(MARCA)


# Escribir una imagen. Las cabeceras del tar se arman a mano para que los digests sean iguales en cualquier Python.

def entrada_tar(ruta, contenido):
    carpeta = contenido is None
    datos = b"" if carpeta else contenido
    campos = [ruta.encode() + (b"/" if carpeta else b""), b"0000755\0" if carpeta else b"0000644\0", b"0000000\0", b"0000000\0", b"%011o\0" % len(datos), b"00000000000\0"]
    cabeza = b"".join(c.ljust(largo, b"\0") for c, largo in zip(campos, (100, 8, 8, 8, 12, 12)))
    cabeza += b" " * 8 + (b"5" if carpeta else b"0") + b"\0" * 100 + b"ustar\00000"
    cabeza = cabeza.ljust(512, b"\0")
    cabeza = cabeza[:148] + b"%06o\0 " % sum(cabeza) + cabeza[156:]
    return cabeza + datos + b"\0" * (-len(datos) % 512)


def hacer_tar(archivos):
    """Un tar con esos archivos, {ruta: contenido}, en ese orden y con las carpetas que los contienen."""
    partes, vistas = [], set()
    for ruta, contenido in archivos.items():
        padres = ruta.split("/")[:-1]
        for n in range(1, len(padres) + 1):
            carpeta = "/".join(padres[:n])
            if carpeta not in vistas:
                vistas.add(carpeta)
                partes.append(entrada_tar(carpeta, None))
        if contenido is not None:
            partes.append(entrada_tar(ruta, contenido))
        elif ruta not in vistas:
            vistas.add(ruta)
            partes.append(entrada_tar(ruta, None))
    return b"".join(partes) + b"\0" * 1024


def en_json(datos):
    return (json.dumps(datos, indent=2, ensure_ascii=False) + "\n").encode("utf-8")


def guardar_imagen(nombre, tares, config, etiqueta):
    """Escribe trabajo/NOMBRE con la forma de carpeta de OCI: oci-layout, index.json y blobs/sha256/."""
    destino = TRABAJO / nombre
    if destino.exists():
        shutil.rmtree(destino)
    blobs = destino / "blobs" / "sha256"
    blobs.mkdir(parents=True)

    def guardar(tipo, datos):
        huella = hashlib.sha256(datos).hexdigest()
        (blobs / huella).write_bytes(datos)
        return {"mediaType": TIPO + tipo, "digest": "sha256:" + huella, "size": len(datos)}

    capas = [guardar("layer.v1.tar", datos) for datos in tares]
    config = {"architecture": "amd64", "os": "linux", **config, "rootfs": {"type": "layers", "diff_ids": [c["digest"] for c in capas]}}
    manifiesto = {"schemaVersion": 2, "mediaType": TIPO + "manifest.v1+json", "config": guardar("config.v1+json", en_json(config)), "layers": capas}
    entrada = {**guardar("manifest.v1+json", en_json(manifiesto)), "annotations": {"org.opencontainers.image.ref.name": etiqueta}}
    (destino / "index.json").write_bytes(en_json({"schemaVersion": 2, "mediaType": TIPO + "index.v1+json", "manifests": [entrada]}))
    (destino / "oci-layout").write_bytes(b'{"imageLayoutVersion": "1.0.0"}\n')


# Leer una imagen.

class Imagen:
    """index.json lleva al manifiesto, y el manifiesto a la configuración y a las capas."""

    def __init__(self, nombre):
        self.nombre, carpeta = nombre, TRABAJO / nombre
        if not re.fullmatch(r"[a-z]+", nombre) or not (carpeta / "index.json").is_file():
            hay = ", ".join(sorted(c.parent.name for c in TRABAJO.glob("*/index.json")))
            raise Aviso(t(f"No encuentro la imagen «{nombre}» en trabajo/. ", f"I can't find the image “{nombre}” in trabajo/. ")
                        + (t(f"Las que hay: {hay}.", f"The ones there are: {hay}.") if hay else t("Corré: python3 imagen.py preparar", "Run: python3 imagen.py preparar en")))
        try:
            entrada = json.loads((carpeta / "index.json").read_text(encoding="utf-8"))["manifests"][0]
            self.etiqueta = entrada["annotations"]["org.opencontainers.image.ref.name"]
            self.blobs = [("manifiesto", entrada["digest"], self.blob(entrada["digest"]))]
            manifiesto = json.loads(self.blobs[0][2])
            self.blobs.append(("configuracion", manifiesto["config"]["digest"], self.blob(manifiesto["config"]["digest"])))
            self.config = json.loads(self.blobs[1][2])
            self.tares = [self.blob(c["digest"]) for c in manifiesto["layers"]]
            self.blobs += [(f"capa {n}", c["digest"], datos) for n, (c, datos) in enumerate(zip(manifiesto["layers"], self.tares), 1)]
            self.capas = [leer_capa(datos) for datos in self.tares]
        except (OSError, ValueError, KeyError, IndexError, TypeError, tarfile.TarError) as error:
            raise Aviso(t(f"No puedo leer trabajo/{nombre}: {error}. Si la cambiaste a mano, volvé a crearla.", f"I can't read trabajo/{nombre}: {error}. If you changed it by hand, create it again."))

    def blob(self, digest):
        return (TRABAJO / self.nombre / "blobs" / digest.replace(":", "/")).read_bytes()


def leer_capa(datos):
    """Los archivos de una capa, con tarfile: {ruta: contenido}, en el orden del tar. Las carpetas no se cuentan."""
    archivos = {}
    with tarfile.open(fileobj=io.BytesIO(datos)) as tar:
        for miembro in tar.getmembers():
            if miembro.isfile():
                archivos[miembro.name] = tar.extractfile(miembro).read()
    return archivos


# Armar una imagen con un Dockerfile corto. Imita lo que Docker deja en las capas y en la configuración; no es Docker.

CLAVE = (AQUI / "sitio" / "catalogo.clave").read_bytes()
BASE = {
    "etc/version-base": b"base-catalogo 1\n",
    "srv/app/config.ini": b"puerto = 8000\nidioma = es\n",
    "srv/app/ejemplos/dos.txt": b"Segundo ejemplo.\n",
    "srv/app/ejemplos/uno.txt": b"Primer ejemplo.\n",
    "srv/app/ejemplos-es.txt": "Guía de los ejemplos, en castellano.\n".encode(),
    "srv/app/leeme.txt": "Reemplazá este archivo por el de tu sitio.\n".encode(),
    "usr/bin/bajar-catalogo": "Programa inventado: pide el catálogo con una clave y escribe indice.json.\n".encode(),
}
INDICE = en_json({"libros": [{"id": "0457", "titulo": "Cuentos del faro"}, {"id": "0912", "titulo": "Manual de encuadernación"}]})


def armar(dockerfile, nombre):
    """Lee el Dockerfile y guarda trabajo/NOMBRE. Recibe la clave como --build-arg CLAVE y como --secret id=clave."""
    if not dockerfile.is_file():
        raise Aviso(t(f"No encuentro {dockerfile.relative_to(AQUI)}. Corré: python3 imagen.py preparar", f"I can't find {dockerfile.relative_to(AQUI)}. Run: python3 imagen.py preparar en"))
    try:
        texto = dockerfile.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Aviso(t(f"{dockerfile.name}: guardalo con codificación UTF-8.", f"{dockerfile.name}: save it with UTF-8 encoding."))
    obra = Obra(dockerfile.name)
    for numero, linea in renglones(texto):
        obra.instruccion(numero, linea)
    if not obra.tares:
        raise Aviso(t(f"{dockerfile.name}: falta la instrucción FROM.", f"{dockerfile.name}: the FROM instruction is missing."))
    config = {k: v for k, v in (("User", obra.usuario), ("Env", [f"{k}={v}" for k, v in obra.env.items()]), ("Cmd", obra.cmd)) if v}
    guardar_imagen(nombre, obra.tares, {"config": config, "history": obra.historia}, ETIQUETA)


def renglones(texto):
    """Cada instrucción con el número de su primer renglón. Una barra invertida al final sigue en el siguiente."""
    juntos, comienzo = "", 0
    for n, crudo in enumerate(texto.splitlines(), 1):
        if crudo.strip().startswith("#") or not crudo.strip():
            continue
        comienzo = comienzo or n
        if crudo.rstrip().endswith("\\"):
            juntos += crudo.rstrip()[:-1].strip() + " "
            continue
        yield comienzo, (juntos + crudo.strip()).strip()
        juntos, comienzo = "", 0
    if juntos:
        yield comienzo, juntos.strip()


class Obra:
    def __init__(self, nombre):
        self.nombre, self.numero = nombre, 0
        self.archivos, self.tares, self.historia = {}, [], []
        self.args, self.env, self.cmd, self.usuario = {}, {}, None, None

    def error(self, es, en):
        return Aviso(t(f"{self.nombre}, renglón {self.numero}: {es}", f"{self.nombre}, line {self.numero}: {en}"))

    def no_entiendo(self, que):
        return self.error(f"este constructor no entiende {que}. No quiere decir que esté mal: Docker entiende más. En el README está lo que se puede usar.",
                          f"this builder doesn't understand {que}. That doesn't mean it's wrong: Docker understands more. The README says what you can use.")

    def instruccion(self, numero, linea):
        self.numero = numero
        orden, _, resto = linea.partition(" ")
        orden, resto = orden.upper(), resto.strip()
        if orden == "ARG" and not self.tares:
            raise self.no_entiendo(t("ARG antes de FROM", "ARG before FROM"))
        if orden != "FROM" and not self.tares:
            raise self.error("antes va FROM.", "FROM goes first.")
        hacer = {"FROM": self.desde, "ARG": self.arg, "ENV": self.poner_env, "COPY": self.copiar, "RUN": self.correr, "CMD": self.poner_cmd, "USER": self.poner_usuario}.get(orden)
        if not hacer:
            raise self.no_entiendo(orden)
        hacer(resto)

    def anotar(self, texto, tar=None):
        if tar is None:
            self.historia.append({"created_by": texto, "empty_layer": True})
        else:
            self.historia.append({"created_by": texto})
            self.tares.append(tar)

    def desde(self, resto):
        if self.tares or resto != "base-catalogo:1":
            raise self.no_entiendo(f"«FROM {resto}»" + t(" (solo hay una base, base-catalogo:1, y una etapa)", " (there is only one base, base-catalogo:1, and one stage)"))
        self.archivos = con_carpetas(BASE)
        self.anotar("FROM base-catalogo:1", hacer_tar(BASE))

    def arg(self, resto):
        nombre, igual, valor = resto.partition("=")
        if not re.fullmatch(r"\w+", nombre):
            raise self.no_entiendo(f"«ARG {resto}»")
        valor = CLAVE.decode().strip() if nombre == "CLAVE" else self.valor(valor, {}) if igual else None
        if valor is not None:
            self.args[nombre] = valor
        self.anotar(f"ARG {nombre}" + ("" if valor is None else f"={valor}"))

    def poner_env(self, resto):
        nombre, igual, valor = resto.partition("=")
        if not igual or not re.fullmatch(r"\w+", nombre):
            raise self.no_entiendo(f"«ENV {resto}»" + t(" (va una por renglón: ENV NOMBRE=valor)", " (one per line: ENV NAME=value)"))
        self.env[nombre] = self.valor(valor, {})
        self.anotar(f"ENV {nombre}={self.env[nombre]}")

    def valor(self, texto, montados, variables=None):
        partes = self.palabras(texto, montados, {**self.args, **self.env} if variables is None else variables)
        if len(partes) > 1:
            raise self.no_entiendo(f"«{texto}»")
        return partes[0] if partes else ""

    def poner_cmd(self, resto):
        try:
            self.cmd = json.loads(resto) if resto.startswith("[") else ["/bin/sh", "-c", resto]
        except ValueError:
            raise self.error('CMD lleva comillas dobles: CMD ["programa", "dato"].', 'CMD takes double quotes: CMD ["program", "argument"].')
        self.anotar(f"CMD {resto}")

    def poner_usuario(self, resto):
        self.usuario = resto
        self.anotar(f"USER {resto}")

    def copiar(self, resto):
        partes = resto.split()
        if len(partes) < 2 or any(p.startswith("--") or p in (".", "./") or "*" in p for p in partes[:-1]) or resto.startswith("["):
            raise self.no_entiendo(f"«COPY {resto}»" + t(" (nombrá cada archivo y su destino)", " (name each file and where it goes)"))
        antes = dict(self.archivos)
        for origen in partes[:-1]:
            nombre = origen[2:] if origen.startswith("./") else origen
            archivo = AQUI / "sitio" / nombre
            if "/" in nombre or not archivo.is_file():
                raise self.error(f"no encuentro {origen} en sitio/.", f"I can't find {origen} in sitio/.")
            if len(partes) > 2 and not partes[-1].endswith("/"):
                raise self.error("con varios archivos, el destino termina en /.", "with several files, the destination ends in /.")
            self.escribir(self.destino(partes[-1], nombre), archivo.read_bytes())
        self.capa(f"COPY {resto}", antes)

    def ruta(self, texto):
        if not texto.startswith("/") or ".." in texto.split("/"):
            raise self.error(f"usá la ruta completa, que empieza con /, y no «{texto}».", f"use the full path, which starts with /, and not “{texto}”.")
        return re.sub("/+", "/", texto).strip("/")

    def destino(self, texto, nombre):
        ruta = self.ruta(texto)
        return f"{ruta}/{nombre}".strip("/") if texto.endswith("/") or (ruta in self.archivos and self.archivos[ruta] is None) else ruta

    def escribir(self, ruta, contenido):
        self.archivos.update(con_carpetas({ruta: contenido}))

    def capa(self, texto, antes):
        """Una capa guarda solo la diferencia: lo nuevo, lo cambiado y una marca por cada cosa que se borró."""
        fuera = [r for r in antes if r not in self.archivos]
        cambios = {r: c for r, c in self.archivos.items() if r not in antes or antes[r] != c}
        for ruta in fuera:
            carpeta, nombre = partir(ruta)
            if carpeta.rstrip("/") not in fuera:
                cambios[carpeta + MARCA + nombre] = b""
        self.anotar(texto, hacer_tar(dict(sorted(cambios.items()))))

    def palabras(self, texto, montados, variables):
        """Separa una orden como lo haría la terminal: comillas, $NOMBRE, ${NOMBRE} y $(cat ARCHIVO)."""
        def poner(m):
            if m.group(0).startswith("'"):
                return m.group(0)
            if m.group(1):
                return self.leer(m.group(1), montados).decode().strip()
            return variables.get(m.group(2) or m.group(3), "")
        try:
            return shlex.split(re.sub(r"'[^']*'|\$\(\s*cat\s+([^\s)]+)\s*\)|\$(\w+)|\$\{(\w+)\}", poner, texto))
        except ValueError:
            raise self.error("falta cerrar una comilla.", "a quote is left open.")

    def leer(self, texto, montados):
        ruta = self.ruta(texto)
        contenido = montados.get(ruta, self.archivos.get(ruta))
        if contenido is None:
            raise self.error(f"en ese paso no existe {texto}.", f"{texto} doesn't exist in that step.")
        return contenido

    def correr(self, resto):
        montados, variables, orden = {}, {**self.args, **self.env}, resto
        while orden.startswith("--"):
            opcion, _, orden = orden.partition(" ")
            orden = orden.strip()
            datos = dict(p.partition("=")[::2] for p in opcion[len("--mount="):].split(",")) if opcion.startswith("--mount=") else {}
            if datos.get("type") != "secret" or set(datos) - {"type", "id", "target", "dst", "destination", "env", "required", "mode", "uid", "gid"}:
                raise self.no_entiendo(f"«{opcion}»")
            lugar = datos.get("target") or datos.get("dst") or datos.get("destination")
            cual = datos.get("id") or partir(lugar or "")[1]
            if cual != "clave":
                raise self.error(f"no llegó ningún secreto con id «{cual}». El que hay es «clave».", f"no secret arrived with id “{cual}”. The one there is, is “clave”.")
            if datos.get("env"):
                variables[datos["env"]] = CLAVE.decode().strip()
            if lugar or not datos.get("env"):
                montados[self.ruta(lugar or "/run/secrets/clave")] = CLAVE
        if re.search(r"[;|<>`]|(?<!&)&(?!&)", orden):
            raise self.no_entiendo(f"«{orden}»" + t(" (las órdenes se unen solo con &&)", " (commands are joined only with &&)"))
        antes = dict(self.archivos)
        for parte in orden.split("&&"):
            self.orden(self.palabras(parte, montados, variables), montados)
        cuenta = f"|{len(self.args)} " + " ".join(f"{k}={v}" for k, v in self.args.items()) + " " if self.args else ""
        self.capa(f"RUN {cuenta}/bin/sh -c {orden}", antes)

    def orden(self, palabras, montados):
        if not palabras:
            raise self.error("falta una orden.", "a command is missing.")
        cual, datos = palabras[0], palabras[1:]
        if cual == "bajar-catalogo":
            datos = [p for d in datos for p in (d.split("=", 1) if d.startswith("--") else [d])]
            if len(datos) != 2 or datos[0] not in ("--clave", "--clave-en"):
                raise self.error("va bajar-catalogo --clave CLAVE, o bajar-catalogo --clave-en ARCHIVO.", "it is bajar-catalogo --clave KEY, or bajar-catalogo --clave-en FILE.")
            clave = datos[1].encode() if datos[0] == "--clave" else self.leer(datos[1], montados)
            if clave.strip() != CLAVE.strip():
                raise self.error("bajar-catalogo no recibió la clave, o recibió otra.", "bajar-catalogo didn't get the key, or got another one.")
            self.escribir("srv/app/indice.json", INDICE)
        elif cual == "rm":
            opciones = "".join(d[1:] for d in datos if d.startswith("-"))
            if set(opciones) - set("rRf"):
                raise self.no_entiendo(f"«rm -{opciones}»")
            for d in (d for d in datos if not d.startswith("-")):
                ruta = self.ruta(d)
                if ruta in montados:
                    raise self.error(f"{d} está montado: no se borra. Desaparece solo al terminar el paso.", f"{d} is mounted: it can't be deleted. It goes away by itself when the step ends.")
                if ruta not in self.archivos:
                    if "f" in opciones:
                        continue
                    raise self.error(f"en ese paso no existe {d}.", f"{d} doesn't exist in that step.")
                if self.archivos[ruta] is None and not {"r", "R"} & set(opciones):
                    raise self.error(f"{d} es una carpeta: va rm -r.", f"{d} is a folder: it takes rm -r.")
                self.archivos = {r: c for r, c in self.archivos.items() if r != ruta and not r.startswith(ruta + "/")}
        elif cual == "cp" and len(datos) == 2 and not datos[0].startswith("-"):
            self.escribir(self.destino(datos[1], partir(datos[0])[1]), self.leer(datos[0], montados))
        else:
            raise self.no_entiendo(f"«{' '.join(palabras)}»")


def con_carpetas(archivos):
    """Suma las carpetas, con None como contenido."""
    todo = {}
    for ruta, contenido in archivos.items():
        padres = ruta.split("/")[:-1]
        todo.update({"/".join(padres[:n]): None for n in range(1, len(padres) + 1)})
        todo[ruta] = contenido
    return todo
