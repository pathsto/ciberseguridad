# Prueba tu comprobar.py con tokens nuevos. No dice cómo corregirlo: dice qué caso revisar.
import secrets
import sys

from proveedor import clave_nueva, emitir, ocho, publica_en_texto

try:
    from comprobar import decidir
except Exception as error:
    sys.exit(f"No pude leer comprobar.py: {type(error).__name__}: {error}")

ACEPTA, RECHAZA = "acepta", "cualquier rechazo"
privada, ajena, nonce = clave_nueva(), clave_nueva(), secrets.token_urlsafe(12)
publica = publica_en_texto(privada)

nombres = [
    ("uno válido", ACEPTA),
    ("uno válido, con el destinatario en una lista y sin tipo", ACEPTA),
    ("uno vencido ayer", "vencido"),
    ("uno para otra aplicación", "destinatario"),
    ("uno de otro emisor, firmado con la misma clave", "emisor"),
    ("uno firmado con otra clave", "firma"),
    ("uno con el nonce de otro intento", "nonce"),
    ("uno de acceso", "tipo"),
]
casos = [(nombre, token, esperado) for (nombre, esperado), token in zip(nombres, ocho(privada, ajena, nonce))]
# En estos el motivo puede tener más de un nombre: alcanza con que no se acepte.
casos += [
    ("uno de acceso, con el tipo escrito at+JWT", emitir(privada, nonce, tipo="at+JWT"), RECHAZA),
    ("uno de acceso, con el tipo escrito application/at+jwt", emitir(privada, nonce, tipo="application/at+jwt"), RECHAZA),
    ("uno sin vencimiento", emitir(privada, nonce, exp=None), RECHAZA),
    ("uno sin nonce", emitir(privada, None), RECHAZA),
    ("uno sin destinatario", emitir(privada, nonce, aud=None), RECHAZA),
    ("uno sin emisor", emitir(privada, nonce, iss=None), RECHAZA),
    ("uno sin firma, con el algoritmo none", emitir(None, nonce, algoritmo="none"), RECHAZA),
]

fallas = 0
for nombre, token, esperado in casos:
    try:
        dio = decidir(token, publica, nonce)
    except Exception as error:
        dio = f"un error, {type(error).__name__}: {error}"
        bien = False
    else:
        bien = isinstance(dio, str) and (dio != ACEPTA if esperado == RECHAZA else dio == esperado)
    if bien:
        print("bien    ", nombre)
    else:
        fallas += 1
        print("REVISAR ", nombre + ". Tu programa devolvió:", dio)

if fallas:
    sys.exit(f"Casos para revisar: {fallas} de {len(casos)}")
print("Todo coincide:", len(casos), "casos")
