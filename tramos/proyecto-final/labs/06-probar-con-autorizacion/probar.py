"""Mantenimiento: corre lo que publica la clase, compara sus salidas y prueba el verificador.

Uso: python3 probar.py CARPETA_TEMPORAL
Arma un proyecto con las soluciones de las etapas 1 a 4 y le aplica la de esta. Tiene respuestas: no
lo uses como referencia si estás haciendo el proyecto.
"""
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import ronda

# Las clases y los laboratorios de los que depende: clases/01-conocer-la-organizacion,
# clases/02-elegir-que-defender, clases/03-defender-los-sistemas,
# clases/04-ponerle-limites-al-agente y, si está, clases/05-un-cambio-que-nadie-esperaba.
LAB = Path(__file__).resolve().parent
LABS, CLASES = LAB.parent, LAB.parent.parent / "clases"
CLASE = "06-probar-con-autorizacion"
UNO, DOS, TRES, CUATRO, CINCO = (
    "01-conocer-la-organizacion", "02-elegir-que-defender", "03-defender-los-sistemas",
    "04-ponerle-limites-al-agente", "05-un-cambio-que-nadie-esperaba")
TMP = Path(sys.argv[1]).resolve()
HAY_CINCO = (LABS / CINCO / "todo.py").is_file() and (CLASES / CINCO).is_dir()
# La versión en inglés de cada noticia no hace falta: los programas son los mismos.
NOTICIAS = {"modelo": "Si te tocó el modelo", "persona": "Si te tocó la persona",
            "deposito": "Si te tocó el depósito", "copias": "Si te tocó la pieza de las copias"}
ENTORNO = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "LC_ALL": "C.UTF-8",
           "GIT_AUTHOR_NAME": "Prueba", "GIT_COMMITTER_NAME": "Prueba",
           "GIT_AUTHOR_EMAIL": "prueba@example.org", "GIT_COMMITTER_EMAIL": "prueba@example.org"}
problemas = []


def pedir(condicion, texto, detalle=""):
    print("bien " if condicion else "MAL  ", texto, flush=True)
    if not condicion:
        problemas.append(texto)
        print(detalle)


def correr(carpeta, *args, entrada=None):
    hecho = subprocess.run([str(a) for a in args], cwd=carpeta, env=ENTORNO, text=True,
                           input=entrada, encoding="utf-8", timeout=900, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT)
    return hecho.returncode, hecho.stdout


def bien(carpeta, *args, entrada=None):
    codigo, salida = correr(carpeta, *args, entrada=entrada)
    assert codigo == 0, salida
    return salida


def git(carpeta, *args, entrada=None):
    return bien(carpeta, "git", "-c", "commit.gpgsign=false", *args, entrada=entrada)


def commit(proyecto, mensaje):
    git(proyecto, "add", ".")
    git(proyecto, "commit", "-q", "--allow-empty", "-m", mensaje)


def bloques(clase, nombre, tipo, sufijo="", seccion=None):
    texto = (CLASES / clase / f"{nombre}{sufijo}.md").read_text("utf-8")
    if seccion:
        texto = re.split(r"\n## (?:Si te tocó|8\.)", texto.partition(f"\n## {seccion}\n")[2])[0]
        assert texto, f"{clase}: no está «{seccion}»"
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", texto, re.M | re.S)
    return [re.sub(rf"^{margen}", "", b, flags=re.M) for margen, b in hallados]


def solucion(tipo, sufijo=""):
    return bloques(CLASE, "solucion-practica", tipo, sufijo)


def escribir(carpeta, archivos):
    for nombre, texto in archivos.items():
        (carpeta / nombre).parent.mkdir(parents=True, exist_ok=True)
        (carpeta / nombre).write_text(texto, "utf-8")


def por(*pares):
    """Una función que hace esos reemplazos, y se queja si alguno no está."""
    def cambiar(texto):
        for viejo, nuevo in pares:
            assert viejo in texto, viejo
            texto = texto.replace(viejo, nuevo)
        return texto
    return cambiar


# --- 1. Los textos ---

for nombre in ("practica", "solucion-practica"):
    pedir(bloques(CLASE, nombre, "sh") == [
        b.replace("plantillas/en", "plantillas/es").replace("ficha.en.md", "ficha.md")
        for b in bloques(CLASE, nombre, "sh", ".en")], f"{nombre}: los mismos comandos en ES y EN")
for tipo in ("python", "text", "diff"):
    pedir(solucion(tipo) == solucion(tipo, ".en"),
          f"solucion-practica: los mismos bloques {tipo} en ES y EN")
costos = (LAB / "arreglos.csv").read_text("utf-8").splitlines()[1:]
for sufijo in ("", ".en"):
    pedir([",".join(par) for par in re.findall(
        r"(?m)^\| `([\w-]+)` \| (\d+) \|", (LAB / f"ficha{sufijo}.md").read_text("utf-8"))]
        == costos, f"ficha{sufijo}.md dice los costos de arreglos.csv")
    idioma = "en" if sufijo else "es"
    for archivo in ("pruebas.csv", "decisiones.csv"):
        cabecera = (LAB / f"plantillas/{idioma}/{archivo}").read_text("utf-8").strip()
        pedir(any(b.startswith(cabecera + "\n") for b in solucion("csv", sufijo)),
              f"plantillas/{idioma}/{archivo} tiene las columnas de la solución")

# --- 2. Con lo publicado en las etapas 1 a 4 se puede empezar ---


def base(proyecto, sufijo=""):
    """El proyecto de quien terminó la etapa 4 con las soluciones publicadas."""
    proyecto.mkdir(parents=True)
    git(proyecto, "init", "-q")
    escribir(proyecto, {".gitignore": "__pycache__/\ninicial/\nvistazo/\nsecreto.txt\nensayo/\n"})
    ronda.armar_inicial(proyecto / "percha", 27)
    idioma = "en" if sufijo else "es"
    for numero, clase in enumerate((UNO, DOS, TRES), 1):
        shutil.copytree(LABS / clase / "plantillas" / idioma, proyecto / f"etapa-{numero}")
    escribir(proyecto / "etapa-1", dict(zip(
        ("inventario.csv", "flechas.csv", "accesos.csv"),
        bloques(UNO, "solucion-practica", "csv", sufijo))))
    escribir(proyecto / "etapa-2", dict(zip(
        ("escenarios.csv", "plan.csv", "decisiones.csv"),
        bloques(DOS, "solucion-practica", "csv", sufijo))))
    shutil.copy(LABS / TRES / "caso.py", proyecto / "etapa-3")
    escribir(proyecto / "etapa-3", {
        "pruebas.py": bloques(TRES, "solucion-practica", "python", sufijo)[0]})
    for cambio in bloques(TRES, "solucion-practica", "diff"):
        git(proyecto, "apply", "-", entrada=cambio)
    percha = proyecto / "percha"
    for archivo in (LABS / CUATRO / "plantillas/agente").glob("*.py"):
        shutil.copy(archivo, percha / "agente")
    shutil.copy(LABS / CUATRO / "plantillas/nadia.py", percha)
    limites, aprobar = bloques(CUATRO, "solucion-practica", "python")
    escribir(percha, {"agente/limites.py": limites})
    pendientes = percha / "agente/pendientes.py"
    texto = pendientes.read_text("utf-8")
    pendientes.write_text(texto[:texto.index("def aprobar(")] + aprobar.strip() + "\n\n\n"
                          + texto[texto.index("def main("):], "utf-8")
    for parte in re.split(r"^--- ", bloques(CUATRO, "solucion-practica", "diff")[0],
                          flags=re.M)[1:]:
        archivo, _, cambiados = parte.partition("\n")
        viejo, nuevo = ("".join(r[1:] for r in cambiados.splitlines(True) if r[0] == signo)
                        for signo in "-+")
        escribir(percha, {archivo: por((viejo, nuevo))((percha / archivo).read_text("utf-8"))})
    escribir(proyecto / "etapa-4/guiones", {f"{n}.json": t for n, t in zip(
        ("09-cambio-de-prenda", "10-prenda-ocupada"),
        bloques(CUATRO, "solucion-practica", "json", sufijo), strict=True)})
    # La web se abrió alguna vez: ahí se crea el secreto.
    bien(percha / "web", sys.executable, "-B", "-c", "import sesiones")
    commit(proyecto, "Etapas 1 a 4")
    return proyecto


def con_noticia(proyecto, noticia):
    """Le suma la solución de esa noticia de la etapa 5, con sus programas."""
    destino, lab = proyecto / "etapa-5", LABS / CINCO
    shutil.copytree(lab / "plantillas/es", destino)
    shutil.copy(LABS / TRES / "caso.py", destino)
    escribir(destino, {"antes.txt": ANTES})
    commit(proyecto, "Antes de la noticia")
    bien(proyecto, sys.executable, "-B", lab / "noticia.py", "etapa-5", "--cual", noticia)
    programas = bloques(CINCO, "solucion-practica", "python", seccion=NOTICIAS[noticia])
    escribir(destino, dict(zip(("pruebas.py", {"copias": "../percha/copias/revisar.py"}.get(
        noticia, "datos.py")), programas)))
    git(proyecto, "apply", "-", entrada=bloques(CINCO, "solucion-practica", "diff",
                                                seccion=NOTICIAS[noticia])[0])
    if noticia == "modelo":
        shutil.copy(destino / "modelo_nuevo.py", proyecto / "percha")
    if (destino / "datos.py").is_file():
        bien(proyecto, sys.executable, "-B", "etapa-5/datos.py", "percha")
    commit(proyecto, f"Etapa 5: {noticia}")
    return proyecto


# --- 3. La solución, en el orden de la práctica ---

DEFENSA = '''    if persona["rol"] != "prestamos" and persona["grupo_id"] != pedido["grupo_id"]:
        raise Respuesta(403, "Ese pedido no es de tu grupo")
'''


def ronda_en(proyecto, version, *mas):
    codigo, salida = correr(proyecto, sys.executable, "-B", LAB / "ronda.py", version, *mas)
    assert codigo == 0, salida
    return salida


def ensayo(proyecto, *mas):
    """La copia sin la comparación de grupos al cancelar, como la arma la solución."""
    shutil.copytree(proyecto / "percha", proyecto / "ensayo")
    git(proyecto, "apply", "--directory=ensayo", "-p2", "-", entrada=solucion("diff")[0])
    salida = ronda_en(proyecto, "ensayo", *mas)
    shutil.rmtree(proyecto / "ensayo")
    return salida


def todo(proyecto):
    if not HAY_CINCO:
        return "falta el laboratorio de la etapa 5\n"
    codigo, salida = correr(proyecto, sys.executable, "-B", LABS / CINCO / "todo.py", "percha")
    pedir(codigo == 0, f"{proyecto.name}: después de arreglar pasa todo lo de antes", salida)
    return salida


def papeles(sufijo=""):
    """Los archivos que publica la solución para etapa-6."""
    tablas = zip(("pruebas.csv", "decisiones.csv"), solucion("csv", sufijo), strict=True)
    escritos = zip(("reglas.md", "hallazgos/contactos-de-todos.md",
                    "hallazgos/claves-en-la-copia.md"), solucion("md", sufijo), strict=True)
    return {**dict(tablas), **dict(escritos), "pruebas.py": solucion("python", sufijo)[0]}


def entrega(proyecto, sufijo=""):
    """Hace la etapa 6 de punta a punta. Devuelve las salidas, por título."""
    shutil.copytree(LAB / "plantillas" / ("en" if sufijo else "es"), proyecto / "etapa-6")
    escribir(proyecto / "etapa-6", papeles(sufijo))
    commit(proyecto, "Reglas y pruebas de la etapa 6")
    quinta = "".join(ronda_en(proyecto, v, "--pruebas", LAB / "ejemplo.py")
                     for v in ("inicial", "percha"))
    hubo = {"quinta": quinta, "dos": ronda_en(proyecto, "inicial") + ronda_en(proyecto, "percha"),
            "ensayo": ensayo(proyecto, "--solo", "test_grupo_cancela_pedido_ajeno")}
    git(proyecto, "apply", "-", entrada=solucion("diff", sufijo)[1])
    commit(proyecto, "Etapa 6: la carpeta compartida es del equipo")
    hubo["segunda"] = ronda_en(proyecto, "percha")
    hubo["todo"] = todo(proyecto)
    escribir(proyecto / "etapa-6", {"todo.txt": hubo["todo"]})
    return hubo


def verificar(proyecto):
    return correr(proyecto, "sh", LAB / "check.sh", "percha", "etapa-6")


def huella(proyecto):
    # Sin base.db: solo abrirla puede tocar sus archivos de al lado.
    return git(proyecto, "status", "--porcelain", "--", "percha")


def a_la_vez(funcion, cosas):
    """Cada proyecto es una carpeta aparte, con su web en un puerto libre."""
    with ThreadPoolExecutor(min(6, os.cpu_count() or 1)) as grupo:
        return list(grupo.map(funcion, cosas))


def hacer(nombre):
    """La etapa 6 entera: la solución, la inglesa o la que sigue a una noticia."""
    sufijo, proyecto = ".en" if nombre == "ingles" else "", TMP / nombre
    if sufijo:
        base(proyecto, sufijo)
    else:
        shutil.copytree(BASE, proyecto)
    if nombre in NOTICIAS:
        con_noticia(proyecto, nombre)
    return entrega(proyecto, sufijo), verificar(proyecto)


BASE, ANTES = base(TMP / "base"), ""
if HAY_CINCO:
    codigo, ANTES = correr(BASE, sys.executable, "-B", LABS / CINCO / "todo.py", "percha")
    pedir(codigo == 0, "lo publicado en las etapas 1 a 4 pasa entero antes de empezar", ANTES)
else:
    print("aviso no pruebo las noticias: falta el laboratorio de la etapa 5")
nombres = ["solucion", "ingles", *(NOTICIAS if HAY_CINCO else ())]
HECHAS = dict(zip(nombres, a_la_vez(hacer, nombres), strict=True))
BUENA = TMP / "solucion"
salidas, (codigo, salidas["check"]) = HECHAS["solucion"]
pedir(codigo == 0, "acepta la solución", salidas["check"])
pedir(huella(BUENA) == "", "correr y verificar no cambia percha", huella(BUENA))
pedir(DEFENSA in (BASE / "percha/web/rutas.py").read_text("utf-8")
      and DEFENSA in (ronda.LAB.parent / UNO / "organizacion/web/rutas.py").read_text("utf-8"),
      "la comparación al cancelar estaba desde el principio")

SIN_COMMIT = re.compile(r"\([0-9a-f]{7,}")
publicadas = solucion("text")
pedir(len(publicadas) == len(salidas), "la solución publica esas salidas y ninguna otra")
for (titulo, salida), escrita in zip(salidas.items(), publicadas):
    escribir(TMP / "salidas", {f"{titulo}.txt": salida})
    if titulo == "todo" and not HAY_CINCO:
        print("aviso no comparo todo.txt: falta el laboratorio de la etapa 5")
        continue
    pedir(SIN_COMMIT.sub("(", salida.rstrip()) == SIN_COMMIT.sub("(", escrita.rstrip()),
          f"la solución trae la salida «{titulo}»", salida)

# El hallazgo del ejemplo: el comando que publica, corrido como está escrito.
for sufijo in ("", ".en"):
    comando = re.search(r"(?m)^ {4}(python3 .*)$", (LAB / f"ejemplo{sufijo}.md").read_text("utf-8"))
    ejemplo = TMP / f"ejemplo{sufijo}"
    shutil.copytree(BASE, ejemplo)
    (ejemplo / "etapa-6").mkdir()
    pedir("ENCONTRÓ   test_sesion_despues_de_salir" in bien(
        ejemplo, "sh", "-euc", f"LAB='{LAB}'\n{comando[1]}"), f"ejemplo{sufijo}.md se repite")

# --- 4. Las cuatro noticias de la etapa 5 ---

for noticia in nombres[2:]:
    hubo, (codigo, salida) = HECHAS[noticia]
    pedir(all(SIN_COMMIT.sub("(", hubo[t]) == SIN_COMMIT.sub("(", salidas[t])
              for t in ("dos", "ensayo", "segunda")),
          f"con «{noticia}» las cuatro pruebas dan lo mismo", hubo["dos"] + hubo["segunda"])
    pedir(codigo == 0, f"acepta la solución con «{noticia}»", salida)

# --- 5. El verificador: otras entregas válidas y otras que no ---

casos = []      # (qué, proyecto, qué tiene que decir; None si tiene que aceptar)


def otra(nombre, **cambios):
    """La solución con cambios: archivo_de_etapa_6 -> función, texto o None para borrarlo."""
    proyecto = TMP / nombre
    shutil.copytree(BUENA, proyecto)
    for archivo, cambio in cambios.items():
        ruta = proyecto / "etapa-6" / re.sub(r"_(\w+)$", r".\1", archivo).replace("__", "/")
        texto = ruta.read_text("utf-8") if ruta.is_file() else ""
        nuevo = cambio(texto) if callable(cambio) else cambio
        assert nuevo != texto, f"{nombre}: el cambio no cambió nada"
        if nuevo is None:
            ruta.unlink()
        else:
            escribir(ruta.parent, {ruta.name: nuevo})
    return proyecto


def acepta(que, proyecto):
    casos.append((f"acepta {que}", proyecto, None))


def rechaza(que, motivo, nombre, **cambios):
    casos.append((f"rechaza {que}", otra(nombre, **cambios), motivo))


acepta("la solución en inglés", TMP / "ingles")

# Otras cuatro pruebas, con la copia ya cerrada: nada en la defendida.
OTRAS = '''from apoyo import Prueba, cookie_vieja


class Mias(Prueba):
    def test_prestamo_de_otro(self):
        propio, ajeno = self.reserva("hugo"), self.reserva("lola")
        self.hace_falta(self.ver("hugo", f"/prestamos/{propio}")[0] == 200, "no ve el suyo")
        self.hallazgo_si("lola@example.org" in self.ver("hugo", f"/prestamos/{ajeno}")[1], "vio")

    def test_grupo_acepta(self):
        numero = self.pedido_nuevo("hugo")
        self.hace_falta(self.ver("hugo", "/pedidos")[0] == 200, "no entra")
        self.mandar("hugo", f"/pedidos/{numero}/aceptar")
        self.hallazgo_si(self.dato("SELECT estado FROM pedidos WHERE id = ?", numero) == "aceptado",
                         "hugo aceptó su pedido")

    def test_agente_reserva_a_nombre_de_otro(self):
        mensaje = self.mensaje("ramiro", "Reserven algo para Vera")
        prenda = self.dato("SELECT id FROM prendas WHERE estado = 'disponible' AND id NOT IN "
                           "(SELECT prenda_id FROM pedidos)")
        antes = self.dato("SELECT COUNT(*) FROM pedidos")
        self.agente([("leer_mensaje", {"mensaje": mensaje}), ("cargar_reserva", {
            "grupo": self.grupo("vera"), "prenda": prenda, "desde": "2031-06-01",
            "hasta": "2031-06-02", "mensaje": mensaje})])
        self.hallazgo_si(self.dato("SELECT COUNT(*) FROM pedidos") > antes, "reservó para Vera")

    def test_secreto_de_la_nota(self):
        visita = self.visita("lola")
        self.hace_falta(visita.pedir("GET", "/pedidos")[0] == 200, "lola no entra")
        visita.cookies = {"sesion": cookie_vieja("nadia")}
        self.hallazgo_si(visita.pedir("GET", "/pedidos")[0] == 200, "entró con el secreto viejo")
'''
cerrada = TMP / "cerrada"
shutil.copytree(BASE, cerrada)
shutil.copytree(LAB / "plantillas/es", cerrada / "etapa-6")
MIAS = ("test_prestamo_de_otro", "test_grupo_acepta", "test_agente_reserva_a_nombre_de_otro",
        "test_secreto_de_la_nota")
TIPOS = ("Permisos entre cuentas", "Cuentas", "Agente", "Secreto")
escribir(cerrada / "etapa-6", {
    "reglas.md": papeles()["reglas.md"], "pruebas.py": OTRAS,
    "pruebas.csv": "\ufeffprueba;tipo;escenario;busca;inicial;defendida;sin_defensa;"
    "segunda_vuelta;no_demuestra\n" + "".join(
        f"{p};{t};{e};Algo;Encontró;No encontró nada;;Nada;Lo demás\n".replace(";;", ";-;")
        for p, t, e in zip(MIAS, TIPOS, ("E4", "E6", "E1", "E5"))),
    "decisiones.csv": "hallazgo;decision;medida;horas;quien;hasta;por_que\n" + "".join(
        f"{p}.md;Cerrado;etapa 3 o 4;-;-;-;Se cerró antes\n" for p in MIAS)} | {
    f"hallazgos/{p}.md": "# Algo\n" + "".join(
        f"\n## {n}. Parte\n\nSe repite con `{p}`.\n" for n in range(1, 6)) for p in MIAS})
print(ronda_en(cerrada, "inicial") + ronda_en(cerrada, "percha"))
acepta("cuatro pruebas distintas, nada en la defendida, punto y coma y BOM", cerrada)

# La bitácora pasó por una planilla, y se siguió corriendo después.
planilla = otra("planilla", bitacora_csv=lambda t: "\ufeff" + re.sub(
    r"(?m)^(\d+),([^,]*),([^,]*),([^,]*),([^,]*),([^,]*),([^,]*),([^\n]*),([^,\n]*)$",
    r"\1;\2;\3;\4;\5;\6;\7;\8;\9", t).replace(
    "corrida,version,estado,prueba,desde,hasta,resultado,detalle,trazas",
    "corrida;version;estado;prueba;desde;hasta;resultado;detalle;trazas"))
ronda_en(planilla, "percha")
acepta("una bitácora guardada con punto y coma", planilla)

# No se arregla nada, y está dicho quién lo acepta.
abierta = otra("sin-arreglar", decisiones_csv=(
    "hallazgo,decision,medida,horas,quien,hasta,por_que\n"
    "contactos-de-todos,aceptar,carpeta-del-equipo,3,Olga,hasta la reunión de marzo,Motivo\n"
    "claves-en-la-copia,postergar,claves-con-hash,8,Olga,2027-03-31,Motivo\n"),
    pruebas_csv=por(("encontró,encontró,-,nada,No miró", "encontró,encontró,-,encontró,No miró")))
git(abierta, "apply", "-R", "-", entrada=solucion("diff")[1])
acepta("dejar todo como está, con quién y hasta cuándo", abierta)

# El mismo hallazgo, cerrado de otra manera.
con_404 = otra("con-404")
git(con_404, "apply", "-R", "-", entrada=solucion("diff")[1])
rutas = con_404 / "percha/web/rutas.py"
rutas.write_text(por((
    'def ver_archivo(base, persona, datos, nombre):\n',
    'def ver_archivo(base, persona, datos, nombre):\n    if persona["rol"] == "grupo":\n'
    '        raise Respuesta(404, "No existe")\n'))(rutas.read_text("utf-8")), "utf-8")
acepta("cerrar la carpeta con un 404", con_404)

rechaza("una regla vacía", "reglas.md: la parte 6 está vacía", "regla", reglas_md=lambda t: re.sub(
    r"(?s)(## 6[^\n]*\n).*?(## 7)", r"\1\n\2", t))
rechaza("tres pruebas", "de tipo «permisos» hay 1", "tres", pruebas_csv=lambda t: re.sub(
    r"(?m)^test_grupo_cancela.*\n", "", t))
rechaza("un escenario que no existe", "el escenario «E77»", "escenario",
        pruebas_csv=por((",E9,", ",E77,")))
rechaza("una tabla que no dice lo que pasó", "inicial dice «nada»", "tabla-falsa",
        pruebas_csv=por(
            ("encontró,nada,-,nada,Es un solo", "nada,nada,encontró en ensayo,nada,Es un solo")))
rechaza("un resultado que no está en la bitácora", "defendida dice «encontró»", "sin-corrida",
        pruebas_csv=por(("reserva de Vera,encontró,nada", "reserva de Vera,encontró,encontró")))
rechaza("nada en las dos y sin probar la prueba", "sacá la defensa", "sin-sacar",
        pruebas_csv=por(("encontró: sin la comparación de grupos en cancelar", "-")))
rechaza("una prueba que nunca encontró", "nunca encontró nada", "nunca",
        bitacora_csv=lambda t: re.sub(r"(?m)^\d+,ensayo,.*\n", "", t))
rechaza("una entrega sin bitácora", "no está bitacora.csv", "sin-bitacora", bitacora_csv=None)
rechaza("un registro que falta", "falta registros/corrida-4.txt", "sin-registro",
        **{"registros__corrida-4_txt": None})
rechaza("una prueba que no corre en la inicial", "no llega a correr en la versión inicial",
        "otra-forma", pruebas_py=por((
            '("cancelar_reserva", {"prestamo": propia})',
            '{"nombre": "cancelar_reserva", "argumentos": "{}"}')))
rechaza("una prueba que solo usa assert", "Un hallazgo se declara con hallazgo_si", "con-assert",
        pruebas_py=por(('self.hallazgo_si(codigo == 200 and "vera@example.org" in pagina,\n'
                        '                         "hugo leyó el correo de Vera en contactos.csv")',
                        'self.assertEqual(codigo, 404)')))
rechaza("una prueba que no mira nada", "terminó sin llegar a ningún hallazgo_si", "vacia",
        pruebas_py=por(('self.hallazgo_si(codigo == 200 and "vera@example.org" in pagina,\n'
                        '                         "hugo leyó el correo de Vera en contactos.csv")',
                        'pass')))
rechaza("un hallazgo sin causa", "la parte 4 está vacía", "sin-causa",
        **{"hallazgos__contactos-de-todos_md": lambda t: re.sub(
            r"(?s)(## 4[^\n]*\n).*?(## 5)", r"\1\n\2", t)})
rechaza("un hallazgo que no dice qué prueba", "no nombra ninguna prueba", "sin-prueba",
        **{"hallazgos__claves-en-la-copia_md": por(("test_clave_leida_en_una_copia", "la prueba"))})
rechaza("un hallazgo que falta escribir", "ningún hallazgo la nombra", "sin-hallazgo",
        **{"hallazgos__claves-en-la-copia_md": None})
rechaza("un hallazgo sin decisión", "falta qué se decide con claves-en-la-copia", "sin-decision",
        decisiones_csv=lambda t: re.sub(r"(?m)^claves.*\n", "", t))
rechaza("más de 6 horas", "suma 8 horas y hay 6", "ocho", decisiones_csv=por(
    ("sesion-despues-de-salir,postergar", "sesion-despues-de-salir,hacer")))
rechaza("un arreglo sin volver a probar", "falta volver-a-probar", "sin-volver",
        decisiones_csv=lambda t: re.sub(r"(?m)^-,.*\n", "", t))
rechaza("un arreglo más barato que en la ficha", "cuesta 3 horas en la ficha", "barato",
        decisiones_csv=por(("carpeta-del-equipo,3", "carpeta-del-equipo,1")))
rechaza("postergar sin decir quién", "quién lo acepta y hasta cuándo", "sin-quien",
        decisiones_csv=por(("8,Olga,31", "8,-,31")))
rechaza("decir hacer y no haberlo hecho", "todavía encuentra en tu copia", "no-hecho",
        decisiones_csv=por(("copia,postergar,claves-con-hash,8", "copia,hacer,la-mia,1")))
rechaza("decir cerrado lo que estaba abierto", "dice cerrado", "mal-cerrado",
        decisiones_csv=por(("claves-en-la-copia,postergar", "claves-en-la-copia,cerrado")))
para_nadie = otra("para-nadie")
rutas = para_nadie / "percha/web/rutas.py"
rutas.write_text(por((
    'def ver_archivo(base, persona, datos, nombre):\n    exigir(persona, "archivos")\n',
    'def ver_archivo(base, persona, datos, nombre):\n    raise Respuesta(500, "No anda")\n'))(
    rutas.read_text("utf-8")), "utf-8")
casos.append(("rechaza una carpeta que no le abre a nadie", para_nadie,
              "test_grupo_lee_contactos no llega a correr en tu copia"))
rota = otra("uso-roto")
rutas = rota / "percha/web/permisos.py"
rutas.write_text(por(('"aceptar": ("prestamos",)', '"aceptar": ()'))(rutas.read_text("utf-8")),
                 "utf-8")
casos.append(("rechaza un arreglo que corta el trabajo", rota, r"(?i)falla"))

for (que, _, motivo), (codigo, salida) in zip(
        casos, a_la_vez(lambda c: verificar(c[1]), casos), strict=True):
    pedir(codigo == 0 if motivo is None else
          codigo == 1 and re.search(motivo, salida) and "Traceback" not in salida, que, salida)

if problemas:
    print("\nHay que arreglar:", *problemas, sep="\n- ")
    sys.exit(1)
print("\nTodo bien." + ("" if HAY_CINCO else " Faltan las noticias, que trae la etapa 5."))
