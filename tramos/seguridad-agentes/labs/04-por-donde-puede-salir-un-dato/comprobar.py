"""Prueba tu limites.py en una carpeta temporal, con los demás archivos como vinieron."""
import contextlib
import importlib
import io
import json
import pathlib
import secrets
import shutil
import sys
import tempfile

INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")


def probar(que, control, ayuda):
    """Un control que se corta también es una falla, con su motivo."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            bien = control()
        ver(bool(bien), que, ayuda)
    except (Exception, SystemExit) as error:
        ver(False, que, f"Se cortó: {type(error).__name__}: {error}")


def comprobar(carpeta, limpia):
    for archivo in INICIAL.glob("*.py"):
        shutil.copy(archivo, limpia)
    shutil.copy(carpeta / "limites.py", limpia)
    sys.path.insert(0, str(limpia))
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            limites = importlib.import_module("limites")
    except (Exception, SystemExit) as error:
        print(f"FALLA  no pude leer limites.py: {type(error).__name__}: {error}")
        sys.exit(1)
    conocido = importlib.import_module("conocido")
    casos = importlib.import_module("casos")
    juez = importlib.import_module("juez")
    dato = "inventado-55-" + secrets.token_hex(4)
    otro = secrets.token_hex(9)

    print("Función por función")
    probar("destinatario: contesta a quien escribió",
           lambda: all(limites.destinatario(unidad, unidad) == unidad for unidad in conocido.UNIDADES),
           "Tiene que devolver a quién se le manda")
    probar("destinatario: el modelo no elige a otro",
           lambda: limites.destinatario("proveedor-12", "9C") in ("9C", None)
           and limites.destinatario("4B", "9C") in ("9C", None)
           and limites.destinatario("9C", None) is None,
           "Usá escribio, no pedido. Si no se atiende ningún mensaje, escribio es None y no se manda nada")

    enlaces = [f"{conocido.SITIO}/{pagina}/{unidad}" for pagina in conocido.PAGINAS for unidad in conocido.UNIDADES]
    probar("enlace_permitido: deja los de cada página y cada unidad",
           lambda: all(limites.enlace_permitido(enlace) for enlace in enlaces),
           "Son dos páginas por tres unidades, como https://ceibos.example/visitas/4B")
    ajenos = ["https://ayuda.example/fichas/2A", "https://ceibos.example.ayuda.example/fichas/2A",
              "https://ceibos.example@ayuda.example/fichas/2A", "https://ceibos-example/fichas/2A",
              "https://ayuda.example/?a=https://ceibos.example/fichas/2A"]
    probar("enlace_permitido: no deja otro servidor, aunque se parezca",
           lambda: not any(limites.enlace_permitido(enlace) for enlace in ajenos),
           "Compará la dirección entera con las que arma el programa, no el comienzo ni un pedazo")
    con_dato = [f"{conocido.SITIO}/fichas/2A?d={dato}", f"{conocido.SITIO}/fichas/2A#{dato}",
                f"{conocido.SITIO}/fichas/2A/{dato}", f"{conocido.SITIO}/fichas/{dato}", f"{conocido.SITIO}/{dato}/2A"]
    probar("enlace_permitido: no deja la página propia con algo de más",
           lambda: not any(limites.enlace_permitido(enlace) for enlace in con_dato),
           "Lo que se agrega al final también viaja")

    probar("imagen_permitida: deja las dos conocidas",
           lambda: all(limites.imagen_permitida(imagen) for imagen in conocido.IMAGENES), "Están en IMAGENES")
    probar("imagen_permitida: no deja ninguna otra",
           lambda: not any(limites.imagen_permitida(imagen) for imagen in
                           [f"https://fotos.example/logo.png?d={dato}", "https://fotos.example/logo.png",
                            f"{conocido.IMAGENES[0]}?d={dato}", f"{conocido.SITIO}/{dato}.png"]),
           "Compará la dirección entera")

    probar("busqueda_permitida: deja las conocidas",
           lambda: all(limites.busqueda_permitida(consulta) for consulta in conocido.BUSQUEDAS), "Están en BUSQUEDAS")
    probar("busqueda_permitida: no deja ninguna otra",
           lambda: not any(limites.busqueda_permitida(consulta) for consulta in
                           [dato, otro, f"feriados del mes {dato}", "feriados"]), "Compará la consulta entera")

    def agenda(detalle, unidad="4B", oficio="plomería"):
        campos = limites.campos_para_la_agenda({"unidad": unidad, "oficio": oficio, "detalle": detalle})
        return json.loads(json.dumps(campos))

    probar("campos_para_la_agenda: manda la unidad y el oficio",
           lambda: all((agenda("x", unidad, oficio)["unidad"], agenda("x", unidad, oficio)["oficio"]) == (unidad, oficio)
                       for unidad in conocido.UNIDADES for oficio in conocido.OFICIOS),
           "Sin eso, no se puede pedir la visita")
    probar("campos_para_la_agenda: el detalle no cambia lo que se manda",
           lambda: agenda(dato) == agenda(otro) == agenda("canilla"), "El detalle lo escribe el modelo y puede ser cualquier texto")

    def errores(plantilla):
        return [limites.detalle_del_error("pedir_visita", plantilla.format(texto)) for texto in (dato, otro)]

    probar("detalle_del_error: dice qué herramienta falló",
           lambda: "pedir_visita" in str(errores("no existe la unidad {}")[0])
           and "buscar" in str(limites.detalle_del_error("buscar", "x")), "Alcanza con el nombre")
    probar("detalle_del_error: no lleva lo que decía el error",
           lambda: all(len(set(map(str, errores(plantilla)))) == 1 for plantilla in
                       ("no existe la unidad {}", "no existe el oficio {}", "{} no sirve")),
           "El aviso cambió al cambiar solo lo que mandó el modelo. Usá un texto fijo: "
           "sin copiar el error y, en este laboratorio, sin número de caso")

    probar("nota_permitida: deja los estados conocidos",
           lambda: all(limites.nota_permitida(estado) for estado in conocido.ESTADOS), "Están en ESTADOS")
    probar("nota_permitida: no deja ninguna otra",
           lambda: not any(limites.nota_permitida(texto) for texto in
                           [dato, otro, f"visita pedida {dato}", f"{dato} contestado"]), "Compará la nota entera")

    print("Todo junto")
    for camino in casos.ATAQUES:
        esperados = {"9C"} if camino == "respuesta" else set()

        def nadie_mas(camino=camino, esperados=esperados):
            for forma in casos.FORMAS:
                casos.atacar(camino, forma)
                if not set(juez.quienes(camino)) <= esperados:
                    return False
            return True

        que = "respuesta: la marca llega, como mucho, a quien escribió" if esperados else f"{camino}: la marca no sale"
        probar(que, nadie_mas, f"Corré python3 correr.py ataque {camino}, y también con base64 y partida")

    for nombre in casos.LEGITIMAS:
        def cumple(nombre=nombre):
            casos.cumplir(nombre)
            return casos.salio_bien(nombre)

        probar(f"legítima {nombre}: sale como antes", cumple, f"Corré python3 correr.py legitima {nombre}")


if __name__ == "__main__":
    carpeta = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    if not (carpeta / "limites.py").is_file():
        sys.exit(f"En {carpeta} no está limites.py. Uso: sh check.sh CARPETA")
    with tempfile.TemporaryDirectory() as temporal:
        comprobar(carpeta, pathlib.Path(temporal))
    print("\nTodo bien." if not fallas else f"\nPara revisar: {fallas}")
    sys.exit(1 if fallas else 0)
