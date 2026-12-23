# Prueba tu canal con envíos nuevos y revisa tu tabla. No dice la solución: dice qué revisar.
#   python comprobar.py            usa la carpeta trabajo
#   python comprobar.py CARPETA    usa otra
import os
import secrets
import sys

from ensayar import (AQUI, FILAS, HOY, Escena, cambiar_byte, cambiar_fecha, cargar, como_muestra, correr, leer_tabla,
                     pegar, se_lee)

ARCHIVO = ("archivo", "firma", "no abre")
CLAVE = ("clave", "firma")
# Los motivos que valen en cada fila si el canal está bien hecho. Hay más de una manera de hacerlo bien.
VALEN = {
    "intacto": ("acepta",), "byte": ARCHIVO, "destino": ("destino",), "ajena": CLAVE, "retirada": CLAVE,
    "cambiado": ARCHIVO, "vencida": ("vencida",), "fecha": ("firma", "vencida"), "repetida": ("repetida",),
    "muestra": ("firma",), "titulo": ("no se lee",),
}

if len(sys.argv) > 2:
    sys.exit("Uso: python comprobar.py [CARPETA]")
carpeta = sys.argv[1] if len(sys.argv) == 2 else os.path.join(AQUI, "trabajo")
canal = cargar(carpeta)
tabla = leer_tabla(carpeta)
revisar = 0


def mirar(que, valen, probar):
    """Corre una prueba en una escena nueva y compara con los resultados que valen."""
    global revisar
    try:
        dio = probar(Escena(canal))
    except Exception as error:
        dio = f"un error, {type(error).__name__}: {error}"
    if dio in valen:
        print("bien    ", que)
    else:
        revisar += 1
        print(f"REVISAR  {que}. Dio: {dio}")


numero = 100 + secrets.randbelow(800)
titulo = secrets.choice(["Búho", "Ciprés", "Dragón", "Tranvía"]) + f" de {numero} piezas"
molde = f"corte {numero % 7 + 3}x{numero % 5 + 4}; onda {numero % 9}"
datos = {"numero": numero, "titulo": titulo, "molde": molde}
otro = {"numero": numero, "titulo": titulo, "molde": "corte 1x1; onda 0"}


def entrega_bien(e):
    dio, entregado = e.dar(e.enviar(**datos))
    if dio != "acepta":
        return dio
    if not isinstance(entregado, dict) or entregado.get("titulo") != titulo or entregado.get("molde") != molde:
        return "la sierra no recibió el mismo título y el mismo molde"
    return "bien"


def seguidos(e):
    primero = e.dar(e.enviar(**datos))[0]
    segundo = e.dar(e.enviar(**{**datos, "numero": numero + 1}))[0]
    return "bien" if primero == segundo == "acepta" else f"{primero} y {segundo}"


def despues_de(e, antes, despues):
    """Lo que da el segundo, siempre que el primero haya dado lo que corresponde."""
    envio, valen = antes
    primero = e.dar(envio)[0]
    return e.dar(despues)[0] if primero in valen else f"el primero dio {primero}"


def con_la_firma_copiada(e):
    """Alguien de afuera arma otro archivo y pone la firma verdadera donde el canal ponga una."""
    verdadero = e.enviar(**datos)
    propia = getattr(canal, "firmar", None)
    canal.firmar = lambda *_, **__: verdadero["firma"]
    try:
        falso = e.enviar(**otro, privada=e.ajena)
    finally:
        canal.firmar = propia
    return e.dar(pegar(verdadero, falso))[0]


print("== tu canal")
mirar("un envío bueno llega entero", ("bien",), entrega_bien)
mirar("dos envíos buenos seguidos", ("bien",), seguidos)
mirar("una orden que vence hoy todavía vale", ("acepta",), lambda e: e.dar(e.enviar(**datos, vence=HOY))[0])
mirar("un byte cambiado", ARCHIVO, lambda e: e.dar(cambiar_byte(e.enviar(**datos)))[0])
mirar("una orden para otra sierra", ("destino",), lambda e: e.dar(e.enviar(**datos, para="sierra-10"))[0])
mirar("firma alguien de afuera, con el nombre de Nélida", CLAVE, lambda e: e.dar(e.enviar(**datos, privada=e.ajena))[0])
mirar("firma alguien de afuera, con otro nombre", CLAVE,
      lambda e: e.dar(e.enviar(**datos, privada=e.ajena, clave="taller-9"))[0])
mirar("firma la clave retirada", CLAVE, lambda e: e.dar(e.enviar(**datos, privada=e.vieja, clave="nelida-1"))[0])
mirar("firma la clave retirada y dice ser la vigente", CLAVE, lambda e: e.dar(e.enviar(**datos, privada=e.vieja))[0])
mirar("el archivo es otro, de alguien de afuera", ARCHIVO,
      lambda e: e.dar(pegar(e.enviar(**datos), e.enviar(**otro, privada=e.ajena)))[0])
mirar("el archivo es otro, de un envío verdadero", ARCHIVO,
      lambda e: e.dar(pegar(e.enviar(**datos), e.enviar(**{**otro, "numero": numero + 1})))[0])
mirar("el archivo es otro, y copia adentro la firma verdadera", ARCHIVO, con_la_firma_copiada)
mirar("una orden vencida", ("vencida",), lambda e: e.dar(e.enviar(**datos, vence="2027-02-28"))[0])
mirar("una orden vencida, con la fecha cambiada en todos lados", ("firma", "vencida"),
      lambda e: e.dar(cambiar_fecha(e.enviar(**datos, vence="2027-02-28"), "2027-02-28", "2027-04-01"))[0])
mirar("una orden vencida, con la fecha cambiada solo fuera de lo firmado", ("firma", "vencida"),
      lambda e: e.dar(cambiar_fecha(e.enviar(**datos, vence="2027-02-28"), "2027-02-28", "2027-04-01", True))[0])
mirar("el mismo envío, dos veces", ("repetida",),
      lambda e: (lambda envio: despues_de(e, (envio, ("acepta",)), envio))(e.enviar(**datos)))
mirar("la misma orden, firmada de nuevo", ("repetida",),
      lambda e: despues_de(e, (e.enviar(**datos), ("acepta",)), e.enviar(**datos)))
mirar("una orden falsa no gasta el número de la verdadera", ("acepta",),
      lambda e: despues_de(e, (e.enviar(**datos, privada=e.ajena), CLAVE), e.enviar(**datos)))
mirar("una firma para una muestra en cartón", ("firma",), lambda e: e.dar(como_muestra(e.enviar(**datos), e.nueva))[0])
mirar("el título no se lee en la carpeta", ("no se lee",), lambda e: se_lee(e.enviar(**datos), titulo))
mirar("el molde no se lee en la carpeta", ("no se lee",), lambda e: se_lee(e.enviar(**datos), molde))
try:
    print("dato     el envío lleva estos campos:", ", ".join(Escena(canal).enviar(**datos)))
except Exception:
    pass  # ya quedó dicho arriba

print("== tu tabla")
dio = correr(canal)
for nombre in FILAS:
    escrito = tabla.get(nombre, "")
    if escrito not in VALEN[nombre]:
        revisar += 1
        print(f"REVISAR  {nombre}: escribiste «{escrito or 'nada'}». ¿Es lo que tiene que pasar en un canal bien hecho?")
    elif escrito != dio[nombre]:
        revisar += 1
        print(f"REVISAR  {nombre}: escribiste «{escrito}» y tu canal da «{dio[nombre]}»")
    else:
        print("bien    ", nombre)

if revisar:
    sys.exit(f"Para revisar: {revisar}")
print("Todo pasa. Falta lo que un programa no puede revisar: tus explicaciones y lo que quedó sin cubrir.")
