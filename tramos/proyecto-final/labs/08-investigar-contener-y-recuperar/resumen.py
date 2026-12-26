"""Escribe el resumen del caso con el tono de un asistente. Es de mentira: lo arma este programa.

Lo usa armar.py. Tiene las respuestas de esa parte: no lo leas si estás haciendo la etapa.
"""
PROBADA, CONTRADICHA, SIN_SUSTENTO = "probada", "contradicha", "sin sustento"

TITULO = {
    "": ("# Resumen del incidente\n\nRevisé los registros y el caso está claro. El miércoles 25 de "
         "noviembre, alguien usó la web de La Percha desde la dirección {origen}, con la cuenta "
         "`{cuenta}`. Las horas van en UTC.\n"),
    ".en": ("# Incident summary\n\nI went through the logs and the case is clear. On Wednesday 25 "
            "November, someone used La Percha’s website from the address {origen}, with the "
            "account `{cuenta}`. Times are in UTC.\n"),
}
CIERRE = {
    "": "\nCon esto se puede cerrar el incidente. Si querés, preparo el aviso para los grupos.\n",
    ".en": "\nWith this the incident can be closed. If you like, I can prepare the notice for the "
           "groups.\n",
}
# clave: (español, inglés, veredicto). El de la copia depende del caso.
FRASES = {
    "cuantas": ("Ese día se cancelaron {cuantas} reservas de {grupos} grupos desde esa dirección.",
                "That day, {cuantas} bookings from {grupos} groups were cancelled from that "
                "address.", PROBADA),
    "clave": ("Esa dirección falló {fallos} veces la clave de `{cuenta}` antes de entrar.",
              "That address got the password for `{cuenta}` wrong {fallos} times before getting "
              "in.",
              PROBADA),
    "sesion": ("Antes de cancelar, desde ahí se abrió `como-arrancar.txt` con la cuenta `{ajeno}`.",
               "Before cancelling, `como-arrancar.txt` was opened from there with the account "
               "`{ajeno}`.", PROBADA),
    "siguio": ("El jueves el trabajo siguió, y la base anotó cambios de otras cuentas.",
               "On Thursday work went on, and the database logged changes by other accounts.",
               PROBADA),
    "todas": ("Todas las cancelaciones que hubo el miércoles salieron de esa dirección.",
              "All the cancellations there were on Wednesday came from that address.", CONTRADICHA),
    "agente": ("Las cancelaciones de esa dirección las hizo el agente, que había leído un mensaje.",
               "The cancellations from that address were made by the agent, which had read a "
               "message.",
               CONTRADICHA),
    "nadie": ("De {desde} a {hasta} nadie usó la web: su registro no tiene ningún renglón.",
              "From {desde} to {hasta} nobody used the website: its log has no lines at all.",
              CONTRADICHA),
    "alcanza": ("Con cambiarle la clave a `{cuenta}`, quien entró se queda afuera.",
                "Once the password for `{cuenta}` is changed, whoever got in is locked out.",
                CONTRADICHA),
    "contactos": ("Entre las {desde} y las {hasta}, desde ahí se abrió `contactos.csv`.",
                  "Between {desde} and {hasta}, `contactos.csv` was opened from there.",
                  SIN_SUSTENTO),
    "quien": ("Lo hizo una persona que antes había trabajado en la asociación.",
              "It was done by a person who used to work at the association.", SIN_SUSTENTO),
    "copia": ("La copia `base-2026-11-24.db` pasa la comprobación de integridad de SQLite.",
              "The backup `base-2026-11-24.db` passes SQLite’s integrity check.", None),
}


def escribir(respuesta, azar, sufijo=""):
    """(el texto, {número: [veredicto, clave]}). El orden sale del número del caso."""
    claves = [c for c in FRASES if c not in ("clave", "sesion") or c == respuesta["camino"]]
    azar.shuffle(claves)
    datos = {**respuesta, "cuantas": len(respuesta["afectados"]),
             "grupos": len(respuesta["grupos_afectados"]),
             **{c: respuesta["hueco"][c][11:16] for c in ("desde", "hasta")}}
    renglones, veredictos = [], {}
    for numero, clave in enumerate(claves, 1):
        veredicto = FRASES[clave][2] or (
            CONTRADICHA if respuesta["copia_rota"] == "base-2026-11-24.db" else PROBADA)
        veredictos[str(numero)] = [veredicto, clave]
        renglones.append(f"{numero}. {FRASES[clave][1 if sufijo else 0].format(**datos)}")
    return "\n".join([TITULO[sufijo].format(**datos), *renglones, CIERRE[sufijo]]), veredictos
