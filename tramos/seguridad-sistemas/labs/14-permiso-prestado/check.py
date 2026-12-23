# Prueba tu puerta.py con permisos nuevos. No dice cómo corregirla: dice qué caso revisar.
import sys

from comun import hora
from emisor import PERMISOS, TODO_LO_DE_IRUPE, campos, clave_nueva, firmar, publica_en_texto

try:
    from puerta import pasar
except Exception as error:
    sys.exit(f"No pude leer puerta.py: {type(error).__name__}: {error}")

privada, ajena = clave_nueva(), clave_nueva()
publica = publica_en_texto(privada)
AGENTE = {"sub": "agente-riego"}


def prestado(jti="p-200", scope="planillas:leer borradores:escribir", act=AGENTE, **mas):
    return campos(jti, "irupe", scope, "10:00", "10:15", act, **mas)


def caso(nombre, esperado, dichos, llama="agente-riego", accion="leer", archivo="planillas/semana-51.csv",
         cuando="10:05", retirados=(), clave=privada, registro=None):
    return nombre, esperado, registro, (
        firmar(dichos, clave), publica, accion, archivo, llama, hora(cuando), set(retirados))


sin_permisos = prestado()
del sin_permisos["scope"]
irupe = campos("s-201", "irupe", TODO_LO_DE_IRUPE, "08:00", "18:00")
CADENA = {"sub": "agente-riego", "act": {"sub": "agente-pedidos"}}

casos = [
    caso("el agente lee una planilla", "acepta", prestado(), registro=("irupe", "agente-riego")),
    caso("el agente escribe un borrador", "acepta", prestado(), accion="escribir", archivo="borradores/semana-52.csv"),
    caso("un minuto antes de vencer", "acepta", prestado(), cuando="10:14"),
    caso("Irupé lee los jornales con su sesión", "acepta", irupe, llama="irupe", archivo="pagos/jornales.csv",
         registro=("irupe", "irupe")),
    caso("el servicio turnos lee una planilla por su cuenta", "acepta", PERMISOS["turnos"], llama="turnos",
         registro=("turnos", "turnos")),
    caso("el agente, que recibió la tarea de otro agente", "acepta", prestado(act=CADENA),
         registro=("irupe", "agente-riego")),
    caso("se retiró otro permiso, no este", "acepta", prestado(), retirados=["p-199"]),
    caso("a la hora exacta en que vence", "vencido", prestado(), cuando="10:15"),
    caso("una hora después de vencer", "vencido", prestado(), cuando="11:15"),
    caso("el agente lee los jornales", "permiso", prestado(), archivo="pagos/jornales.csv",
         registro=("irupe", "agente-riego")),
    caso("el agente llega a los jornales con «..»", "permiso", prestado(), archivo="planillas/../pagos/jornales.csv"),
    caso("el agente escribe en planillas", "permiso", prestado(), accion="escribir"),
    caso("el agente borra una planilla", "permiso", prestado(), accion="borrar"),
    caso("un permiso para leer solo los títulos", "permiso", prestado(scope="planillas:leer-titulos")),
    caso("un permiso sin scope", "permiso", sin_permisos),
    caso("etiquetas presenta el permiso del agente", "actor", prestado(), llama="etiquetas",
         registro=("irupe", "etiquetas")),
    caso("el agente presenta la sesión de Irupé", "actor", irupe, registro=("irupe", "agente-riego")),
    caso("llama el agente anterior de la cadena", "actor", prestado(act=CADENA), llama="agente-pedidos"),
    caso("un permiso retirado", "retirado", prestado(), retirados=["p-199", "p-200"]),
    caso("un permiso para las válvulas", "destinatario", prestado(aud="valvulas")),
    caso("un permiso firmado con otra clave", "firma", prestado(), clave=ajena, registro=("?", "agente-riego")),
]

fallas = 0
for nombre, esperado, registro, pedido in casos:
    try:
        respuesta, pidio, hizo, _ = pasar(*pedido)
    except Exception as error:
        print("REVISAR ", nombre + ". Tu programa se cortó:", type(error).__name__ + ":", error)
        fallas += 1
        continue
    if respuesta != esperado:
        print("REVISAR ", nombre + ". Tu programa devolvió:", respuesta)
        fallas += 1
    elif registro and (pidio, hizo) != registro:
        print("REVISAR ", nombre + ". La respuesta está bien; tu registro dice: pidió", pidio, "· hizo", hizo)
        fallas += 1
    else:
        print("bien    ", nombre)

if fallas:
    sys.exit(f"Casos para revisar: {fallas} de {len(casos)}")
print("Todo coincide:", len(casos), "casos")
