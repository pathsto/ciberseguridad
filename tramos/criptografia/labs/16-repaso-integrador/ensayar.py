# Corre cada fila de la tabla con tu canal y compara con lo que escribiste.
#   python ensayar.py                 usa trabajo/canal.py y trabajo/tabla.txt
#   python ensayar.py --ver           muestra un envío, recortado
#   python ensayar.py --reiniciar     repite un envío después de reiniciar la sierra
#   python ensayar.py CARPETA         usa los de otra carpeta
import copy
import importlib.util
import json
import os
import sys

from comun import MUESTRA, MLDSA65PrivateKey, Rechazo, crear_clave_de_sierra, firmar, huella, publica_de

AQUI = os.path.dirname(os.path.abspath(__file__))
HOY = "2027-03-10"
FILAS = {
    "intacto": "el envío tal como salió del taller",
    "byte": "cambió un byte del archivo cifrado",
    "destino": "la orden es para sierra-2",
    "ajena": "firmó alguien de afuera y puso el nombre nelida-2",
    "retirada": "firmó la clave nelida-1, que está retirada",
    "cambiado": "el archivo es otro, cifrado por alguien de afuera",
    "vencida": "la orden venció ayer",
    "fecha": "la orden venció ayer y alguien le cambió la fecha en el camino",
    "repetida": "el mismo envío, por segunda vez",
    "muestra": "firmó nelida-2, pero para una muestra en cartón",
    "titulo": "¿el título se lee en la carpeta, sin ninguna clave?",
}
MOTIVOS = ["acepta", "archivo", "clave", "firma", "destino", "vencida", "repetida", "no abre"]


def cargar(carpeta):
    ruta = os.path.join(carpeta, "canal.py")
    if not os.path.exists(ruta):
        sys.exit(f"No encuentro {ruta}. Prepará tu copia: cp -r entrega trabajo")
    ficha = importlib.util.spec_from_file_location("canal", ruta)
    canal = importlib.util.module_from_spec(ficha)
    try:
        ficha.loader.exec_module(canal)
    except Exception as error:
        sys.exit(f"No pude leer canal.py: {type(error).__name__}: {error}")
    return canal


def leer_tabla(carpeta):
    ruta = os.path.join(carpeta, "tabla.txt")
    if not os.path.exists(ruta):
        sys.exit(f"No encuentro {ruta}. Prepará tu copia: cp -r entrega trabajo")
    tabla = {}
    with open(ruta, encoding="utf-8") as archivo:
        for renglon in archivo:
            if renglon.strip() and not renglon.startswith("#"):
                nombre, _, valor = renglon.partition(":")
                tabla[nombre.strip()] = " ".join(valor.split()).lower().rstrip(".")
    return tabla


class Escena:
    """El taller, la sierra y alguien de afuera, con claves nuevas en cada corrida."""

    def __init__(self, canal):
        self.canal = canal
        self.sierra, self.sierra_publica = crear_clave_de_sierra()
        self.vieja, self.nueva, self.ajena = (MLDSA65PrivateKey.generate() for _ in range(3))
        self.lista = {
            "nelida-1": {"publica": publica_de(self.vieja), "estado": "retirada"},
            "nelida-2": {"publica": publica_de(self.nueva), "estado": "vigente"},
        }
        self.usados = []

    def enviar(self, numero=31, para="sierra-1", vence="2027-03-12", titulo="Medusa de 900 piezas",
               molde="corte 14x9; onda 3; 900 piezas", privada=None, clave="nelida-2"):
        pedido = {"numero": numero, "para": para, "vence": vence, "titulo": titulo}
        return self.canal.preparar(pedido, molde, privada or self.nueva, clave, self.sierra_publica)

    def dar(self, envio, hoy=HOY):
        """Le da el envío a la sierra. Devuelve acepta o el motivo, y lo que entregó."""
        try:
            entregado = self.canal.recibir(copy.deepcopy(envio), self.lista, self.sierra, self.usados, hoy)
            return "acepta", entregado
        except Rechazo as motivo:
            return str(motivo), None
        except Exception as error:
            return f"un error, {type(error).__name__}: {error}", None


def cambiar_byte(envio):
    """Alguien de afuera cambia un byte. Si hay una huella suelta, la vuelve a calcular."""
    otro = copy.deepcopy(envio)
    ultimo = int(otro["cifrado"][-2:], 16) ^ 1
    otro["cifrado"] = otro["cifrado"][:-2] + f"{ultimo:02x}"
    if "sha256" in otro:
        otro["sha256"] = huella(otro["cifrado"])
    return otro


def pegar(orden_de, archivo_de):
    """La orden firmada de un envío, con todo lo demás de otro."""
    mezcla = copy.deepcopy(archivo_de)
    for campo in ("texto", "firma", "clave", "publica"):
        if campo in orden_de:
            mezcla[campo] = orden_de[campo]
    return mezcla


def cambiar_fecha(envio, vieja, nueva, solo_afuera=False):
    """Cambia la fecha donde se pueda escribir, sin volver a firmar."""
    otro = copy.deepcopy(envio)
    for campo, valor in otro.items():
        if isinstance(valor, str) and campo not in ("cifrado", "firma", "publica"):
            if not (solo_afuera and campo == "texto"):
                otro[campo] = valor.replace(vieja, nueva)
    return otro


def como_muestra(envio, privada):
    """El mismo envío, con la firma hecha para otro uso."""
    otro = copy.deepcopy(envio)
    otro["firma"] = firmar(otro["texto"], privada, MUESTRA)
    return otro


def se_lee(envio, titulo):
    """Busca el título en todo el envío. Abre los textos JSON: ahí adentro «í» puede estar escrita \\u00ed."""
    pendientes = [json.dumps(envio)]
    while pendientes:
        dato = pendientes.pop()
        if isinstance(dato, dict):
            pendientes += [*dato, *dato.values()]
        elif isinstance(dato, list):
            pendientes += dato
        elif isinstance(dato, str):
            if titulo in dato:
                return "se lee"
            try:
                pendientes.append(json.loads(dato))
            except ValueError:
                pass  # no era JSON
    return "no se lee"


def correr(canal):
    """Devuelve qué dio cada fila. Cada una empieza con la sierra sin órdenes usadas."""
    dio = {}

    def fila(nombre, armar):
        escena = Escena(canal)
        try:
            dio[nombre] = armar(escena)
        except Exception as error:
            dio[nombre] = f"un error, {type(error).__name__}: {error}"

    def repetida(escena):
        envio = escena.enviar()
        primera, _ = escena.dar(envio)
        return escena.dar(envio)[0] if primera == "acepta" else f"la primera vez dio {primera}"

    def ajeno(escena):
        return escena.enviar(molde="corte 2x2; onda 9; 4 piezas", privada=escena.ajena)

    ayer = {"vence": "2027-03-09"}
    fila("intacto", lambda e: e.dar(e.enviar())[0])
    fila("byte", lambda e: e.dar(cambiar_byte(e.enviar()))[0])
    fila("destino", lambda e: e.dar(e.enviar(para="sierra-2"))[0])
    fila("ajena", lambda e: e.dar(ajeno(e))[0])
    fila("retirada", lambda e: e.dar(e.enviar(privada=e.vieja, clave="nelida-1"))[0])
    fila("cambiado", lambda e: e.dar(pegar(e.enviar(), ajeno(e)))[0])
    fila("vencida", lambda e: e.dar(e.enviar(**ayer))[0])
    fila("fecha", lambda e: e.dar(cambiar_fecha(e.enviar(**ayer), "2027-03-09", "2027-03-29"))[0])
    fila("repetida", repetida)
    fila("muestra", lambda e: e.dar(como_muestra(e.enviar(), e.nueva))[0])
    fila("titulo", lambda e: se_lee(e.enviar(), "Medusa de 900 piezas"))
    return dio


def reiniciar(canal):
    """El mismo envío dos veces. En el medio, la sierra se reinicia y pierde lo que tenía en memoria."""
    escena = Escena(canal)
    envio = escena.enviar()
    primera, _ = escena.dar(envio)
    escena.usados = []
    return primera, escena.dar(envio)[0]


def comparar(esperado, dado):
    """igual, motivo (rechaza, pero por otra cosa) o distinto."""
    if esperado == dado:
        return "igual"
    rechazos = MOTIVOS[1:]
    return "MOTIVO" if esperado in rechazos and dado in rechazos else "DISTINTO"


def principal():
    opciones = [uno for uno in sys.argv[1:] if uno.startswith("--")]
    carpetas = [uno for uno in sys.argv[1:] if not uno.startswith("--")]
    if len(carpetas) > 1 or any(uno not in ("--ver", "--reiniciar") for uno in opciones):
        sys.exit("Uso: python ensayar.py [--ver | --reiniciar] [CARPETA]")
    carpeta = carpetas[0] if carpetas else os.path.join(AQUI, "trabajo")
    canal = cargar(carpeta)
    if "--ver" in opciones:
        for campo, valor in Escena(canal).enviar().items():
            print(f"{campo:8} {valor if len(valor) <= 200 else valor[:24] + '…'}")
        return
    if "--reiniciar" in opciones:
        primera, segunda = reiniciar(canal)
        print("El envío, por primera vez:", primera)
        print("El mismo, después de reiniciar la sierra:", segunda)
        return

    tabla = leer_tabla(carpeta)
    faltan = [nombre for nombre in FILAS if nombre != "titulo" and tabla.get(nombre) not in MOTIVOS]
    if tabla.get("titulo") not in ("se lee", "no se lee"):
        faltan.append("titulo")
    if faltan:
        sys.exit("Primero escribí tu predicción. En tabla.txt falta, o no es una de las opciones: " + ", ".join(faltan))
    dio = correr(canal)
    cuenta = {"igual": 0, "MOTIVO": 0, "DISTINTO": 0}
    for nombre, que in FILAS.items():
        como = comparar(tabla[nombre], dio[nombre])
        cuenta[como] += 1
        detalle = dio[nombre] if como == "igual" else f"escribiste: {tabla[nombre]}; dio: {dio[nombre]}"
        print(f"{como:9} {nombre:9} {detalle:42} {que}")
    print(f"Iguales: {cuenta['igual']}. Rechaza por otro motivo: {cuenta['MOTIVO']}. Distintas: {cuenta['DISTINTO']}.")
    sys.exit(0 if cuenta["igual"] == len(FILAS) else 1)


if __name__ == "__main__":
    principal()
