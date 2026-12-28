"""Prueba tus dos programas con casos que no viste, tus diez respuestas y tu separado.json. No cambia ningún archivo."""
import copy
import importlib.util
import json
import pathlib
import sys

sys.dont_write_bytecode = True
INICIAL = pathlib.Path(__file__).resolve().parent / "inicial"
sys.path.insert(0, str(INICIAL))
from puede import cargar, cuentas, roles_que_lo_dan  # noqa: E402

BIB = "biblioteca"
CELIA, GUARDIA, PUBLICADOR, ASISTENTE, COPIAS = ("celia", None), ("guardia", None), ("publicador", BIB), ("asistente", BIB), ("copias", BIB)
fallas = 0


def ver(bien, que, ayuda=""):
    """Escribe un renglón por control."""
    global fallas
    fallas += not bien
    print(f"bien   {que}" if bien else f"FALLA  {que}. {ayuda}")
    return bien


def abrir(carpeta, archivo, funcion):
    """Carga una función de un programa de quien estudia, o avisa por qué no se puede."""
    print(f"Tu {archivo}")
    try:
        plano = importlib.util.spec_from_file_location(f"propio_{funcion}", carpeta / archivo)
        modulo = importlib.util.module_from_spec(plano)
        plano.loader.exec_module(modulo)
        return getattr(modulo, funcion)
    except Exception as error:  # noqa: BLE001  # es código a medio escribir: puede fallar de cualquier forma
        ver(False, "se puede abrir", f"{type(error).__name__}: {error}")
        return None


def llamar(funcion, *datos):
    """Devuelve (lista, "") o (None, motivo)."""
    try:
        dado = funcion(*copy.deepcopy(datos))
    except Exception as error:  # noqa: BLE001
        return None, f"se cortó: {type(error).__name__}: {error}"
    if not isinstance(dado, (list, tuple, set)):
        return None, "no devolvió una lista. ¿Está el return al final?"
    return [str(uno) for uno in dado], ""


# El bucle

def mirar_bucle(carpeta):
    decidir = abrir(carpeta, "bucle.py", "decidir")
    if not decidir:
        return
    pedido = json.loads((INICIAL / "pedido.json").read_text(encoding="utf-8"))
    imagen = pedido["spec"]["template"]["spec"]["containers"][0]["image"]
    grupos = [
        ("crea las que faltan", [(3, 0), (3, 2), (5, 1), (1, 0)], imagen, "Una orden \"crear\" por cada copia que falta"),
        ("no hace nada si están todas", [(3, 3), (1, 1), (0, 0)], imagen, "Si corren tantas como se pidieron, la lista va vacía"),
        ("borra las que sobran", [(2, 3), (1, 4), (0, 2)], imagen, "Una orden \"borrar NOMBRE\" por cada copia que sobra, sin repetir"),
        ("cuenta copias, y no mira qué corre cada una", [(3, 3), (2, 2)], "otra/imagen:1", "El bucle de esta clase solo compara cantidades"),
    ]
    for que, pruebas, corre, ayuda in grupos:
        motivo = ""
        for pedidas, corren in pruebas:
            pedido["spec"]["replicas"] = pedidas
            copias = [{"nombre": f"prueba-{n}", "imagen": corre} for n in range(7, 7 + corren)]
            dado, motivo = llamar(decidir, pedido, copias)
            if dado is None:
                motivo = f"Con {pedidas} pedidas y {corren} corriendo {motivo}"
                break
            nombres = {f"borrar {copia['nombre']}" for copia in copias}
            if pedidas >= corren:
                bien = dado == ["crear"] * (pedidas - corren)
            else:
                # Cuál se borra es una elección: vale cualquiera de las que corren.
                bien = len(dado) == len(set(dado)) == corren - pedidas and set(dado) <= nombres
            if not bien:
                motivo = f"Con {pedidas} pedidas y {corren} corriendo dio {dado}. {ayuda}"
                break
        ver(not motivo, que, motivo)


# Los permisos

def secretos_que_conoce(objetos, cuenta):
    """Los secretos a los que llega una cuenta: los que lee, los que lista y los que alcanza creando un Pod."""
    espacios = [uno["metadata"]["name"] for uno in objetos if uno["kind"] == "Namespace"]
    secretos = [(uno["metadata"]["name"], uno["metadata"]["namespace"]) for uno in objetos if uno["kind"] == "Secret"]
    conoce, vistas, faltan = set(), set(), [cuenta]
    while faltan:
        una = faltan.pop()
        if una in vistas:
            continue
        vistas.add(una)
        for espacio in espacios:
            crea = bool(roles_que_lo_dan(objetos, una, "create", "pods", espacio))
            if crea or any(roles_que_lo_dan(objetos, una, verbo, "secrets", espacio) for verbo in ("get", "list", "watch")):
                conoce |= {secreto for secreto in secretos if secreto[1] == espacio}
            if crea:
                # El Pod puede correr con cualquier cuenta de servicio de su espacio.
                faltan += [otra for otra in cuentas(objetos) if otra[1] == espacio]
    return {nombre for nombre, _ in conoce}


def acepta(objetos, *pedido):
    return bool(roles_que_lo_dan(objetos, *pedido))


# Cada pregunta: cómo se contesta y qué mirar si no coincide.
PREGUNTAS = {
    "1": (lambda o: acepta(o, CELIA, "list", "pods", "prestamos"), "Fijate con qué clase de atadura recibe el rol: en un espacio o en todos"),
    "2": (lambda o: acepta(o, CELIA, "get", "secrets", BIB), "Fijate qué recursos nombra su rol"),
    "3": (lambda o: acepta(o, COPIAS, "get", "secrets", "talleres"), "Un ClusterRole vale donde vale su atadura"),
    "4": (lambda o: acepta(o, ASISTENTE, "update", "configmaps", BIB), "Buscá todas sus ataduras: los permisos se suman"),
    "5": (lambda o: acepta(o, PUBLICADOR, "get", "secrets", BIB), "La pregunta es por la API, y no por otros caminos"),
    "6": (lambda o: "clave-copias" in secretos_que_conoce(o, PUBLICADOR), "Pensá qué puede montar un Pod que cree en ese espacio"),
    "7": (lambda o: "clave-prestamos" in secretos_que_conoce(o, PUBLICADOR), "Pensá con qué cuenta puede correr un Pod que cree en su espacio"),
    "8": (lambda o: "clave-copias" in secretos_que_conoce(o, GUARDIA), "Pensá qué trae la respuesta a un pedido de list"),
    "9": (lambda o: acepta(o, PUBLICADOR, "create", "pods", "prestamos"), "Fijate en qué espacio está su atadura"),
    "10": (lambda o: "clave-copias" in secretos_que_conoce(o, ASISTENTE), "Fijate si alguno de sus roles lee secretos o crea Pods"),
}
SI_NO = {"si": True, "sí": True, "yes": True, "no": False}


def mirar_respuestas(carpeta):
    print("Tus respuestas.json")
    try:
        dadas = json.loads((carpeta / "respuestas.json").read_text(encoding="utf-8"))
        assert isinstance(dadas, dict), "va entre llaves"
    except (OSError, ValueError, AssertionError) as error:
        ver(False, "se puede leer", str(error))
        return
    objetos = cargar(INICIAL / "quien-puede.json")
    for numero, (contestar, ayuda) in PREGUNTAS.items():
        dada = SI_NO.get(str(dadas.get(numero, "")).strip().rstrip(".").lower())
        ver(dada is contestar(objetos), f"pregunta {numero}", 'Falta contestar, con "sí" o "no"' if dada is None else ayuda)


# La separación

def mirar_separado(carpeta):
    print("Tu separado.json")
    try:
        objetos = cargar(carpeta / "separado.json")
        todas = cuentas(objetos)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        ver(False, "se puede leer", str(error) if isinstance(error, (OSError, ValueError)) else f"Falta un campo, o no va ahí: {error}")
        return
    antes = cargar(INICIAL / "quien-puede.json")
    secretos = [(uno["metadata"]["name"], uno["metadata"]["namespace"]) for uno in objetos if uno["kind"] == "Secret"]
    nombres = sorted(nombre for nombre, _ in secretos)
    if not ver(nombres == sorted(uno["metadata"]["name"] for uno in antes if uno["kind"] == "Secret"), "están los cuatro secretos",
               f"Hay {', '.join(nombres) or 'ninguno'}. Uno que se muda va una sola vez, en su lugar nuevo"):
        return
    pide = [("get", "pods"), ("list", "pods"), ("create", "pods"), ("delete", "pods"), ("get", "pods/log")]

    def las_de(nombre):
        """Una cuenta de servicio se puede mudar: la tarea es lo que cuenta."""
        return [una for una in todas if una[0] == nombre and una[1]]

    ver(any(all(acepta(objetos, una, *uno, BIB) for uno in pide) for una in las_de("publicador")), "publicador sigue publicando en biblioteca",
        "No hay que sacarle permisos: el arreglo es de lugar")
    ver(any(all(acepta(objetos, una, verbo, "configmaps", BIB) for verbo in ("get", "list", "update")) for una in las_de("asistente"))
        and all(acepta(objetos, CELIA, "list", "pods", uno) for uno in (BIB, "prestamos", "talleres"))
        and acepta(objetos, GUARDIA, "list", "secrets", BIB), "asistente, celia y guardia conservan lo suyo", "Compará sus roles y ataduras con quien-puede.json")
    donde = {nombre: espacio for nombre, espacio in secretos}
    ver(any(all(acepta(objetos, una, "get", "secrets", donde[nombre]) for nombre in ("clave-copias", "clave-prestamos")) for una in las_de("copias")),
        "copias sigue leyendo sus dos claves", "El sujeto de sus ataduras lleva el espacio donde ahora está la cuenta, y cada atadura va donde está el secreto")
    llega = set().union(*(secretos_que_conoce(objetos, una) for una in las_de("publicador")))
    ver("clave-copias" not in llega, "publicador ya no llega a clave-copias", "Sigue en un espacio donde publicador crea Pods, o la lee una cuenta de ese espacio")
    ver("clave-prestamos" not in llega, "publicador ya no llega a clave-prestamos", "En un espacio donde crea Pods queda una cuenta de servicio que la lee")
    de_mas = []
    for una in sorted(todas, key=str):
        tenia = set().union(*(secretos_que_conoce(antes, otra) for otra in cuentas(antes) if otra[0] == una[0]))
        de_mas += [f"{una[0]} llega a {nombre}" for nombre in sorted(secretos_que_conoce(objetos, una) - tenia)]
    ver(not de_mas, "ninguna cuenta llega a un secreto nuevo", "; ".join(de_mas))


# El filtro

BUENO = {"runAsNonRoot": True, "allowPrivilegeEscalation": False, "capabilities": {"drop": ["ALL"]}, "seccompProfile": {"type": "RuntimeDefault"}}
CAMPOS = set(BUENO)


def pod(*contenedores, general=None, **mas):
    """Un Pod de prueba. Cada contenedor es un diccionario de cambios sobre uno bueno; None quiere decir que el campo falta."""
    lista = [{"name": f"c{n}", "image": "prueba:1",
              "securityContext": {campo: valor for campo, valor in {**BUENO, **cambios}.items() if valor is not None}}
             for n, cambios in enumerate(contenedores)]
    return {"apiVersion": "v1", "kind": "Pod", "metadata": {"name": "prueba"},
            "spec": {**({"securityContext": general} if general else {}), "containers": lista, **mas}}


def mirar_filtro(carpeta):
    revisar = abrir(carpeta, "filtro.py", "revisar")
    if not revisar:
        return
    sin_contexto = pod({})
    del sin_contexto["spec"]["containers"][0]["securityContext"]
    preparador = pod({"allowPrivilegeEscalation": None})["spec"]["containers"]
    del_pod = {"runAsNonRoot": True, "seccompProfile": {"type": "RuntimeDefault"}}
    raiz, escala, saca, llamadas = "runAsNonRoot", "allowPrivilegeEscalation", "capabilities", "seccompProfile"
    grupos = [
        ("acepta un Pod con los cuatro campos", [
            (pod({}), set()), (pod({}, {}), set()), (pod({raiz: None, llamadas: None}, general=del_pod), set()),
            (pod({llamadas: {"type": "Localhost", "localhostProfile": "p.json"}}), set()), (pod({saca: {"drop": ["NET_RAW", "ALL"]}}), set())],
         "Tiene que dar una lista vacía"),
        (raiz, [(pod({raiz: False}), {raiz}), (pod({raiz: None}), {raiz}), (pod({raiz: False}, general=del_pod), {raiz})], "Esa parte ya venía hecha"),
        (escala, [(pod({escala: True}), {escala}), (pod({escala: None}), {escala}), (pod({escala: None}, general={escala: False}), {escala})],
         "Tiene que decir False en el contenedor. Si falta, se rechaza"),
        (saca, [(pod({saca: None}), {saca}), (pod({saca: {}}), {saca}), (pod({saca: {"drop": []}}), {saca}), (pod({saca: {"drop": ["NET_RAW"]}}), {saca}),
                (pod({saca: {"add": ["ALL"]}}), {saca})], 'La lista de las que saca tiene que traer "ALL"'),
        (llamadas, [(pod({llamadas: {"type": "Unconfined"}}), {llamadas}), (pod({llamadas: None}), {llamadas}),
                    (pod({llamadas: {"type": "Unconfined"}}, general=del_pod), {llamadas})], "Valen RuntimeDefault y Localhost. Si falta, se rechaza"),
        ("mira cada contenedor", [(pod({}, {saca: None}), {saca}), (pod({escala: True}, {}), {escala}), (pod({}, initContainers=preparador), {escala})],
         "Los controles van adentro del for, y el return afuera"),
        ("varias cosas juntas", [(sin_contexto, CAMPOS), (pod({escala: True, llamadas: None}), {escala, llamadas})],
         "Cada control va por separado: que uno acierte no tiene que saltear a los demás"),
    ]
    for que, pruebas, ayuda in grupos:
        motivo = ""
        for caso, esperados in pruebas:
            dado, motivo = llamar(revisar, caso)
            muestra = json.dumps({clave: valor for clave, valor in caso["spec"].items()}, ensure_ascii=False)
            if dado is None:
                motivo = f"Con {muestra} {motivo}"
                break
            if set(dado) - CAMPOS:
                motivo = f"Usa un nombre que no está en la consigna: {', '.join(sorted(set(dado) - CAMPOS))}"
                break
            if set(dado) != esperados:
                motivo = f"Con {muestra} esperaba {', '.join(sorted(esperados)) or 'nada'} y dio {', '.join(sorted(set(dado))) or 'nada'}. {ayuda}"
                break
        ver(not motivo, que, motivo)


def main():
    partes = {"bucle": mirar_bucle, "respuestas": mirar_respuestas, "separado": mirar_separado, "filtro": mirar_filtro}
    if len(sys.argv) not in (2, 3) or (len(sys.argv) == 3 and sys.argv[2] not in partes):
        sys.exit(f"Uso: sh check.sh CARPETA [{', '.join(partes)}]")
    carpeta = pathlib.Path(sys.argv[1])
    for nombre in sys.argv[2:] or partes:
        partes[nombre](carpeta)
    print("Todo bien." if not fallas else f"Para revisar: {fallas}.")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
