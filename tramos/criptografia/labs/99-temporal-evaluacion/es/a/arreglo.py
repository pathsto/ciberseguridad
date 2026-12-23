def alta(tabla, cuenta, contrasena):
    salt = os.urandom(16)
    tabla[cuenta] = {"salt": salt.hex(), "resultado": lenta(contrasena, salt)}


def marca(clave, uso, *datos):
    texto = json.dumps([uso, *datos])
    return hmac.new(clave, texto.encode(), hashlib.sha256).hexdigest()


def dar_pase(clave, cuenta, sala, vence):
    return {"cuenta": cuenta, "sala": sala, "vence": vence,
            "mac": marca(clave, "pase", cuenta, sala, vence)}


def pase_vale(clave, pase, hoy):
    esperada = marca(clave, "pase", pase["cuenta"], pase["sala"], pase["vence"])
    return hmac.compare_digest(esperada, pase["mac"]) and hoy <= pase["vence"]


def dar_enlace(clave, cuenta, vence):
    return {"cuenta": cuenta, "vence": vence, "mac": marca(clave, "enlace", cuenta, vence)}


def enlace_vale(clave, enlace, hoy):
    esperada = marca(clave, "enlace", enlace["cuenta"], enlace["vence"])
    return hmac.compare_digest(esperada, enlace["mac"]) and hoy <= enlace["vence"]
