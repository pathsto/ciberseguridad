"""Para quien mantiene la clase: prueba check.py con archivos que valen y archivos que no.

En Linux compara además cada resultado con la biblioteca de PAM de verdad, sin sudo: pam_start_confdir lee
los servicios de una carpeta temporal, pam_debug.so ocupa el lugar de pam_unix.so y contesta lo que se le
pide, y pam_faillock.so anota en esa misma carpeta. No abras este archivo antes de terminar la práctica.
"""
import ctypes
import ctypes.util
import os
import subprocess
import sys
import tempfile

import check

PRE = "auth required pam_faillock.so preauth deny=3 unlock_time=600\n"
UNIX = "auth sufficient pam_unix.so\n"
FAIL = "auth [default=die] pam_faillock.so authfail deny=3 unlock_time=600\n"
DENY = "auth required pam_deny.so\n"
CUENTA = "account required pam_faillock.so\naccount required pam_unix.so\n"
SOLO_UNIX = "account required pam_unix.so\n"
BIEN, MAL, VENCIDA, DOS, TRES, SEGUIDOS, NUEVE, ONCE, DOCE, VEINTE = [caso[0] for caso in check.CASOS]
BLOQUEO = {TRES, NUEVE, DOCE}

VALEN = {
    "el de la práctica": PRE + UNIX + FAIL + DENY + CUENTA,
    "sin pam_deny al final": PRE + UNIX + FAIL + CUENTA,
    "requisite en la primera": PRE.replace("required", "requisite") + UNIX + FAIL + DENY + CUENTA,
    "con los valores de fábrica": (PRE + UNIX + FAIL + DENY + CUENTA).replace(" deny=3 unlock_time=600", ""),
    "con authsucc y sin preauth": "auth [success=1 default=bad] pam_unix.so\n" + FAIL
        + "auth sufficient pam_faillock.so authsucc deny=3 unlock_time=600\n" + DENY + SOLO_UNIX,
    "pam_unix antes que pam_faillock en account": PRE + UNIX + FAIL + DENY + SOLO_UNIX + "account required pam_faillock.so\n",
    "account con requisite": PRE + UNIX + FAIL + DENY + CUENTA.replace("required", "requisite"),
    "con un salto en lugar de sufficient": PRE + "auth [success=2 default=ignore] pam_unix.so\n" + FAIL + DENY
        + "auth required pam_permit.so\n" + CUENTA,
    "authfail con requisite y pam_deny": PRE + UNIX + FAIL.replace("[default=die]", "requisite") + DENY + CUENTA,
    "otra carpeta en todas": (PRE + UNIX + FAIL).replace("deny=3", "deny=3 dir=/run/otra") + DENY
        + CUENTA.replace("faillock.so", "faillock.so dir=/run/otra"),
    "ruta completa, tabulaciones y una línea partida": PRE.replace(" ", "\t").replace("\tdeny", " \\\n deny")
        + UNIX.replace("pam_unix", "/lib/security/pam_unix") + FAIL + DENY + "# nota\n\n" + CUENTA + "session required pam_limits.so\n",
}
NO_VALEN = {
    "sin bloqueo": ("auth required pam_unix.so\n" + SOLO_UNIX, BLOQUEO),
    "las dos primeras al revés": (UNIX + PRE + FAIL + DENY + CUENTA, BLOQUEO),
    "el borrador": (PRE + UNIX + SOLO_UNIX, BLOQUEO | {MAL}),
    "el borrador con pam_deny": (PRE + UNIX + DENY + SOLO_UNIX, BLOQUEO),
    "sin la línea account de pam_faillock": (PRE + UNIX + FAIL + DENY + SOLO_UNIX, {SEGUIDOS}),
    "sin mirar la cuenta": (PRE + UNIX + FAIL + DENY + "account required pam_faillock.so\n", {VENCIDA}),
    "account con sufficient en la primera": (PRE + UNIX + FAIL + DENY + CUENTA.replace("required", "sufficient", 1), {VENCIDA}),
    "authfail antes que pam_unix": (PRE + FAIL + UNIX + DENY + CUENTA, {BIEN, DOS, SEGUIDOS, ONCE, VEINTE}),
    "pam_unix con required y después authfail": (PRE + UNIX.replace("sufficient", "required") + FAIL + CUENTA,
                                                {BIEN, DOS, SEGUIDOS, ONCE, VEINTE}),
    "bloquea al cuarto": ((PRE + UNIX + FAIL + DENY + CUENTA).replace("deny=3", "deny=4"), BLOQUEO),
    "bloquea al segundo": ((PRE + UNIX + FAIL + DENY + CUENTA).replace("deny=3", "deny=2"), {DOS, SEGUIDOS}),
    "se libera a los 5 minutos": ((PRE + UNIX + FAIL + DENY + CUENTA).replace("=600", "=300"), {NUEVE}),
    "no se libera sola": ((PRE + UNIX + FAIL + DENY + CUENTA).replace("=600", "=never"), {ONCE}),
    "cuenta solo los últimos 5 minutos": ((PRE + UNIX + FAIL + DENY + CUENTA).replace("deny=3", "deny=3 fail_interval=300"), {DOCE}),
    "cuenta los de la última hora": ((PRE + UNIX + FAIL + DENY + CUENTA).replace("deny=3", "deny=3 fail_interval=3600"), {VEINTE}),
    "otra carpeta en una sola": (PRE.replace("deny=3", "deny=3 dir=/run/otra") + UNIX + FAIL + DENY + CUENTA, BLOQUEO),
    "pam_permit al final": (PRE + UNIX + "auth optional pam_faillock.so authfail\nauth required pam_permit.so\n" + CUENTA,
                            BLOQUEO | {MAL}),
    "todo optional": (PRE + UNIX + FAIL.replace("[default=die]", "optional") + CUENTA, BLOQUEO | {MAL}),
}
NO_SABE = {
    "@include": PRE + "@include common-auth\n" + CUENTA,
    "include": PRE + "auth include common-auth\n" + CUENTA,
    "otro módulo": "auth required pam_securetty.so\n" + PRE + UNIX + FAIL + DENY + CUENTA,
    "sin reglas account": PRE + UNIX + FAIL + DENY,
    "sin reglas auth": CUENTA,
    "vacío": "",
    "un control mal escrito": PRE.replace("required", "requierd") + UNIX + FAIL + CUENTA,
    "falta el papel de pam_faillock": PRE.replace("preauth ", "") + UNIX + FAIL + CUENTA,
    "una opción mal escrita": PRE.replace("deny=", "denny=") + UNIX + FAIL + CUENTA,
    "un número mal escrito": PRE.replace("deny=3", "deny=tres") + UNIX + FAIL + CUENTA,
    "falta el módulo": "auth required\n" + CUENTA,
}


class Mensaje(ctypes.Structure):
    _fields_ = [("estilo", ctypes.c_int), ("texto", ctypes.c_char_p)]


class Respuesta(ctypes.Structure):
    _fields_ = [("texto", ctypes.c_void_p), ("codigo", ctypes.c_int)]


CHARLA = ctypes.CFUNCTYPE(ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.POINTER(Mensaje)),
                          ctypes.POINTER(ctypes.POINTER(Respuesta)), ctypes.c_void_p)


class Conversacion(ctypes.Structure):
    _fields_ = [("funcion", CHARLA), ("datos", ctypes.c_void_p)]


class PamDeVerdad:
    def __init__(self):
        self.pam = ctypes.CDLL("libpam.so.0")
        self.c = ctypes.CDLL(None)
        self.c.calloc.restype = ctypes.c_void_p
        self.c.calloc.argtypes = [ctypes.c_size_t, ctypes.c_size_t]
        self.pam.pam_start_confdir.argtypes = [ctypes.c_char_p, ctypes.c_char_p, ctypes.POINTER(Conversacion),
                                               ctypes.c_char_p, ctypes.POINTER(ctypes.c_void_p)]
        for nombre in ("pam_authenticate", "pam_acct_mgmt", "pam_end"):
            getattr(self.pam, nombre).argtypes = [ctypes.c_void_p, ctypes.c_int]
        self.conversacion = Conversacion(CHARLA(self.contestar), None)

    def contestar(self, cuantos, mensajes, respuestas, _):
        # Nadie pide la contraseña: pam_debug no pregunta. Solo pueden llegar avisos.
        respuestas[0] = ctypes.cast(self.c.calloc(cuantos, ctypes.sizeof(Respuesta)), ctypes.POINTER(Respuesta))
        return 0

    def intento(self, texto, carpeta, bien, vencida):
        reglas = texto.replace("/lib/security/pam_unix", "pam_unix").replace(
            "pam_unix.so", f"pam_debug.so auth={'success' if bien else 'auth_err'} "
                           f"acct={'acct_expired' if vencida else 'success'}")
        # Con dir propio se respeta que sean dos carpetas distintas, pero las dos adentro de la temporal.
        reglas = reglas.replace("dir=/run/otra", f"dir={carpeta}/otra")
        reglas = "\n".join(r + (f" dir={carpeta}/fallos" if "pam_faillock" in r and "dir=" not in r and r[-1] != "\\" else "")
                           + (" nodelay" if "pam_faillock" in r and r[-1] != "\\" else "") for r in reglas.split("\n"))
        # La línea partida: las opciones van en el renglón que sigue.
        reglas = reglas.replace("\\\n deny=3 unlock_time=600", f"\\\n deny=3 unlock_time=600 dir={carpeta}/fallos nodelay")
        servicio = os.path.join(carpeta, "practica-pam")
        with open(servicio, "w", encoding="utf-8") as archivo:
            archivo.write(reglas)
        manija = ctypes.c_void_p()
        dio = self.pam.pam_start_confdir(b"practica-pam", b"nobody", ctypes.byref(self.conversacion),
                                         carpeta.encode(), ctypes.byref(manija))
        if dio != 0:
            raise SystemExit(f"FALLA: pam_start_confdir devolvió {dio}")
        dio = self.pam.pam_authenticate(manija, 0) or self.pam.pam_acct_mgmt(manija, 0)
        self.pam.pam_end(manija, dio)
        return dio == 0


def comparar(de_verdad, nombre, texto):
    """Los mismos intentos, seguidos, con check.py y con la biblioteca: tienen que dar lo mismo uno por uno."""
    reglas, comparados = check.leer(texto), 0
    for caso, vencida, intentos, _ in check.CASOS:
        equipo = check.Equipo(reglas, vencida)
        with tempfile.TemporaryDirectory() as carpeta:
            for lugar, (_, bien) in enumerate(intentos, 1):
                esperado, dio = equipo.intento(bien, 1000000), de_verdad.intento(texto, carpeta, bien, vencida)
                if esperado != dio:
                    raise SystemExit(f"FALLA: {nombre} · {caso} · intento {lugar}: check.py dice {esperado} y PAM, {dio}")
                comparados += 1
    return comparados


def main():
    for nombre, texto in VALEN.items():
        if check.para_revisar(texto):
            raise SystemExit(f"FALLA: «{nombre}» vale y check.py marca {check.para_revisar(texto)}")
    for nombre, (texto, esperado) in NO_VALEN.items():
        if set(check.para_revisar(texto)) != esperado:
            raise SystemExit(f"FALLA: «{nombre}» marcó {check.para_revisar(texto)} y se esperaba {sorted(esperado)}")
    for nombre, texto in NO_SABE.items():
        try:
            check.para_revisar(texto)
        except check.NoSe as motivo:
            print(f"no evalúa «{nombre}»: {motivo}")
        else:
            raise SystemExit(f"FALLA: «{nombre}» se evaluó y tenía que avisar")
    print(f"check.py: {len(VALEN)} archivos que valen, {len(NO_VALEN)} que no y {len(NO_SABE)} que no sabe evaluar.")

    # Los tres archivos que se entregan, con el código de salida que ve quien estudia.
    for archivo, codigo in (("1-basico", 1), ("2-con-bloqueo", 0), ("borrador", 1), ("no-existe", 2)):
        dio = subprocess.run(["bash", "check.sh", f"servicios/{archivo}"], capture_output=True, text=True, check=False)
        print(f"$ bash check.sh servicios/{archivo}\n{dio.stdout}{dio.stderr}")
        if dio.returncode != codigo:
            raise SystemExit(f"FALLA: check.sh servicios/{archivo} salió con {dio.returncode}")

    if not sys.platform.startswith("linux"):
        print("Sin comparar con PAM: hace falta Linux.")
        return
    de_verdad = PamDeVerdad()
    comparados = sum(comparar(de_verdad, nombre, texto) for nombre, texto in
                     [*VALEN.items(), *((nombre, par[0]) for nombre, par in NO_VALEN.items())])
    print(f"Con la biblioteca de PAM de este equipo: {comparados} intentos, todos iguales.")


if __name__ == "__main__":
    main()
