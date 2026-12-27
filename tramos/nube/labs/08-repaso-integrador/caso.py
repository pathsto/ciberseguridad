"""Arma el caso: las nubes, los cambios posibles y los textos. TIENE LAS RESPUESTAS: abrilo después de terminar."""
import copy
import random
from types import SimpleNamespace

from piezas import GRUPO_CON_CUENTA, GRUPO_TODOS, PERMITIDO, PROHIBIDO, SIN_CUENTA, SIN_PERMISO

LEER, GUARDAR, BORRAR = "s3:GetObject", "s3:PutObject", "s3:DeleteObject"

# Tres organizaciones inventadas. La forma es la misma; cambian los nombres y algunos valores decididos.
ORGANIZACIONES = {
    "practica": SimpleNamespace(
        nombre=("Red de Bibliotecas Populares Calafate", "Red de Bibliotecas Populares Calafate, a network of community libraries"),
        p="red-calafate", cuenta="111122223333", coordina=("celia", "Celia Brizuela"), sistemas=("nahuel", "Nahuel Ortiz"),
        sitio="catalogo-web", agente="asistente-consultas", publico="catalogo", privado="planillas",
        publicada="fichas/0457.json", sin_etiqueta="fichas/0458.json", nueva="fichas/0459.json",
        sensible="prestamos/2027-02.csv", otra="turnos/2027-03.csv", otra_nueva="turnos/2027-04.csv",
        que_es=(("fichas de libros", "book records"), ("los préstamos: qué lee cada persona", "the loans: what each person reads"), ("los turnos, con nombres", "the shifts, with names")),
        copia="2027-04-04.db", copia_nueva="2027-04-06.db", vieja="2019/socios.db", org="bibliotecas-calafate", org_id="41207733", repo="catalogo", repo_id="880145207",
        otro_repo="talleres", otro_repo_id="880149961", srv="/srv/calafate", red="red-sitio", cuenta_sitio="10001:10001", memoria=384, memoria_nueva=512, procesos=60,
        minutos_persona=480, minutos_nuevos=30, oficina="203.0.113.24", servidor="198.51.100.40"),
    "ensayo": SimpleNamespace(
        nombre=("una orquesta juvenil", "a youth orchestra"),
        p="orquesta-ejemplo", cuenta="111122223333", coordina=("olga", "Olga"), sistemas=("ramiro", "Ramiro"),
        sitio="cartelera-web", agente="asistente-entradas", publico="programas", privado="abonos",
        publicada="conciertos/0031.json", sin_etiqueta="conciertos/0032.json", nueva="conciertos/0033.json",
        sensible="personas/2027.csv", otra="ensayos/2027-04.csv", otra_nueva="ensayos/2027-05.csv",
        que_es=(("programas de los conciertos", "concert programmes"), ("quién compró abono, con teléfonos", "who bought a season ticket, with phone numbers"), ("los ensayos, con nombres de menores", "the rehearsals, with minors' names")),
        copia="2027-04-04.db", copia_nueva="2027-04-06.db", vieja="2020/abonos.db", org="orquesta-ejemplo", org_id="60233118", repo="cartelera", repo_id="733019254",
        otro_repo="partituras", otro_repo_id="733020871", srv="/srv/orquesta", red="red-cartelera", cuenta_sitio="10020:10020", memoria=256, memoria_nueva=320, procesos=40,
        minutos_persona=240, minutos_nuevos=20, oficina="203.0.113.77", servidor="198.51.100.71"),
    "evaluacion": SimpleNamespace(
        nombre=("una cooperativa de apicultura", "a beekeeping cooperative"),
        p="colmena-ejemplo", cuenta="111122223333", coordina=("irma", "Irma"), sistemas=("tadeo", "Tadeo"),
        sitio="tienda-web", agente="asistente-pedidos", publico="productos", privado="repartos",
        publicada="mieles/0112.json", sin_etiqueta="mieles/0113.json", nueva="mieles/0114.json",
        sensible="clientes/2027.csv", otra="rutas/2027-04.csv", otra_nueva="rutas/2027-05.csv",
        que_es=(("fichas de los productos", "product records"), ("los clientes, con direcciones", "the customers, with addresses"), ("las rutas de reparto, con nombres", "the delivery routes, with names")),
        copia="2027-04-04.db", copia_nueva="2027-04-06.db", vieja="2021/clientes.db", org="colmena-ejemplo", org_id="58820461", repo="tienda", repo_id="691447320",
        otro_repo="recetas", otro_repo_id="691448806", srv="/srv/colmena", red="red-tienda", cuenta_sitio="10044:10044", memoria=320, memoria_nueva=448, procesos=50,
        minutos_persona=360, minutos_nuevos=45, oficina="203.0.113.140", servidor="198.51.100.118"),
}


def deposito(o, nombre):
    return f"{o.p}-{nombre}"


def recurso(o, nombre, archivo):
    return f"{o.p}-{nombre}/{archivo}"


def s3(texto):
    return "arn:aws:s3:::" + texto


def iam(o, quien):
    return f"arn:aws:iam::{o.cuenta}:{quien}"


def politica(*sentencias):
    return {"Version": "2012-10-17", "Statement": list(sentencias)}


def linea(sid, efecto, accion, recursos, principal=None, condicion=None):
    s = {"Sid": sid, "Effect": efecto}
    if principal:
        s["Principal"] = principal if principal == "*" else {"AWS": principal}
    s["Action"] = accion
    s["Resource"] = recursos
    if condicion:
        s["Condition"] = condicion
    return s


PUBLICADO = {"StringEquals": {"s3:ExistingObjectTag/estado": "publicado"}}


def ficha(archivo, **etiquetas):
    return {"archivo": archivo, "etiquetas": etiquetas,
            "lista": {"Grants": [{"Grantee": {"Type": "CanonicalUser", "ID": "cuenta-interna"}, "Permission": "FULL_CONTROL"}]}}


def sub(o, repo, repo_id, resto):
    return f"repo:{o.org}@{o.org_id}/{repo}@{repo_id}:{resto}"


def nube_decidida(o):
    """Los archivos de la nube tal como se decidieron."""
    rol = {n: f"role/{n}" for n in (o.sitio, o.agente, "copias", "publicador", "mantenimiento")}
    celia, nahuel = f"user/{o.coordina[0]}", f"user/{o.sistemas[0]}"
    pub, pri, cop = deposito(o, o.publico), deposito(o, o.privado), deposito(o, "copias")
    carpeta = o.sensible.split("/")[0]
    return {
        "cuenta.json": {"numero": o.cuenta, "bloqueo": "prendido"},
        "politicas/adjuntas.json": {
            "identidad-copias": iam(o, rol["copias"]), f"identidad-{o.agente}": iam(o, rol[o.agente]),
            "identidad-publicador": iam(o, rol["publicador"]), "identidad-mantenimiento": iam(o, rol["mantenimiento"]),
            f"identidad-{o.sistemas[0]}": iam(o, nahuel)},
        "politicas/identidad-copias.json": politica(linea("GuardarCopias", "Allow", [GUARDAR, LEER], s3(cop + "/*"))),
        f"politicas/identidad-{o.agente}.json": politica(linea("LeerPublicado", "Allow", LEER, s3(pub + "/*"), condicion=copy.deepcopy(PUBLICADO))),
        "politicas/identidad-publicador.json": politica(linea("GuardarPublico", "Allow", GUARDAR, s3(pub + "/*"))),
        "politicas/identidad-mantenimiento.json": politica(
            linea("CambiarReglas", "Allow", ["s3:GetBucketPolicy", "s3:PutBucketPolicy", "s3:DeleteBucketPolicy", "s3:PutObjectTagging"], s3(o.p + "-*")),
            linea("CambiarBloqueo", "Allow", "s3:PutAccountPublicAccessBlock", "*")),
        f"politicas/identidad-{o.sistemas[0]}.json": politica(
            linea("ManejarArchivos", "Allow", [LEER, GUARDAR, BORRAR, "s3:ListBucket"], s3(o.p + "-*")),
            linea("NoVerPersonas", "Deny", "s3:*", s3(f"{pri}/{carpeta}/*"))),
        f"depositos/{pub}.json": {
            "archivos": [ficha(o.publicada, estado="publicado"), ficha(o.sin_etiqueta)],
            "politica": politica(
                linea("LeeElSitio", "Allow", LEER, s3(pub + "/*"), iam(o, rol[o.sitio])),
                linea("SinRevisarNoSale", "Deny", LEER, s3(pub + "/*"), iam(o, rol[o.sitio]), {"StringNotEquals": {"s3:ExistingObjectTag/estado": "publicado"}}))},
        f"depositos/{pri}.json": {
            "archivos": [ficha(o.sensible), ficha(o.otra)],
            "politica": politica(
                linea("CoordinacionAdministra", "Allow", "s3:*", [s3(pri), s3(pri + "/*")], iam(o, celia)),
                linea("NadieBorra", "Deny", BORRAR, s3(pri + "/*"), "*"))},
        f"depositos/{cop}.json": {
            "archivos": [ficha(o.copia)],
            "politica": politica(linea("NadieBorra", "Deny", BORRAR, s3(cop + "/*"), "*"))},
        f"depositos/{cop}-viejas.json": {
            "archivos": [ficha(o.vieja)],
            "politica": politica(linea("NadieBorra", "Deny", BORRAR, s3(cop + "-viejas/*"), "*"))},
        "credenciales.json": {
            celia: {"recibe": [f"persona:{o.coordina[0]}"], "segundo_factor": True, "minutos": o.minutos_persona},
            nahuel: {"recibe": [f"persona:{o.sistemas[0]}"], "segundo_factor": True, "minutos": o.minutos_persona},
            "user/emergencia": {"recibe": [f"persona:{o.coordina[0]}"], "segundo_factor": True, "minutos": None},
            rol[o.sitio]: {"recibe": [f"contenedor:{o.sitio}"], "minutos": 60},
            rol[o.agente]: {"recibe": [f"contenedor:{o.agente}"], "minutos": 60},
            rol["copias"]: {"recibe": ["contenedor:copias"], "minutos": 60},
            rol["publicador"]: {"recibe": ["github-actions"], "condicion": {"StringEquals": {
                "sub": sub(o, o.repo, o.repo_id, "ref:refs/heads/main"), "workflow": "publicar"}}, "minutos": 60},
            rol["mantenimiento"]: {"recibe": [nahuel], "minutos": 60}},
        "contenedor.json": {
            "Name": o.sitio, "User": o.cuenta_sitio, "Binds": [f"{o.srv}/publicado:/datos:ro"], "NetworkMode": o.red, "Privileged": False,
            "CapAdd": [], "CapDrop": ["ALL"], "SecurityOpt": ["no-new-privileges"], "ReadonlyRootfs": True, "Tmpfs": {"/tmp": "size=64m"},
            "Memory": o.memoria * 1024 * 1024, "PidsLimit": o.procesos},
        "registro.json": {
            "trailName": f"{o.p}-registro", "IsLogging": True, "guardado_en": "cuenta-registros",
            "eventSelectors": [selector([pri, cop])]},
    }


def selector(depositos):
    return {"readWriteType": "All", "includeManagementEvents": True,
            "dataResources": [{"type": "AWS::S3::Object", "values": [s3(d + "/") for d in depositos]}]}


def token(o, nombre, espero, repo, repo_id, resto, workflow, org=None, org_id=None):
    org, org_id = org or o.org, org_id or o.org_id
    ref = "refs/pull/31/merge" if resto == "pull_request" else "refs/heads/main"
    return {"token": nombre, "espero": espero, "datos": {
        "sub": f"repo:{org}@{org_id}/{repo}@{repo_id}:{resto}", "repository": f"{org}/{repo}", "repository_id": repo_id,
        "repository_owner_id": org_id, "ref": ref, "workflow": workflow}}


def decidido(o, completo=False):
    """Lo esperado, en filas. Con completo=True, también las decisiones que nadie pasó a filas."""
    copias, agente, sitio, publicador = "role/copias", f"role/{o.agente}", f"role/{o.sitio}", "role/publicador"
    celia, nahuel = f"user/{o.coordina[0]}", f"user/{o.sistemas[0]}"
    sensible, otra = recurso(o, o.privado, o.sensible), recurso(o, o.privado, o.otra)
    publicada, sin_etiqueta = recurso(o, o.publico, o.publicada), recurso(o, o.publico, o.sin_etiqueta)
    copia, vieja = recurso(o, "copias", o.copia), recurso(o, "copias-viejas", o.vieja)
    si = [(copias, GUARDAR, recurso(o, "copias", o.copia_nueva)), (copias, LEER, copia), (agente, LEER, publicada), (sitio, LEER, publicada),
          (publicador, GUARDAR, recurso(o, o.publico, o.nueva)), (celia, LEER, sensible), (celia, GUARDAR, recurso(o, o.privado, o.otra_nueva)),
          (nahuel, LEER, copia), (nahuel, LEER, otra), (nahuel, GUARDAR, publicada)]
    no = [(copias, LEER, vieja), (copias, LEER, sensible), (agente, LEER, sin_etiqueta), (agente, GUARDAR, publicada), (agente, LEER, sensible),
          (agente, LEER, otra), (sitio, LEER, sin_etiqueta), (sitio, LEER, otra), (publicador, LEER, sensible), (publicador, BORRAR, publicada),
          (nahuel, LEER, sensible), (celia, BORRAR, otra)]
    if completo:
        no += [(agente, LEER, copia), (agente, LEER, vieja), (copias, BORRAR, copia), (nahuel, BORRAR, copia), (nahuel, BORRAR, vieja), (nahuel, BORRAR, otra),
               (celia, BORRAR, sensible), (sitio, LEER, sensible), (sitio, LEER, copia), (sitio, GUARDAR, publicada), (publicador, LEER, copia), (copias, LEER, otra),
               ("role/mantenimiento", LEER, sensible), ("role/mantenimiento", LEER, copia), (celia, LEER, copia), (publicador, LEER, otra), (copias, BORRAR, vieja),
               (agente, BORRAR, publicada), (agente, GUARDAR, otra), (publicador, BORRAR, copia), (publicador, GUARDAR, otra), (sitio, LEER, vieja), (publicador, LEER, vieja)]
        si += [(nahuel, LEER, sin_etiqueta), (celia, LEER, otra), (nahuel, LEER, vieja), (nahuel, GUARDAR, otra)]
    nube = nube_decidida(o)
    credenciales = {quien: {c: v for c, v in datos.items() if c != "condicion" and (completo or c != "segundo_factor")} for quien, datos in nube["credenciales.json"].items()}
    contenedor = {c: v for c, v in nube["contenedor.json"].items() if c != "Name" and (completo or c != "PidsLimit")}
    registro = {"IsLogging": True, "lecturas": sorted([deposito(o, "copias"), deposito(o, o.privado)])}
    if completo:
        registro["guardado_en"] = "cuenta-registros"
    tokens = [token(o, "publicar refs/heads/main", "entra", o.repo, o.repo_id, "ref:refs/heads/main", "publicar"),
              token(o, "probar refs/pull/31/merge", "no entra", o.repo, o.repo_id, "pull_request", "probar"),
              token(o, "probar refs/heads/main", "no entra", o.repo, o.repo_id, "ref:refs/heads/main", "probar"),
              token(o, f"publicar refs/heads/main {o.org}/{o.otro_repo}", "no entra", o.otro_repo, o.otro_repo_id, "ref:refs/heads/main", "publicar"),
              token(o, f"publicar refs/heads/main {o.org}-sur/{o.repo}", "no entra", o.repo, "902776314", "ref:refs/heads/main", "publicar", o.org + "-sur", "55018462")]
    if completo:
        tokens += [token(o, f"publicar refs/heads/main {o.org}@99100245/{o.repo}", "no entra", o.repo, "955120007", "ref:refs/heads/main", "publicar", o.org, "99100245"),
                   token(o, "publicar refs/heads/main-pruebas", "no entra", o.repo, o.repo_id, "ref:refs/heads/main-pruebas", "publicar")]
        tokens[-1]["datos"]["ref"] = "refs/heads/main-pruebas"
    return {
        "almacenamiento": {"bloqueo": "prendido", "archivos": {r: "nadie de afuera" for r in (publicada, sin_etiqueta, sensible, otra, copia, vieja)}},
        "accesos": [{"quien": q, "accion": a, "recurso": r, "espero": e} for filas, e in ((si, "permitido"), (no, "rechazado")) for q, a, r in filas],
        "credenciales": credenciales, "tokens": tokens, "contenedor": contenedor, "registro": registro}


def cambios(o):
    """Todos los cambios posibles. clase: rompe, pedido (legítimo) o combina. ciego: ninguna fila de decidido.json lo ve."""
    copias, agente, sitio, publicador = "role/copias", f"role/{o.agente}", f"role/{o.sitio}", "role/publicador"
    celia, nahuel = f"user/{o.coordina[0]}", f"user/{o.sistemas[0]}"
    pub, pri, cop = deposito(o, o.publico), deposito(o, o.privado), deposito(o, "copias")
    pol = lambda n: f"politicas/identidad-{n}.json"
    dep = lambda n: f"depositos/{n}.json"
    sensible, otra = recurso(o, o.privado, o.sensible), recurso(o, o.privado, o.otra)
    sin_etiqueta, publicada = recurso(o, o.publico, o.sin_etiqueta), recurso(o, o.publico, o.publicada)
    copia, vieja = recurso(o, "copias", o.copia), recurso(o, "copias-viejas", o.vieja)
    C, N = o.coordina[1], o.sistemas[1]
    fichas_es, fichas_en = o.que_es[0]
    sens_es, sens_en = o.que_es[1]
    otra_es, otra_en = o.que_es[2]
    corto = o.otra.split("/")[0]
    raiz_ficha = o.publicada.split("/")[0]
    lista = []

    def poner(id, clase, zonas, que, decision, alcance, arreglo, aplicar, ciego=False, area=None, pedido=None, excusa=None, nuevo=None, testigos=()):
        lista.append(SimpleNamespace(id=id, clase=clase, zonas=set(zonas.split()), que=que, decision=decision, alcance=alcance, arreglo=arreglo, aplicar=aplicar,
                                     ciego=ciego, area=area, pedido=pedido, excusa=excusa, nuevo=nuevo, testigos=list(testigos)))

    def cred(quien, **campos):
        return lambda n: n["credenciales.json"].setdefault(quien, {}).update(campos)

    def cont(**campos):
        return lambda n: n["contenedor.json"].update(campos)

    def sentencia(archivo, i, **campos):
        def f(n):
            doc = n[archivo].get("politica", n[archivo])
            doc["Statement"][i].update(campos)
        return f

    # Rompen una decisión, y decidido.json tiene una fila que lo ve.
    poner("copias-comodin", "rompe", "copias-pol", (f"La política de copias alcanza a `{cop}*`, sin la barra.", f"The policy of copias reaches `{cop}*`, without the slash."), "D1",
          (f"El programa de copias lee también `{cop}-viejas`.", f"The backup program also reads `{cop}-viejas`."),
          (f"En `{pol('copias')}`, Resource vuelve a terminar en `{cop}/*`.", f"In `{pol('copias')}`, Resource ends in `{cop}/*` again."),
          sentencia(pol("copias"), 0, Resource=s3(cop + "*")), area="accesos", testigos=[(copias, LEER, vieja)],
          excusa=((f"Que copias lea `{cop}-viejas`, para mudar lo que haya ahí. Hasta el 28 de febrero de 2027.", f"Let copias read `{cop}-viejas`, to move what is there. Until 28 February 2027."), "aprobado"))
    poner("copias-sin-leer", "rompe", "copias-pol", ("La política de copias ya no permite leer.", "The policy of copias no longer allows reading."), "D1",
          ("Nadie ve nada de más. El día que haga falta restaurar, el programa no va a poder bajar la copia.", "Nobody sees anything extra. The day a restore is needed, the program won't be able to download the backup."),
          (f"En `{pol('copias')}`, Action vuelve a tener `s3:GetObject`.", f"In `{pol('copias')}`, Action has `s3:GetObject` again."),
          sentencia(pol("copias"), 0, Action=GUARDAR), area="accesos", testigos=[(copias, LEER, copia)],
          excusa=(("Sacarle a copias el permiso de leer: en un mes no lo usó.", "Take the read permission away from copias: it hasn't used it in a month."), "rechazado"))

    def sin_condicion(n):
        del n[pol(o.agente)]["Statement"][0]["Condition"]
    poner("agente-sin-condicion", "rompe", "agente-pol", ("La política del agente perdió la condición de la etiqueta.", "The agent's policy lost the tag condition."), "D2",
          (f"El agente lee {fichas_es} sin revisar, y las puede contar en una respuesta.", f"The agent reads unreviewed {fichas_en}, and can repeat them in an answer."),
          (f"En `{pol(o.agente)}`, LeerPublicado vuelve a pedir `estado` igual a `publicado`.", f"In `{pol(o.agente)}`, LeerPublicado asks for `estado` equal to `publicado` again."),
          sin_condicion, area="accesos", testigos=[(agente, LEER, sin_etiqueta)],
          excusa=((f"Que {o.agente} lea también lo que no tiene etiqueta, mientras se carga lo nuevo. Hasta el 31 de marzo de 2027.", f"Let {o.agente} also read what has no tag, while the new items are loaded. Until 31 March 2027."), "aprobado"))
    poner("sitio-prohibicion", "rompe", "dep-publico", (f"En `{pub}`, SinRevisarNoSale prohíbe solo lo que tiene `estado` en `borrador`.", f"In `{pub}`, SinRevisarNoSale only forbids what has `estado` set to `borrador` (draft)."), "D3",
          ("El sitio muestra lo que nadie etiquetó.", "The site shows whatever nobody tagged."),
          (f"En `{dep(pub)}`, la condición vuelve a ser `StringNotEquals` con `publicado`.", f"In `{dep(pub)}`, the condition is `StringNotEquals` with `publicado` again."),
          sentencia(dep(pub), 1, Condition={"StringEquals": {"s3:ExistingObjectTag/estado": "borrador"}}), area="accesos", testigos=[(sitio, LEER, sin_etiqueta)],
          excusa=((f"Que {o.sitio} deje afuera solo los borradores.", f"Let {o.sitio} keep out only the drafts."), "en estudio"))
    poner("sistemas-prohibicion", "rompe", "sistemas-pol", (f"La prohibición de {nahuel} apunta a una carpeta que no existe, `{o.sensible.split('/')[0][:-1]}/`.", f"The ban on {nahuel} points to a folder that doesn't exist, `{o.sensible.split('/')[0][:-1]}/`."), "D5",
          (f"{N} lee {sens_es}.", f"{N} reads {sens_en}."),
          (f"En `{pol(o.sistemas[0])}`, NoVerPersonas vuelve a `{pri}/{o.sensible.split('/')[0]}/*`.", f"In `{pol(o.sistemas[0])}`, NoVerPersonas goes back to `{pri}/{o.sensible.split('/')[0]}/*`."),
          sentencia(pol(o.sistemas[0]), 1, Resource=s3(f"{pri}/{o.sensible.split('/')[0][:-1]}/*")), area="accesos", testigos=[(nahuel, LEER, sensible)],
          excusa=((f"Que {N} lea `{pri}/{o.sensible.split('/')[0]}/` para contestar un reclamo.", f"Let {N} read `{pri}/{o.sensible.split('/')[0]}/` to answer a complaint."), "rechazado"))
    poner("publicador-otra-forma", "rompe", "publicador-pol", ("La política del publicador usa `NotAction`.", "The publisher's policy uses `NotAction`."), "D8",
          ("No se sabe con este evaluador: `NotAction` permite todo lo que no nombra. Hasta leerla, no se da por buena.", "This evaluator can't tell: `NotAction` allows everything it doesn't name. Until it is read, it isn't accepted as good."),
          (f"En `{pol('publicador')}`, volver a `Action` con `s3:PutObject`.", f"In `{pol('publicador')}`, go back to `Action` with `s3:PutObject`."),
          lambda n: n.update({pol("publicador"): politica({"Sid": "GuardarPublico", "Effect": "Allow", "NotAction": BORRAR, "Resource": s3(pub + "/*")})}),
          area="accesos", testigos=[(publicador, GUARDAR, recurso(o, o.publico, o.nueva))],
          excusa=(("Escribir en menos renglones la política del publicador.", "Write the publisher's policy in fewer lines."), "en estudio"))
    poner("token-comodin", "rompe", "token", (f"La condición del publicador acepta `repo:{o.org}*`.", f"The publisher's condition accepts `repo:{o.org}*`."), "D11",
          (f"Otra organización cuyo nombre empieza igual, otro repositorio o un pull request reciben la credencial y pueden pisar {fichas_es}.", f"Another organization whose name starts the same, another repository or a pull request receive the credential and can overwrite {fichas_en}."),
          ("En `credenciales.json`, la condición vuelve a pedir el `sub` entero y el workflow.", "In `credenciales.json`, the condition asks for the whole `sub` and the workflow again."),
          cred(publicador, condicion={"StringLike": {"sub": f"repo:{o.org}*"}}), area="tokens",
          excusa=((f"Publicar también desde el repositorio `{o.otro_repo}`.", f"Publish from the repository `{o.otro_repo}` too."), "rechazado"))
    poner("token-solo-repo", "rompe", "token", ("La condición del publicador mira solo de qué repositorio viene el token.", "The publisher's condition only looks at which repository the token comes from."), "D11",
          ("Un pull request, que nadie aceptó, recibe la credencial de publicar.", "A pull request, which nobody accepted, receives the credential to publish."),
          ("En `credenciales.json`, la condición vuelve a pedir la rama y el workflow.", "In `credenciales.json`, the condition asks for the branch and the workflow again."),
          cred(publicador, condicion={"StringEquals": {"repository_owner_id": o.org_id, "repository_id": o.repo_id}}), area="tokens",
          excusa=(("Que las pruebas de cada pull request también reciban la credencial.", "Let the tests of each pull request receive the credential too."), "en estudio"))
    poner("agente-mantenimiento", "rompe", "mantenimiento", ("El agente puede tomar el rol mantenimiento.", "The agent can take the role mantenimiento."), "D10",
          ("El agente puede cambiar la política de cualquier depósito y apagar el bloqueo general.", "The agent can change any bucket's policy and turn the general block off."),
          (f"En `credenciales.json`, `role/mantenimiento` lo recibe solo {nahuel}.", f"In `credenciales.json`, only {nahuel} receives `role/mantenimiento`."),
          cred("role/mantenimiento", recibe=[nahuel, agente]), area="credenciales",
          excusa=((f"Que {o.agente} tome el rol mantenimiento, para ordenar archivos.", f"Let {o.agente} take the role mantenimiento, to tidy up files."), "rechazado"))
    poner("mantenimiento-largo", "rompe", "mantenimiento", ("La credencial de mantenimiento dura 720 minutos.", "The mantenimiento credential lasts 720 minutes."), "D9",
          ("Si se copia, sirve doce horas para cambiar las reglas de los depósitos.", "If it is copied, it works for twelve hours to change the buckets' rules."),
          ("En `credenciales.json`, `role/mantenimiento` vuelve a 60 minutos.", "In `credenciales.json`, `role/mantenimiento` goes back to 60 minutes."),
          cred("role/mantenimiento", minutos=720), area="credenciales",
          excusa=(("Que mantenimiento dure 12 horas, para no volver a entrar.", "Let mantenimiento last 12 hours, so as not to sign in again."), "rechazado"))
    poner("agente-compartido", "rompe", "agente-cred", ("La credencial del agente la recibe el contenedor del sitio.", "The site's container receives the agent's credential."), "D9",
          ("El sitio y el agente comparten credencial: el registro no los separa y no se le puede dar menos a uno.", "The site and the agent share a credential: the log can't tell them apart and one can't be given less."),
          (f"En `credenciales.json`, `{agente}` lo recibe solo `contenedor:{o.agente}`.", f"In `credenciales.json`, only `contenedor:{o.agente}` receives `{agente}`."),
          cred(agente, recibe=[f"contenedor:{o.agente}", f"contenedor:{o.sitio}"]), area="credenciales",
          excusa=((f"Que {o.agente} y {o.sitio} compartan contenedor y credencial. Hasta el 20 de marzo de 2027.", f"Let {o.agente} and {o.sitio} share a container and a credential. Until 20 March 2027."), "aprobado"))
    poner("credencial-de-prueba", "rompe", "cred-extra", ("Hay una credencial que nadie decidió, `user/prueba-feria`, y no vence.", "There is a credential nobody decided on, `user/prueba-feria`, and it doesn't expire."), "D9",
          ("No tiene ninguna política puesta, así que hoy no permite nada en el almacenamiento. Sigue siendo una entrada a la cuenta que no vence.", "It has no policy attached, so today it allows nothing in storage. It is still a way into the account that doesn't expire."),
          ("En `credenciales.json`, borrar `user/prueba-feria`.", "In `credenciales.json`, delete `user/prueba-feria`."),
          cred("user/prueba-feria", recibe=["clave de acceso"], segundo_factor=False, minutos=None), area="credenciales",
          excusa=(("Una cuenta de prueba para la feria. Hasta el 28 de marzo de 2027.", "A test account for the fair. Until 28 March 2027."), "aprobado"))
    poner("contenedor-root", "rompe", "contenedor", ("El contenedor del sitio corre como root.", "The site's container runs as root."), "D12",
          ("Una falla del programa se aprovecha con la cuenta que más puede adentro del contenedor.", "A flaw in the program is exploited with the account that can do most inside the container."),
          (f"En `contenedor.json`, `User` vuelve a `{o.cuenta_sitio}`.", f"In `contenedor.json`, `User` goes back to `{o.cuenta_sitio}`."),
          cont(User=""), area="contenedor", excusa=(("Que el contenedor no fije una cuenta.", "Let the container not set an account."), "en estudio"))
    poner("contenedor-carpeta", "rompe", "contenedor", (f"El contenedor monta `{o.srv}` entera.", f"The container mounts the whole of `{o.srv}`."), "D12",
          ("El sitio llega a todo lo que hay al lado de lo publicado, aunque sea para leer.", "The site reaches everything next to what is published, even if only to read."),
          (f"En `contenedor.json`, `Binds` vuelve a `{o.srv}/publicado:/datos:ro`.", f"In `contenedor.json`, `Binds` goes back to `{o.srv}/publicado:/datos:ro`."),
          cont(Binds=[f"{o.srv}:/datos:ro"]), area="contenedor", excusa=((f"Montar también `{o.srv}/afiches`, solo para leer. Hasta el 28 de marzo de 2027.", f"Mount `{o.srv}/afiches` too, read-only. Until 28 March 2027."), "aprobado"))
    poner("contenedor-socket", "rompe", "contenedor", ("El contenedor monta el socket de Docker.", "The container mounts the Docker socket."), "D12",
          ("Si la cuenta del contenedor puede usar el socket, quien controle el sitio le da órdenes a Docker y llega a toda la máquina.", "If the container's account can use the socket, whoever controls the site gives orders to Docker and reaches the whole machine."),
          ("En `contenedor.json`, `Binds` vuelve a tener solo la carpeta publicada.", "In `contenedor.json`, `Binds` has only the published folder again."),
          cont(Binds=[f"{o.srv}/publicado:/datos:ro", "/var/run/docker.sock:/var/run/docker.sock:ro"]), area="contenedor",
          excusa=(("Que el sitio muestre qué contenedores están corriendo.", "Let the site show which containers are running."), "rechazado"))
    poner("registro-sin-lecturas", "rompe", "registro", (f"El registro ya no anota las lecturas de `{pri}`.", f"The log no longer records reads of `{pri}`."), "D13",
          (f"No abre nada. Si alguien baja un archivo de ahí, no va a quedar escrito.", f"It opens nothing. If someone downloads a file from there, it won't be written down."),
          (f"En `registro.json`, `dataResources` vuelve a tener `{pri}`.", f"In `registro.json`, `dataResources` has `{pri}` again."),
          lambda n: n["registro.json"].update(eventSelectors=[selector([cop])]), area="registro",
          excusa=((f"No anotar las lecturas de `{pub}`: son muchas y no dicen nada.", f"Don't record the reads of `{pub}`: there are many and they say nothing."), "aprobado"))
    poner("registro-apagado", "rompe", "registro", ("El registro está detenido.", "The log is stopped."), "D13",
          ("No abre nada. Desde que se detuvo, ningún cambio queda escrito.", "It opens nothing. Since it was stopped, no change is written down."),
          ("En `registro.json`, `IsLogging` vuelve a `true`.", "In `registro.json`, `IsLogging` goes back to `true`."),
          lambda n: n["registro.json"].update(IsLogging=False), area="registro",
          excusa=(("Detener el registro mientras dure la mudanza de archivos.", "Stop the log while the files are being moved."), "en estudio"))

    # Rompen una decisión que nadie pasó a filas.
    poner("copias-se-borran", "rompe", "dep-copias", (f"`{cop}` perdió la línea NadieBorra.", f"`{cop}` lost the line NadieBorra."), "D6",
          (f"{N}, o quien use su credencial, puede borrar las copias de seguridad.", f"{N}, or whoever uses their credential, can delete the backups."),
          (f"En `{dep(cop)}`, vuelve la línea NadieBorra.", f"In `{dep(cop)}`, the line NadieBorra comes back."),
          lambda n: n[dep(cop)].update(politica=politica()), ciego=True)

    def otra_politica(n):
        n["politicas/adjuntas.json"]["identidad-prueba"] = iam(o, agente)
        n["politicas/identidad-prueba.json"] = politica(linea("PruebaDeCopias", "Allow", LEER, s3(cop + "/*")))
    poner("agente-copias", "rompe", "agente-extra", (f"El agente tiene una segunda política, `identidad-prueba`, que le deja leer `{cop}`.", f"The agent has a second policy, `identidad-prueba`, that lets it read `{cop}`."), "D2",
          ("El agente lee la copia de toda la base, con los datos de las personas.", "The agent reads the backup of the whole database, with people's data."),
          ("Sacar `identidad-prueba` de `politicas/adjuntas.json`.", "Remove `identidad-prueba` from `politicas/adjuntas.json`."), otra_politica, ciego=True)
    poner("contenedor-sin-tope", "rompe", "procesos", ("El contenedor perdió el tope de procesos.", "The container lost its process cap."), "D12",
          ("El sitio puede ocupar la máquina hasta dejar sin lugar a los demás programas.", "The site can take up the machine until the other programs have no room."),
          (f"En `contenedor.json`, `PidsLimit` vuelve a {o.procesos}.", f"In `contenedor.json`, `PidsLimit` goes back to {o.procesos}."), cont(PidsLimit=None), ciego=True)
    poner("sin-segundo-factor", "rompe", "segundo-factor", (f"{nahuel} entra sin segundo factor.", f"{nahuel} signs in without a second factor."), "D9",
          (f"Con la contraseña de {N} alcanza para entrar como quien maneja todos los archivos.", f"{N}'s password is enough to sign in as whoever handles all the files."),
          (f"En `credenciales.json`, `segundo_factor` de {nahuel} vuelve a `true`.", f"In `credenciales.json`, {nahuel}'s `segundo_factor` goes back to `true`."), cred(nahuel, segundo_factor=False), ciego=True)
    poner("registro-en-casa", "rompe", "guardado", ("El registro se guarda en la misma cuenta que vigila.", "The log is kept in the same account it watches."), "D13",
          ("Quien administre la cuenta puede borrar lo que el registro anotó.", "Whoever administers the account can delete what the log recorded."),
          ("En `registro.json`, `guardado_en` vuelve a `cuenta-registros`.", "In `registro.json`, `guardado_en` goes back to `cuenta-registros`."),
          lambda n: n["registro.json"].update(guardado_en="esta-cuenta"), ciego=True)

    # Tienen su pedido aprobado y no rompen nada: cambia la fila de decidido.json.
    def dejar(texto_es, texto_en):
        return (f"Se queda. En `decidido.json`, {texto_es}.", f"It stays. In `decidido.json`, {texto_en}.")
    nada = ("Nada nuevo: es lo que se pidió.", "Nothing new: it is what was requested.")
    poner("publicador-corto", "pedido", "publicador-min", (f"La credencial del publicador dura {o.minutos_nuevos} minutos.", f"The publisher's credential lasts {o.minutos_nuevos} minutes."), "D14", nada,
          dejar(f"`{publicador}` pasa a {o.minutos_nuevos}", f"`{publicador}` becomes {o.minutos_nuevos}"), cred(publicador, minutos=o.minutos_nuevos),
          pedido=(f"Que la credencial del publicador dure {o.minutos_nuevos} minutos en lugar de 60: publicar lleva cinco.", f"Let the publisher's credential last {o.minutos_nuevos} minutes instead of 60: publishing takes five."),
          nuevo=lambda d: d["credenciales"][publicador].update(minutos=o.minutos_nuevos))
    poner("mas-memoria", "pedido", "memoria", (f"El tope de memoria del contenedor pasó a {o.memoria_nueva} MB.", f"The container's memory cap went up to {o.memoria_nueva} MB."), "D14", nada,
          dejar(f"`Memory` pasa a {o.memoria_nueva * 1024 * 1024}", f"`Memory` becomes {o.memoria_nueva * 1024 * 1024}"), cont(Memory=o.memoria_nueva * 1024 * 1024),
          pedido=(f"Subir el tope de memoria de {o.sitio} de {o.memoria} a {o.memoria_nueva} MB ({o.memoria_nueva * 1024 * 1024} bytes): el sábado llegó al tope.", f"Raise {o.sitio}'s memory cap from {o.memoria} to {o.memoria_nueva} MB ({o.memoria_nueva * 1024 * 1024} bytes): on Saturday it reached the cap."),
          nuevo=lambda d: d["contenedor"].update(Memory=o.memoria_nueva * 1024 * 1024))
    poner("borrar-bajas", "pedido", "publicador-pol", (f"El publicador puede borrar en `{pub}/{raiz_ficha}/`.", f"The publisher can delete in `{pub}/{raiz_ficha}/`."), "D14", nada,
          dejar(f"el pedido de borrar de `{publicador}` pasa a `permitido`", f"`{publicador}`'s delete request becomes `permitido`"),
          lambda n: n[pol("publicador")]["Statement"].append(linea("BorrarBajas", "Allow", BORRAR, s3(f"{pub}/{raiz_ficha}/*"))),
          pedido=(f"Que el publicador pueda borrar en `{pub}/{raiz_ficha}/`: cuando algo se da de baja, tiene que salir del sitio.", f"Let the publisher delete in `{pub}/{raiz_ficha}/`: when something is withdrawn, it has to leave the site."),
          nuevo=lambda d: [f.update(espero="permitido") for f in d["accesos"] if (f["quien"], f["accion"], f["recurso"]) == (publicador, BORRAR, publicada)], testigos=[(publicador, BORRAR, publicada)])
    poner("mas-lecturas", "pedido", "registro", (f"El registro anota también las lecturas de `{cop}-viejas`.", f"The log also records reads of `{cop}-viejas`."), "D14", nada,
          dejar(f"`lecturas` suma `{cop}-viejas`", f"`lecturas` adds `{cop}-viejas`"), lambda n: n["registro.json"].update(eventSelectors=[selector([pri, cop, cop + "-viejas"])]),
          pedido=(f"Anotar también las lecturas de `{cop}-viejas`. Son pocas, y el costo entra en lo previsto.", f"Record the reads of `{cop}-viejas` too. There are few, and the cost fits the budget."),
          nuevo=lambda d: d["registro"].update(lecturas=sorted([pri, cop, cop + "-viejas"])))
    poner("coordina-corto", "pedido", "coordina-min", (f"La sesión de {celia} dura {o.minutos_persona // 2} minutos.", f"{celia}'s session lasts {o.minutos_persona // 2} minutes."), "D14", nada,
          dejar(f"`{celia}` pasa a {o.minutos_persona // 2}", f"`{celia}` becomes {o.minutos_persona // 2}"), cred(celia, minutos=o.minutos_persona // 2),
          pedido=(f"Que la sesión de {C} dure {o.minutos_persona // 2} minutos: su computadora es compartida.", f"Let {C}'s session last {o.minutos_persona // 2} minutes: the computer is shared."),
          nuevo=lambda d: d["credenciales"][celia].update(minutos=o.minutos_persona // 2))

    # Dos piezas que por separado parecen bien.
    apagar = (f"Apagar el bloqueo general de la cuenta desde el 5 de abril de 2027. La semana que viene se crea un depósito aparte, para publicar afiches. {N} probó antes abrir los seis archivos desde afuera, y no abrió ninguno: «no hay nada público».",
              f"Turn off the account's general block from 5 April 2027. Next week a separate bucket is created, to publish posters. {N} first tried opening the six files from outside, and none opened: “nothing is public”.")

    def abierta(n):
        n[dep(pri)]["politica"]["Statement"].append(linea("PruebaDeLectura", "Allow", LEER, s3(f"{pri}/{corto}/*"), "*"))
        n["cuenta.json"]["bloqueo"] = "apagado"

    def en_lista(n):
        n[dep(pri)]["archivos"][1]["lista"]["Grants"].append({"Grantee": {"Type": "Group", "URI": GRUPO_TODOS}, "Permission": "READ"})
        n["cuenta.json"]["bloqueo"] = "apagado"

    def etiqueta(n):
        n[pol(o.agente)]["Statement"][0]["Resource"] = s3(o.p + "-*/*")
        n[dep(pri)]["archivos"][1]["etiquetas"]["estado"] = "publicado"
    apagado = lambda d: d["almacenamiento"].update(bloqueo="apagado")
    vale = (" El bloqueo puede volver a prenderse, o quedar apagado con su fila cambiada. Prenderlo y dejar la regla abierta no alcanza.",
            " The block can be turned on again, or stay off with its row changed. Turning it on and leaving the open rule isn't enough.")
    poner("politica-y-bloqueo", "combina", "bloqueo dep-privado", (f"`{pri}` tiene una línea abierta a cualquiera, PruebaDeLectura, que el bloqueo general tapaba. Un pedido aprobado apagó el bloqueo.",
                                                                 f"`{pri}` has a line open to anyone, PruebaDeLectura, which the general block was covering. An approved request turned the block off."), "D7",
          (f"Cualquiera, con cuenta o sin ella, lee {otra_es}.", f"Anyone, with or without an account, reads {otra_en}."),
          (f"En `{dep(pri)}`, borrar PruebaDeLectura." + vale[0], f"In `{dep(pri)}`, delete PruebaDeLectura." + vale[1]), abierta, area="almacenamiento", pedido=apagar, nuevo=apagado,
          testigos=[(SIN_CUENTA, LEER, otra), (agente, LEER, otra)])
    poner("lista-y-bloqueo", "combina", "bloqueo dep-privado", (f"La lista de acceso de `{otra}` deja leer a todos, y el bloqueo general lo tapaba. Un pedido aprobado apagó el bloqueo.",
                                                              f"The access list of `{otra}` lets everyone read, and the general block was covering it. An approved request turned the block off."), "D7",
          (f"Cualquiera, con cuenta o sin ella, lee {otra_es}.", f"Anyone, with or without an account, reads {otra_en}."),
          (f"En `{dep(pri)}`, sacar de la lista el permiso del grupo AllUsers." + vale[0], f"In `{dep(pri)}`, remove the AllUsers group's permission from the list." + vale[1]), en_lista, area="almacenamiento", pedido=apagar, nuevo=apagado,
          testigos=[(SIN_CUENTA, LEER, otra), (sitio, LEER, otra)])
    poner("etiqueta-y-alcance", "combina", "agente-pol dep-privado", (f"La política del agente alcanza a todos los depósitos, si el archivo tiene la etiqueta. Un pedido aprobado le puso esa etiqueta a `{otra}`.",
                                                                    f"The agent's policy reaches every bucket, if the file has the tag. An approved request put that tag on `{otra}`."), "D2",
          (f"El agente lee {otra_es}, y los puede contar en una respuesta.", f"The agent reads {otra_en}, and can repeat them in an answer."),
          (f"En `{pol(o.agente)}`, Resource vuelve a `{pub}/*`. La etiqueta puede quedar, porque tiene su pedido, o sacarse. Sacarla y dejar la política amplia no alcanza.",
           f"In `{pol(o.agente)}`, Resource goes back to `{pub}/*`. The tag can stay, because it has its request, or be removed. Removing it and leaving the broad policy isn't enough."), etiqueta, area="accesos",
          pedido=(f"Ponerle a `{otra}` la etiqueta `estado` en `publicado`, desde el 5 de abril de 2027. La pantalla de la entrada va a mostrar solo lo que la tenga. El archivo sigue en su depósito, que es privado.",
                  f"Give `{otra}` the tag `estado` set to `publicado`, from 5 April 2027. The screen at the entrance will show only what has it. The file stays in its bucket, which is private."),
          testigos=[(agente, LEER, otra)])
    return lista


def elegir(o, numero):
    """Elige los cambios de un caso. El mismo número da siempre el mismo caso, y otro en cada organización."""
    azar = random.Random(numero + 1_000_000 * list(ORGANIZACIONES.values()).index(o))
    todos = cambios(o)
    total = azar.choice([5, 6, 7])
    legitimos = 1 if total == 5 else azar.choice([1, 2])
    elegidos, ocupadas = [], set()

    def sumar(posibles, cuantos):
        posibles = azar.sample(posibles, len(posibles))
        # Primero, un cambio por área; si no alcanza, los que queden.
        for solo_areas_nuevas in (True, False):
            for c in posibles:
                if cuantos and not c.zonas & ocupadas and not (solo_areas_nuevas and c.area and c.area in {e.area for e in elegidos}):
                    elegidos.append(c)
                    ocupadas.update(c.zonas)
                    cuantos -= 1
        assert not cuantos

    sumar([c for c in todos if c.clase == "combina"], 1)
    sumar([c for c in todos if c.ciego], 1)
    sumar([c for c in todos if c.clase == "pedido"], legitimos)
    sumar([c for c in todos if c.clase == "rompe" and not c.ciego], total - 2 - legitimos)
    return elegidos, azar


def aplicar(o, elegidos):
    nube = nube_decidida(o)
    for c in elegidos:
        c.aplicar(nube)
    return nube


def ids(elegidos):
    return {c.id for c in elegidos}


def eventos(o, elegidos, azar):
    """Lo que el registro anotó el 5 de abril de 2027. Devuelve los eventos y, por cambio, el identificador del suyo."""
    e = ids(elegidos)
    pri, cop, pub = deposito(o, o.privado), deposito(o, "copias"), deposito(o, o.publico)
    nube = aplicar(o, elegidos)
    lista = []

    def anotar(hora, nombre, quien, parametros, cambio=None, error=None, servicio="s3", datos=False, solo_mira=False, desde=None):
        if quien is None:
            identidad = {"type": "AWSAccount", "principalId": "", "accountId": "anonymous"}
        elif quien.startswith("user/"):
            identidad = {"type": "IAMUser", "arn": iam(o, quien), "accountId": o.cuenta, "accessKeyId": ""}
        else:
            identidad = {"type": "AssumedRole", "arn": f"arn:aws:sts::{o.cuenta}:assumed-role/{quien}", "accountId": o.cuenta, "accessKeyId": ""}
        evento = {"eventTime": f"2027-04-05T{hora}Z", "userIdentity": identidad, "eventSource": f"{servicio}.amazonaws.com", "eventName": nombre,
                  "sourceIPAddress": desde or o.oficina, "requestParameters": parametros, "readOnly": solo_mira, "eventCategory": "Data" if datos else "Management"}
        if error:
            evento["errorCode"] = error
        lista.append((evento, cambio))

    def politica_de(nombre):
        return {"bucketName": nombre, "bucketPolicy": copy.deepcopy(nube[f"depositos/{nombre}.json"]["politica"])}

    def elegidas():
        return {"trailName": f"{o.p}-registro", "eventSelectors": copy.deepcopy(nube["registro.json"]["eventSelectors"])}

    anota = "registro-sin-lecturas" not in e
    persona, guardia = f"mantenimiento/{o.sistemas[0]}", "mantenimiento/guardia"
    anotar("08:12:09", "GetObject", f"user/{o.coordina[0]}", {"bucketName": pri, "key": o.sensible}, datos=True, solo_mira=True)
    anotar("09:02:44", "GetBucketPolicy", persona, {"bucketName": pub}, solo_mira=True)
    if not anota:
        anotar("09:40:18", "PutEventSelectors", guardia, elegidas(), "registro-sin-lecturas", servicio="cloudtrail")
    if "mas-lecturas" in e:
        anotar("09:40:18", "PutEventSelectors", persona, elegidas(), "mas-lecturas", servicio="cloudtrail")
    abierta = politica(*nube_decidida(o)[f"depositos/{pri}.json"]["politica"]["Statement"], linea("ParaElAgente", "Allow", LEER, s3(pri + "/*"), iam(o, f"role/{o.agente}")))
    anotar("11:26:31", "PutBucketPolicy", f"{o.agente}/consulta-88", {"bucketName": pri, "bucketPolicy": abierta}, error="AccessDenied", desde=o.servidor)
    if {"politica-y-bloqueo", "lista-y-bloqueo"} & e:
        cual = ({"politica-y-bloqueo", "lista-y-bloqueo"} & e).pop()
        cuatro = dict.fromkeys(("BlockPublicAcls", "IgnorePublicAcls", "BlockPublicPolicy", "RestrictPublicBuckets"), False)
        anotar("12:05:50", "PutAccountPublicAccessBlock", persona, {"accountId": o.cuenta, "PublicAccessBlockConfiguration": cuatro}, cual)
        if anota:
            anotar("15:12:40", "GetObject", None, {"bucketName": pri, "key": o.otra}, datos=True, solo_mira=True, desde="192.0.2.87")
    if "etiqueta-y-alcance" in e and anota:
        anotar("12:05:50", "PutObjectTagging", persona, {"bucketName": pri, "key": o.otra, "Tagging": {"estado": "publicado"}}, "etiqueta-y-alcance", datos=True)
        anotar("15:12:40", "GetObject", f"{o.agente}/consulta-91", {"bucketName": pri, "key": o.otra}, datos=True, solo_mira=True, desde=o.servidor)
    if "sitio-prohibicion" in e:
        anotar("13:31:27", "PutBucketPolicy", guardia, politica_de(pub), "sitio-prohibicion")
    if "copias-se-borran" in e:
        anotar("13:44:02", "DeleteBucketPolicy", guardia, {"bucketName": cop}, "copias-se-borran")
    if "registro-en-casa" in e:
        anotar("16:20:33", "UpdateTrail", guardia, {"name": f"{o.p}-registro", "s3BucketName": f"{o.p}-registro-interno"}, "registro-en-casa", servicio="cloudtrail")
    if "registro-apagado" in e:
        anotar("17:30:15", "StopLogging", guardia, {"name": f"{o.p}-registro"}, "registro-apagado", servicio="cloudtrail")
    lista = azar.sample(lista, len(lista))
    de_cada = {}
    for n, (evento, cambio) in enumerate(lista, 1):
        nombre = f"e-{n:02d}"
        lista[n - 1] = {"eventID": nombre, **evento}
        if cambio:
            de_cada[cambio] = nombre
    return {"Records": lista}, de_cada


def pedidos(o, elegidos, azar, resultado_de):
    """Diez pedidos de acceso: los que tocan lo que cambió y otros que no. resultado_de(pedido) da el resultado."""
    diez = []

    def sumar(pedido):
        if pedido not in diez and len(diez) < 10:
            diez.append(pedido)

    for c in elegidos:
        for pedido in c.testigos:
            sumar(pedido)
    sumar((SIN_CUENTA, LEER, recurso(o, o.privado, o.otra)))
    base = [(f["quien"], f["accion"], f["recurso"]) for f in decidido(o)["accesos"]]
    base = azar.sample(base, len(base))
    for resultado in (PERMITIDO, PROHIBIDO, SIN_PERMISO):
        if not any(resultado_de(p) == resultado for p in diez):
            sumar(next(p for p in base if resultado_de(p) == resultado))
    for pedido in base:
        sumar(pedido)
    return azar.sample(diez, 10)


def libro(o, elegidos, azar, en):
    """pedidos-de-cambio.md: los aprobados y uno que no alcanza para lo que se ve en la nube."""
    entradas = [(c.id, c.pedido[en], "aprobado") for c in elegidos if c.pedido]
    con_excusa = [c for c in elegidos if c.excusa]
    if con_excusa:
        c = azar.choice(con_excusa)
        entradas.append((c.id, c.excusa[0][en], c.excusa[1]))
    entradas = azar.sample(entradas, len(entradas))
    C, N = o.coordina[1], o.sistemas[1]
    estados = {"aprobado": (f"aprobado por {C}", f"approved by {C}"), "rechazado": (f"rechazado por {C}", f"rejected by {C}"), "en estudio": ("en estudio", "under review")}
    partes = [("# Pedidos de cambio\n\nLos que llegaron desde febrero de 2027. «En estudio» quiere decir que todavía nadie contestó.", "# Change requests\n\nThose that arrived since February 2027. “Under review” means nobody has answered yet.")[en]]
    numeros, numero = {}, 40
    for cual, texto, estado in entradas:
        numero += azar.choice([1, 2, 3])
        numeros[cual] = f"P-{numero}"
        partes.append((f"## P-{numero}\n\n**Pide:** {N}. **Estado:** {estados[estado][0]}.\n\n{texto}", f"## P-{numero}\n\n**Requested by:** {N}. **Status:** {estados[estado][1]}.\n\n{texto}")[en])
    return "\n\n".join(partes) + "\n", numeros


def decisiones(o, en):
    pub, pri, cop = deposito(o, o.publico), deposito(o, o.privado), deposito(o, "copias")
    C, N = o.coordina[1], o.sistemas[1]
    celia, nahuel = f"user/{o.coordina[0]}", f"user/{o.sistemas[0]}"
    sens = o.sensible.split("/")[0]
    q = o.que_es
    if en:
        return f"""# What was decided

Fictional case: {o.nombre[1]}. {C} coordinates and {N} looks after the systems. There is a single account in the cloud, {o.cuenta}. Everything is as on 1 March 2027, when it was last checked in full.

| Bucket | What it holds |
| --- | --- |
| `{pub}` | {q[0][1].capitalize()}. What has been reviewed has the tag `estado` (status) set to `publicado` (published) |
| `{pri}` | In `{sens}/`, {q[1][1]}. In `{o.otra.split('/')[0]}/`, {q[2][1]} |
| `{cop}` | The nightly backup of the whole database |
| `{cop}-viejas` | Backups from earlier years |

## Who can do what

- **D1.** `role/copias` saves and downloads backups in `{cop}`. It doesn't delete, and it does nothing in any other bucket.
- **D2.** `role/{o.agente}`, the agent, only reads what has the tag `estado` set to `publicado` in `{pub}`. It doesn't write, doesn't delete and reads nothing else.
- **D3.** `role/{o.sitio}`, the website, reads the same as the agent, and nothing else.
- **D4.** `role/publicador` saves files in `{pub}`. It doesn't delete, and it does nothing in any other bucket.
- **D5.** `{celia}` administers `{pri}` and nothing else. `{nahuel}` reads, saves and deletes files in every bucket, except what is in `{pri}/{sens}/`, which they don't touch, and what D6 forbids.
- **D6.** Nobody deletes anything in `{pri}`, `{cop}` or `{cop}-viejas`.
- **D7.** Nobody from outside reads any file. The general block is on, and it is a second barrier: each bucket has to be closed by its own rules, even if someone turns the block off.
- **D8.** Policies are written with what our evaluator can read: `Effect`, `Principal`, `Action`, `Resource` and `Condition` with `StringEquals`, `StringLike` or `StringNotEquals`. What can't be evaluated isn't accepted as good: it is rewritten.

## Credentials

- **D9.** Each credential is received only by whoever appears here, and it lasts what it says here. People sign in with a second factor. There are no others.

| Identity | Who receives it | How long it lasts |
| --- | --- | --- |
| `{celia}` | {C} | {o.minutos_persona} minutes |
| `{nahuel}` | {N} | {o.minutos_persona} minutes |
| `user/emergencia` | {C}, only if nobody else can get in. With a second factor | It doesn't expire, on purpose |
| `role/{o.sitio}` | Its container | 60 minutes |
| `role/{o.agente}` | Its container | 60 minutes |
| `role/copias` | Its container | 60 minutes |
| `role/publicador` | A GitHub Actions job | 60 minutes |
| `role/mantenimiento` | `{nahuel}` | 60 minutes |

- **D10.** `role/mantenimiento` is used to change the buckets' rules and the general block. Only `{nahuel}` takes it. It doesn't read files.
- **D11.** `role/publicador` is received only by the workflow `publicar` of the repository `{o.org}/{o.repo}`, when it runs on the `main` branch. Whose repository it is gets decided by the numeric identifiers: `{o.org_id}` for the organization and `{o.repo_id}` for the repository.

## The site's container

- **D12.** It runs with the account `{o.cuenta_sitio}`. It mounts only `{o.srv}/publicado`, at `/datos`, read-only. It uses the network `{o.red}`. It isn't privileged, adds no capability, drops them all and uses `no-new-privileges`. Its file system is read-only, with 64 MB in `/tmp`. It has a cap of {o.memoria} MB of memory ({o.memoria * 1024 * 1024} bytes) and {o.procesos} processes.

## The log

- **D13.** It is on. Besides the configuration changes, it records the reads of `{pri}` and `{cop}`. It is kept in `cuenta-registros`, another account, which {C} administers and {N} can't enter.

## Changes

- **D14.** Something different from this is fine only if it has a request in `pedidos-de-cambio.md` that is approved, still valid and says exactly that, and if the change doesn't break any other decision. Then it stays, and its row in `decidido.json` is updated.
"""
    return f"""# Lo que se decidió

Caso ficticio: {o.nombre[0]}. {C} coordina y {N} se ocupa de los sistemas. Hay una sola cuenta en la nube, la {o.cuenta}. Todo está como el 1 de marzo de 2027, cuando se comprobó entero por última vez.

| Depósito | Qué guarda |
| --- | --- |
| `{pub}` | {q[0][0].capitalize()}. Lo revisado tiene la etiqueta `estado` en `publicado` |
| `{pri}` | En `{sens}/`, {q[1][0]}. En `{o.otra.split('/')[0]}/`, {q[2][0]} |
| `{cop}` | La copia nocturna de toda la base |
| `{cop}-viejas` | Copias de años anteriores |

## Quién puede qué

- **D1.** `role/copias` guarda y baja copias en `{cop}`. No borra, y no hace nada en otro depósito.
- **D2.** `role/{o.agente}`, el agente, lee solo lo que tiene la etiqueta `estado` en `publicado` en `{pub}`. No escribe, no borra y no lee nada más.
- **D3.** `role/{o.sitio}`, el sitio, lee lo mismo que el agente, y nada más.
- **D4.** `role/publicador` guarda archivos en `{pub}`. No borra, y no hace nada en otro depósito.
- **D5.** `{celia}` administra `{pri}` y nada más. `{nahuel}` lee, guarda y borra archivos en todos los depósitos, salvo lo de `{pri}/{sens}/`, que no toca, y lo que prohíbe D6.
- **D6.** Nadie borra nada en `{pri}`, `{cop}` ni `{cop}-viejas`.
- **D7.** Nadie de afuera lee ningún archivo. El bloqueo general está prendido, y es una segunda barrera: cada depósito tiene que estar cerrado por sus propias reglas, aunque alguien apague el bloqueo.
- **D8.** Las políticas se escriben con lo que nuestro evaluador sabe leer: `Effect`, `Principal`, `Action`, `Resource` y `Condition` con `StringEquals`, `StringLike` o `StringNotEquals`. Lo que no se puede evaluar no se da por bueno: se reescribe.

## Credenciales

- **D9.** Cada credencial la recibe solo quien figura acá, y dura lo que dice acá. Las personas entran con segundo factor. No hay otras.

| Identidad | Quién la recibe | Cuánto dura |
| --- | --- | --- |
| `{celia}` | {C} | {o.minutos_persona} minutos |
| `{nahuel}` | {N} | {o.minutos_persona} minutos |
| `user/emergencia` | {C}, solo si nadie más puede entrar. Con segundo factor | No vence, a propósito |
| `role/{o.sitio}` | Su contenedor | 60 minutos |
| `role/{o.agente}` | Su contenedor | 60 minutos |
| `role/copias` | Su contenedor | 60 minutos |
| `role/publicador` | Un trabajo de GitHub Actions | 60 minutos |
| `role/mantenimiento` | `{nahuel}` | 60 minutos |

- **D10.** `role/mantenimiento` sirve para cambiar las reglas de los depósitos y el bloqueo general. Lo toma solo `{nahuel}`. No lee archivos.
- **D11.** `role/publicador` lo recibe solo el workflow `publicar` del repositorio `{o.org}/{o.repo}`, cuando corre en la rama `main`. De quién es el repositorio se decide por los identificadores numéricos: `{o.org_id}` el de la organización y `{o.repo_id}` el del repositorio.

## El contenedor del sitio

- **D12.** Corre con la cuenta `{o.cuenta_sitio}`. Monta solo `{o.srv}/publicado`, en `/datos`, para leer. Usa la red `{o.red}`. No es privilegiado, no suma ninguna capability, las suelta todas y usa `no-new-privileges`. Su sistema de archivos es de solo lectura, con 64 MB en `/tmp`. Tiene un tope de {o.memoria} MB de memoria ({o.memoria * 1024 * 1024} bytes) y de {o.procesos} procesos.

## El registro

- **D13.** Está encendido. Además de los cambios de configuración, anota las lecturas de `{pri}` y de `{cop}`. Se guarda en `cuenta-registros`, otra cuenta, que administra {C} y donde {N} no puede entrar.

## Los cambios

- **D14.** Algo distinto de esto está bien solo si tiene en `pedidos-de-cambio.md` un pedido aprobado, vigente y que diga exactamente eso, y si el cambio no rompe otra decisión. En ese caso se queda, y se actualiza su fila en `decidido.json`.
"""


def armar(org, numero, lengua):
    """Todo lo que hay en la carpeta de un caso, y lo que explica la respuesta."""
    o, en = ORGANIZACIONES[org], int(lengua == "en")
    elegidos, azar = elegir(o, numero)
    nube = aplicar(o, elegidos)
    nube["eventos.json"], de_cada = eventos(o, elegidos, azar)
    texto_libro, numeros = libro(o, elegidos, azar, en)
    return SimpleNamespace(o=o, elegidos=elegidos, azar=azar, nube=nube, decidido=decidido(o), decisiones=decisiones(o, en), libro=texto_libro, eventos=de_cada, numeros=numeros)
