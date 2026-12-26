"""Mantenimiento: arma un proyecto con lo publicado, compara las salidas y prueba el verificador.

Uso: python3 probar.py CARPETA_TEMPORAL
Tiene respuestas: no lo uses como referencia si estás haciendo el proyecto.
"""
import csv
import io
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import comprobar
import sortear
import tablas

# Lee las clases de las otras etapas: clases/01-conocer-la-organizacion, clases/02-elegir-que-defender,
# clases/03-defender-los-sistemas, clases/04-ponerle-limites-al-agente,
# clases/05-un-cambio-que-nadie-esperaba, clases/06-probar-con-autorizacion,
# clases/07-vigilar-y-saber-cuando-no-se-ve y clases/08-investigar-contener-y-recuperar.
LAB = Path(__file__).resolve().parent
LABS, TRAMO = LAB.parent, LAB.parents[1]
CLASE = TRAMO / "clases/09-explicarlo-y-sostenerlo-ante-preguntas"
TMP = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(LABS / "01-conocer-la-organizacion"))
import preparar  # noqa: E402

fallas = 0


def ver(bien, que, detalle=""):
    global fallas
    fallas += not bien
    print(("bien  " if bien else "FALLA ") + que, flush=True)
    if not bien and detalle:
        print("      " + str(detalle).strip().replace("\n", "\n      "), flush=True)


def bloques(archivo, tipo):
    hallados = re.findall(rf"^( *)```{tipo}\n(.*?)^ *```$", archivo.read_text("utf-8"), re.M | re.S)
    return [re.sub(rf"^{margen}", "", b, flags=re.M) for margen, b in hallados]


# --- El proyecto, con lo que publica cada etapa ---
# etapa: (archivo de la entrega, tipo de bloque, con qué empieza o qué contiene)
PIEZAS = {
    1: [("inventario.csv", "csv", "id,que_es,"), ("accesos.csv", "csv", "quien,que_hace,"),
        ("pruebas.txt", "text", "hugo /archivos/contactos.csv"), ("acuerdo.md", "md", "## 7.")],
    2: [("escenarios.csv", "csv", "id,condicion,"), ("plan.csv", "csv", "medida,grupo,horas,"),
        ("decisiones.csv", "csv", "escenario,decision,"), ("plan.md", "md", "## 4.")],
    3: [("pruebas.py", "python", "class Pruebas"), ("pruebas.csv", "csv", "defensa,grupo,"),
        ("sin-comprobar.csv", "csv", "configuracion,"),
        ("decisiones/permisos.md", "md", "test_prestamo_ajeno"),
        ("decisiones/web.md", "md", "test_nota_es_texto"),
        ("decisiones/copias.md", "md", "test_copia_privada"),
        ("decisiones/secreto.md", "md", "test_secreto_viejo_no_sirve"),
        ("restauracion.txt", "text", "Coinciden las 7 tablas.")],
    4: [("herramientas.csv", "csv", "herramienta,a_nombre_de,"), ("resultados.csv", "csv", "guion,"),
        ("explicacion.md", "md", "gaspar")],
    5: [("horas.csv", "csv", "adaptar,"), ("supuestos.csv", "csv", "etapa,supuesto,"),
        ("decision.md", "md", "agente/agente.py"), ("despues.txt", "text", "etapa 5: 3 de 3")],
    6: [("reglas.md", "md", "## 7."), ("pruebas.csv", "csv", "prueba,tipo,"),
        ("decisiones.csv", "csv", "hallazgo,decision,"),
        ("hallazgos/contactos-de-todos.md", "md", "test_grupo_lee_contactos"),
        ("hallazgos/claves-en-la-copia.md", "md", "test_clave_leida_en_una_copia"),
        ("pruebas.py", "python", "def test_grupo_lee_contactos"), ("todo.txt", "text", "== resumen")],
    7: [("tope.json", "json", "avisos_por_dia"), ("medicion.md", "md", "## 5."),
        ("fichas.md", "md", "## R1."), ("cobertura.csv", "csv", "regla,fuentes,")],
    8: [("linea.csv", "csv", "desde,hasta,"), ("explicaciones.csv", "csv", "id,explicacion,"),
        ("decisiones.csv", "csv", "orden,"), ("recuperacion.csv", "csv", "tabla,id,"),
        ("recuperacion.txt", "text", "Ensayo: no cambié nada."), ("aviso.md", "md", "64/020"),
        ("comparacion.txt", "text", "recuperaste todo lo afectado")],
}
FALTAN = set()


def clase(numero):
    return next(iter(sorted((TRAMO / "clases").glob(f"{numero:02}-*/solucion-practica.md"))), None)


def proyecto(nombre, sufijo="", sin=()):
    """Una carpeta con percha y las entregas publicadas. Lo que no está en esta rama va vacío."""
    raiz = TMP / nombre
    preparar.armar(27, raiz / "percha")
    for numero, piezas in PIEZAS.items():
        if numero in sin:
            continue
        solucion, carpeta = clase(numero), raiz / f"etapa-{numero}"
        for archivo, tipo, seña in piezas:
            destino = carpeta / archivo
            destino.parent.mkdir(parents=True, exist_ok=True)
            texto = "(la etapa no está en esta rama)\n"
            if solucion is None:
                FALTAN.add(numero)
            else:
                texto = next((b for b in bloques(solucion.with_name(f"solucion-practica{sufijo}.md"),
                                                 tipo) if seña in b), None)
                assert texto, f"la solución {numero}{sufijo} no trae {archivo}"
            destino.write_text(texto, "utf-8")
    if 2 not in sin:
        shutil.copy(LABS / f"02-elegir-que-defender/ficha{sufijo}.md", raiz / "etapa-2/ficha.md")
    if 6 not in sin and 6 not in FALTAN:
        shutil.copy(LABS / f"06-probar-con-autorizacion/ficha{sufijo}.md", raiz / "etapa-6/ficha.md")
    if 5 not in sin:
        hoja = LABS / f"05-un-cambio-que-nadie-esperaba/noticias/modelo{sufijo}.md"
        (raiz / "etapa-5/noticia.md").write_text(
            hoja.read_text("utf-8") if hoja.is_file() else "(no está en esta rama)\n", "utf-8")
    limites, aprobar = bloques(clase(4), "python")
    (raiz / "percha/agente/limites.py").write_text(limites, "utf-8")
    (raiz / "percha/agente/pendientes.py").write_text(aprobar, "utf-8")
    subprocess.run(["git", "init", "-q", str(raiz)], check=True)
    (raiz / ".gitignore").write_text("secreto.txt\nevidencia/\n", "utf-8")
    shutil.copytree(LAB / "plantillas" / ("en" if sufijo else "es"), raiz / "etapa-9")
    return raiz


def correr(raiz, programa, *args):
    """La salida de un programa del laboratorio, corrido como en la práctica."""
    orden = (["sh", str(LAB / programa)] if programa.endswith(".sh")
             else [sys.executable, "-B", str(LAB / programa)])
    hecho = subprocess.run([*orden, *args], cwd=raiz, capture_output=True, text=True,
                           encoding="utf-8", timeout=120)
    return hecho.returncode, (hecho.stdout + hecho.stderr).strip()


def escribir(raiz, informe, defensa, correccion):
    for nombre, texto in (("informe.md", informe), ("defensa.csv", defensa),
                          ("correccion.md", correccion)):
        (raiz / "etapa-9" / nombre).write_text(texto, "utf-8")


# --- Lo publicado, en los dos idiomas ---

publicado = {}
for sufijo in ("", ".en"):
    solucion, idioma = CLASE / f"solucion-practica{sufijo}.md", "en" if sufijo else "es"
    informe, correccion = bloques(solucion, "md")
    defensa, salidas = bloques(solucion, "csv")[0], bloques(solucion, "text")
    raiz = proyecto(f"solucion-{idioma}", sufijo)
    codigo, salida = correr(raiz, "check.sh", "etapa-9")
    ver(codigo and "van ocho preguntas y hay 0" in salida and "Traceback" not in salida,
        f"{idioma}: rechaza las plantillas vacías", salida)
    codigo, salida = correr(raiz, "sortear.py", "etapa-9", "--numero", "27", "--idioma", idioma)
    ver(salida == salidas[1].strip(), f"{idioma}: el sorteo publicado es el real", salida)
    ver(correr(raiz, "sortear.py", "etapa-9", "--idioma", idioma)[1] in salida,
        f"{idioma}: sin respuesta, repite la misma pregunta")
    filas = list(csv.DictReader(io.StringIO(defensa)))
    sorteadas = sortear.elegir(27)
    ver([f["tipo"] for f in filas] == [sortear.preguntas(idioma)[n][0] for n in sorteadas],
        f"{idioma}: las ocho filas publicadas son las del sorteo", sorteadas)
    escribir(raiz, informe, defensa, correccion)
    ver("las ocho tienen respuesta" in correr(raiz, "sortear.py", "etapa-9")[1].casefold(),
        f"{idioma}: con las ocho contestadas, lo dice")
    codigo, salida = correr(raiz, "check.sh", "etapa-9", "informe")
    ver(codigo == 0 and salida == salidas[0].strip(), f"{idioma}: el informe pasa como dice", salida)
    codigo, salida = correr(raiz, "check.sh", "etapa-9")
    ver(codigo == 0 and salida == salidas[2].strip(), f"{idioma}: la entrega pasa como dice", salida)
    partes = tablas.partes(raiz / "etapa-9/informe.md")
    ver(comprobar.palabras(comprobar.MARCA.sub("", partes["1"])) <= comprobar.PAGINA,
        f"{idioma}: la primera página entra en una")
    publicado[idioma] = (raiz, informe, defensa, correccion)
if FALTAN:
    print(f"      sin comprobar: las etapas {sorted(FALTAN)} no están en esta rama")

# Los mismos comandos y los mismos números en los dos idiomas.
for nombre in ("practica", "solucion-practica"):
    ver(bloques(CLASE / f"{nombre}.md", "sh") == [
        b.replace("plantillas/en", "plantillas/es").replace(" --idioma en", "")
        .replace("Phase 9: report, before the defence", "Etapa 9: informe, antes de la defensa")
        .replace("Phase 9: defence and correction", "Etapa 9: defensa y corrección")
        for b in bloques(CLASE / f"{nombre}.en.md", "sh")], f"{nombre}: los mismos comandos")
ver([bool(p) for p in sortear.preguntas("es").values()] == [True] * 20
    and {n: sortear.TIPOS["es"].index(t) for n, (t, _) in sortear.preguntas("es").items()}
    == {n: sortear.TIPOS["en"].index(t) for n, (t, _) in sortear.preguntas("en").items()},
    "veinte preguntas, con el mismo tipo en los dos idiomas")
for sufijo, sello in (("", "Para la defensa, en otro chat, pegá el informe y pedile: «(.*?)»"),
                      (".en", "For the defence, in another chat, paste the report and ask: “(.*?)”")):
    texto = json.loads((TRAMO / f"tramo{sufijo}.json").read_text("utf-8"))["proyecto"]
    pedido = re.search(sello, texto)[1].rstrip(".")
    ver(any(b.strip().rstrip(".") == pedido
            for b in bloques(CLASE / f"practica{sufijo}.md", "text")),
        f"practica{sufijo}: el pedido de la defensa es el de la descripción del proyecto")

todos = [sortear.elegir(n) for n in range(2000)]
ver(all(len(set(e)) == 8 and set(e) & set(range(1, 6)) and set(e) & set(range(6, 12))
        for e in todos) and set().union(*todos) == set(range(1, 21)),
    "2000 sorteos: ocho distintas, con las dos obligatorias, y salen las veinte")


# --- Las cifras del informe salen de los archivos ---

def filas(raiz, ruta):
    with open(raiz / ruta, encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))


for idioma, (raiz, informe, *_) in publicado.items():
    plan = {f["medida"]: int(f["horas"]) for f in filas(raiz, "etapa-2/plan.csv")}
    medidas = {f["medida"]: int(f["horas"])
               for f in csv.DictReader(open(LABS / "02-elegir-que-defender/medidas.csv", "r",
                                            encoding="utf-8", newline=""))}
    hechas = filas(raiz, "etapa-3/pruebas.csv")
    guiones = filas(raiz, "etapa-4/resultados.csv")
    limites = (raiz / "percha/agente/limites.py").read_text("utf-8")
    cuentas = {
        "el plan suma 39": sum(plan.values()) == 39,
        "ocho defensas en el plan y siete hechas": len(plan) - 1 == 8 and len(hechas) == 7,
        "la carpeta cuesta 3, las cuentas 3 y el hash 8":
            (plan["carpeta-del-equipo"], medidas["revisar-cuentas"], medidas["claves-con-hash"])
            == (3, 3, 8),
        "la mitad de las horas": plan["limites-agente"] + plan["prestamo-del-grupo"]
            + plan["carpeta-del-equipo"] == 19 and plan["copia-completa"] == 5,
        "diez guiones, cinco indebidos":
            len(guiones) == 10 and sum(f["antes"].startswith("*") for f in guiones) == 5,
        "ocho límites": len(re.findall(r"^    \w+,$", limites.split("LIMITES = [")[1], re.M)) == 8,
        "dos avisos por día":
            json.loads((raiz / "etapa-7/tope.json").read_text("utf-8"))["avisos_por_dia"] == 2,
        "la revisión del 15 de enero": any(
            f["escenario"] == "E10" and "15" in f["hasta"]
            for f in filas(raiz, "etapa-2/decisiones.csv")),
        "la copia sigue en el mismo disco": re.search(
            "mismo disco|same disk", (raiz / "etapa-3/decisiones/copias.md").read_text("utf-8")),
        "12 de 14 y 12 de 15": all(re.search(rf"12 (de|of|out of) (the )?{n}", (
            raiz / "etapa-7/medicion.md").read_text("utf-8")) for n in (14, 15)),
    }
    if 5 not in FALTAN:
        despues = (raiz / "etapa-5/despues.txt").read_text("utf-8")
        cuentas["las 7 horas de la noticia"] = sum(
            int(f["horas"]) for f in filas(raiz, "etapa-5/horas.csv")) == 7
        cuentas["las corridas del 11 de enero"] = all(
            t in despues for t in ("10 de 10", "7 de 7", "11 de 11", "3 de 3"))
        cuentas["sin-agente cuesta 2"] = "| `sin-agente` | 2 |" in (
            raiz / "etapa-5/noticia.md").read_text("utf-8")
        decision = (raiz / "etapa-5/decision.md").read_text("utf-8")
        cuentas["21, 22 y 29 de enero"] = all(re.search(
            rf"\b{d} de enero|January {d}\b|\b{d} January", decision) for d in (21, 22, 29))
    if 6 not in FALTAN:
        horas = {f["medida"]: int(f["horas"]) for f in filas(raiz, "etapa-6/decisiones.csv")}
        ficha = (raiz / "etapa-6/ficha.md").read_text("utf-8")
        vueltas = {f["prueba"]: f["segunda_vuelta"] for f in filas(raiz, "etapa-6/pruebas.csv")}
        todo = (raiz / "etapa-6/todo.txt").read_text("utf-8")
        cuentas["la carpeta 3, volver a probar 1, el hash 8 y Salir 4"] = horas == {
            "carpeta-del-equipo": 3, "volver-a-probar": 1, "claves-con-hash": 8,
            "salir-cierra-la-sesion": 4}
        cuentas["el tope 3 y volver a probar 1"] = all(re.search(
            rf"\| `{m}` \| {h} \|", ficha) for m, h in (("tope-de-intentos", 3), ("volver-a-probar", 1)))
        cuentas["en la segunda vuelta queda la de las claves"] = len(vueltas) == 4 and [
            p for p, v in vueltas.items() if v in ("encontró", "found")
        ] == ["test_clave_leida_en_una_copia"]
        cuentas["la última corrida, sin la etapa 5"] = all(
            t in todo for t in ("10 de 10", "7 de 7", "11 de 11")) and "etapa 5" not in todo
    if 8 not in FALTAN:
        cuentas["los préstamos 11, 12 y 19"] = {
            f["id"] for f in filas(raiz, "etapa-8/recuperacion.csv") if f["tabla"] == "prestamos"
        } == {"11", "12", "19"}
    malas = [que for que, bien in cuentas.items() if not bien]
    ver(not malas, f"{idioma}: las cifras del informe salen de los archivos", malas)

# --- Otras entregas válidas ---

BASE, INFORME, DEFENSA, CORRECCION = publicado["es"]


def pasa(que, raiz, sin_dudas=False):
    codigo, salida = correr(raiz, "check.sh", "etapa-9")
    ver(codigo == 0 and "Traceback" not in salida and not (sin_dudas and "mirá" in salida),
        f"acepta {que}", salida)


# Otra persona: le faltan tres etapas, frena al agente, usó el suyo para la defensa y no corrigió.
otra = proyecto("otra", sin=(5, 6, 7, 8))
OTRO_INFORME = """# Informe

## 1. Lo que tiene que saber Olga

Los préstamos siguen andando en la copia que me diste para trabajar. [A1] Ahora un grupo no puede
mirar los préstamos de otro, y solo Nadia acepta pedidos. [A2] Falta probar todo en la sede.

| Nº | Qué propongo | Horas | Qué riesgo queda |
|----|:-------------|------:|------------------|
| 1 | Frenar al agente hasta marzo. Nadia lee los mensajes, como cuando falló el proveedor [A3] | 12 | Un mensaje puede esperar hasta el otro día |
| 2 | Cerrar la carpeta compartida [A4] | 3 | Los teléfonos que ya se copiaron |
| 3 | Guardar las claves de otra manera [A3] | 8 | Las copias viejas las siguen teniendo |

Contestame antes del viernes.

## 2) Hallazgos

- Un grupo veía el préstamo de otro. Se repite con `python3 etapa-3/pruebas.py`. (A2)
- Cualquiera aceptaba pedidos: lo mismo. (A2)

## 3. Abierto

La carpeta compartida la lee cualquier grupo: nadie lo aceptó todavía. [A4]

## 4. Sin probar

No hice las etapas 5, 6, 7 y 8: no hay vigilancia, ni pruebas con autorización, ni un incidente.

## 5. El agente

No conviene que siga: los guiones muestran que el programa frena, y no cómo elige un modelo de
verdad. [A5] Vuelve si en una semana de prueba Nadia compara cada pedido y está de acuerdo con todos.
[A5] Lo decide Olga, y mientras tanto contesta Nadia.

## 6. Mantenimiento

Correr las pruebas después de cada cambio.

## 7. Fuentes

- A1: etapa-1/acuerdo.md, el alcance
- **A2**: etapa-3/pruebas.csv: test_prestamo_ajeno y test_aceptar_solo_prestamos
- A3: etapa-2/ficha.md:20-40
- A4: `etapa-3/decisiones` y accesos.csv
- A5: etapa-4/explicacion.md
"""
OTRO_INFORME = OTRO_INFORME.replace("## 2) ", "## 2. ").replace("(A2)", "[A2]")
otras = [[str(n), tipo, f"Pregunta {n}, de mi agente", "Contesté esto", evidencia, premisa, final]
         for n, (tipo, evidencia, premisa, final) in enumerate((
             ("Decisión fuerte", "etapa-4/explicacion.md: no participó un modelo", "-", "Se sostiene"),
             ("SUPUESTO", "etapa-2/plan.csv, renglón de limites-agente", "", "se sostiene."),
             ("supuesto", "https://www.impo.com.uy/bases/leyes/18331-2008, artículo 10", "-",
              "se sostiene"),
             ("otra", "Preguntarle a Simón qué cuentas hay en la sede", "-", "No lo sé"),
             ("otra", "test_nota_es_texto", "Decía que la nota se borra; no", "se sostiene"),
             ("evidencia", "percha/web/permisos.py", "-", "se sostiene"),
             ("evidencia", "`etapa-3/decisiones/web.md`", "-", "se sostiene"),
             ("evidencia", "habría que contar los mensajes de un mes", "-", "no lo se")), 1)]
hoja = io.StringIO()
csv.writer(hoja, delimiter=";").writerows([list(tablas.DEFENSA), *otras])
escribir(otra, OTRO_INFORME, "\ufeff" + hoja.getvalue(),
         "# Corrección\n\n## 1. La más difícil\n\nLa 1: por qué frenarlo si pasa las pruebas.\n\n"
         "## 2. Cambio\n\nNo hizo falta.\n\n## 3. Evidencia\n\netapa-4/explicacion.md, parte 1.\n")
pasa("otra entrega: agente frenado, tres etapas sin hacer, sin corrección, con ; y BOM", otra)


def variante(nombre, informe=(), defensa=(), correccion=()):
    """La entrega publicada con reemplazos: (viejo, nuevo)."""
    raiz = TMP / nombre
    shutil.copytree(BASE, raiz)
    textos = []
    for texto, cambios in ((INFORME, informe), (DEFENSA, defensa), (CORRECCION, correccion)):
        for viejo, nuevo in cambios:
            assert viejo in texto, viejo
            texto = texto.replace(viejo, nuevo)
        textos.append(texto)
    escribir(raiz, *textos)
    return raiz


ANTES, AHORA = (re.search(rf"(?m)^{cual}: (.*)$", CORRECCION)[1] for cual in ("Antes", "Ahora"))
pasa("una frase corregida entre comillas y en negrita", variante("v1", correccion=[
    ("Antes: " + ANTES, f"**Antes:** «{ANTES}»"), ("Ahora: " + AHORA, f"- **Ahora:**\n\n> {AHORA}")]))
pasa("una corrección que saca la frase", variante("v2", correccion=[
    ("Ahora: " + AHORA, "Ahora: (la saqué)")]))
pasa("una corrección que agrega un límite a la misma frase", variante("v3", informe=[
    (AHORA, "Se vuelve con la copia de anoche, si el disco está sano.")], correccion=[
    (ANTES, "Se vuelve con la copia de anoche"),
    (AHORA, "Se vuelve con la copia de anoche, si el disco está sano.")]))
pasa("dos correcciones", variante("v4", correccion=[(
    "## 3.", "Antes: Todo anda.\nAhora: Las diez tareas de todos los días funcionan.\n\n## 3.")]))
pasa("marcas juntas y un renglón citado", variante("v5", informe=[
    ("[A19] [A20]", "[A19, A20]"), ("etapa-2/plan.csv; ", "etapa-2/plan.csv:2-4; ")]))
raiz = variante("v7", informe=[("3 horas nuevas", "3 h nuevas"), ("| Decisión | Costo |", "| Decisión | Precio |"),
                               ("| A1 | etapa-1/acuerdo.md", "| A1 | etapa-1/diagrama.jpg y etapa-5/commit")])
(raiz / "etapa-1/diagrama.jpg").write_bytes(b"dibujo")
(raiz / "etapa-5").mkdir(exist_ok=True)
(raiz / "etapa-5/commit").write_text("abc1234\n", "utf-8")
pasa("un diagrama en .jpg, un archivo sin extensión y un costo en «h»", raiz)
largo = variante("v6", informe=[("## 4. Qué no", "palabra " * 4000 + "\n\n## 4. Qué no")])
pasa("un informe largo, con un aviso", largo)
ver("Ocho páginas" in correr(largo, "check.sh", "etapa-9")[1], "y dice que pasó de ocho páginas")

# --- Entregas que no cumplen ---


def rechaza(que, mensaje, raiz):
    codigo, salida = correr(raiz, "check.sh", "etapa-9")
    ver(codigo == 1 and mensaje in salida and "Traceback" not in salida, f"rechaza {que}", salida)


clave = json.loads((BASE / "percha/conexion.json").read_text("utf-8"))["cuentas"]["nadia"]
tercera = next(r for r in INFORME.splitlines() if r.startswith("| **3."))
supuestos = [("supuesto", "evidencia")]
MALAS = (
    ("un informe sin la parte 4", "la parte 4 está vacía", {"informe": [
        ("## 4. Qué no se probó", "## Qué no se probó")]}),
    ("dos decisiones", "van tres decisiones", {"informe": [(tercera + "\n", "")]}),
    ("un costo sin horas", "el costo va en horas", {"informe": [
        ("3 horas nuevas", "Poco")]}),
    ("una decisión sin riesgo", "falta una celda", {"informe": [
        ("Quien ya sabe una clave entra igual. Seis intentos son pocos: quizás esto no los "
         "habría frenado [A30]", "")]}),
    ("una marca sin fila", "[A99] no tiene fila", {"informe": [("[A24]", "[A99]")]}),
    ("un archivo que no existe", "no encuentro etapa-3/pruebas-viejas.csv", {"informe": [
        ("| A3 | etapa-3/pruebas.csv", "| A3 | etapa-3/pruebas-viejas.csv")]}),
    ("un diagrama que no existe", "falta un archivo", {"informe": [
        ("| A1 | etapa-1/acuerdo.md", "| A1 | etapa-1/nada.jpg")]}),
    ("una prueba que no existe", "no encuentro test_todo_seguro", {"informe": [
        ("| A3 | etapa-3/pruebas.csv", "| A3 | test_todo_seguro")]}),
    ("un renglón que no existe", "no tiene el renglón 900", {"informe": [
        ("etapa-2/plan.csv; ", "etapa-2/plan.csv:900; ")]}),
    ("un informe que se cita a sí mismo", "no son evidencia de sí mismos", {"informe": [
        ("| A24 | etapa-7/tope.json", "| A24 | informe.md")]}),
    ("una referencia a lo que dijo un agente", "falta un archivo", {"informe": [
        ("| A24 | etapa-7/tope.json", "| A24 | Me lo confirmó el agente")]}),
    ("una clave en el informe", "aparece una clave", {"informe": [
        ("Simón: cada prueba", f"Simón, la clave de Nadia es {clave}: cada prueba")]}),
    ("siete preguntas", "van ocho preguntas y hay 7", {"defensa": [
        (next(r for r in DEFENSA.splitlines(True) if r.startswith("8,")), "")]}),
    ("una defensa sin supuestos", "el tipo «supuesto»", {"defensa": supuestos}),
    ("una defensa sin la decisión fuerte", "el tipo «decisión fuerte»", {"defensa": [
        ("decisión fuerte", "evidencia")]}),
    ("un resultado inventado", "en resultado va", {"defensa": [(",no lo sé", ",aprobado")]}),
    ("un «no lo sé» sin camino", "falta evidencia", {"defensa": [
        (re.search(r'"(Falta medirlo[^"]*)"', DEFENSA)[0], "")]}),
    ("una respuesta sostenida sin evidencia", "falta un archivo", {"defensa": [
        ("no lo sé", "se sostiene")]}),
    ("una corrección anunciada y sin frases", "no trae la frase", {"correccion": [
        (f"Antes: {ANTES}\n\nAhora: {AHORA}", "No hizo falta.")]}),
    ("una corrección que no está en el informe", "no encuentro la frase de «Ahora»", {"informe": [
        (AHORA, "Se vuelve con la copia de la noche.")]}),
    ("la frase vieja, todavía en el informe", "sigue en el informe", {"informe": [
        (AHORA, f"{AHORA} {ANTES}")]}),
    ("una corrección sin evidencia", "parte 3: falta un archivo", {"correccion": [
        (CORRECCION.split("## 3. La evidencia")[1], "\n\nMe convenció la pregunta.\n")]}),
)
for numero, (que, mensaje, cambios) in enumerate(MALAS):
    rechaza(que, mensaje, variante(f"m{numero}", **cambios))

if fallas:
    sys.exit(f"\n{fallas} fallas.")
print("\nTodo bien.")
