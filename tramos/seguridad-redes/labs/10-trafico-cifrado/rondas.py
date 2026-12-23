"""Arma los registros y las seis afirmaciones de una ronda. Abrilo después de resolverla.

Sale siempre igual para el mismo número. Todo es inventado: nombres en .example y
direcciones de internet de los bloques reservados para documentación.
"""
import csv
import random
from datetime import datetime, timedelta

CAMPOS = {
    "flujos": "id inicio fin origen puerto_origen destino puerto_destino protocolo paquetes bytes",
    "dns": "id hora cliente nombre tipo resultado respuestas",
    "tls": "id hora origen puerto_origen destino puerto_destino version server_name ech established subject",
    "proxy": "id hora_fin cliente cuenta metodo pedido resultado bytes_subida bytes_bajada",
    "equipo": "id hora equipo programa cuenta evento detalle",
}
LETRAS = {"flujos": "F", "dns": "D", "tls": "T", "proxy": "X", "equipo": "E"}
EQUIPOS = ("afinador", "deposito", "vidriera", "barniz", "embalaje", "recepcion")
PERSONAS = ("Delia", "Ramiro", "Nélida", "Fausto")
SITIOS = ("fuelles.example", "botoneras.example", "envios.example", "catalogo.example", "lenguetas.example")
PORTADAS = ("portada.example", "entrada.example")
ARCHIVOS = ("lista-precios.ods", "fotos-fuelle.zip", "clientes-2026.csv", "manual-teclas.pdf", "facturas-10.zip")
RUTAS = ("/precios", "/cuenta", "/ofertas")
PROXY = "10.12.2.20"


def hora(momento):
    return momento.strftime("%Y-%m-%dT%H:%M:%S.") + f"{momento.microsecond // 1000:03d}Z"


def armar(numero):
    """Devuelve (tablas, afirmaciones, equipos). Cada afirmación: textos, categoría, líneas que sirven y líneas de su conexión."""
    azar = random.Random(numero)
    while True:
        ronda = _intentar(azar)
        if len({a["categoria"] for a in ronda[1]}) == 3:
            return ronda


def _intentar(azar):
    tablas = {nombre: [] for nombre in CAMPOS}

    def anotar(tabla, *valores):
        fila = f"{LETRAS[tabla]}{101 + len(tablas[tabla])}"
        tablas[tabla].append(dict(zip(CAMPOS[tabla].split(), (fila, *map(str, valores)))))
        propias.append(fila)
        return fila

    tipos = ["nombre", "ech", "proxy"]
    azar.shuffle(tipos)
    con_registro = [True, False, azar.random() < 0.5]
    azar.shuffle(con_registro)
    equipos, sitios = azar.sample(EQUIPOS, 3), azar.sample(SITIOS, 3)
    archivos = azar.sample(ARCHIVOS, 3)
    ultimos = azar.sample(range(40, 90), 3)
    momento = datetime(2026, 11, 18, 17, azar.randrange(5, 15), azar.randrange(60), azar.randrange(1000) * 1000)
    afirmaciones = []
    for i, tipo in enumerate(tipos):
        propias = []
        equipo, sitio, archivo, registro = equipos[i], sitios[i], archivos[i], con_registro[i]
        dir_equipo = f"10.12.1.{ultimos[i]}"
        servidor = ("192.0.2.", "198.51.100.", "203.0.113.")[i] + str(azar.randrange(20, 200))
        peso = azar.randrange(1_500_000, 6_000_000)
        dura = timedelta(milliseconds=azar.randrange(15_000, 60_000))
        ms = lambda n: timedelta(milliseconds=n)
        fin = momento + dura
        # El archivo, un poco más por TLS y por los pedidos, y 52 bytes de cabeceras en cada paquete.
        subida = int(peso * 1.0014) + azar.randrange(3000, 6000)
        ida, vuelta = subida // 1448 + azar.randrange(5, 30), subida // 2896 + azar.randrange(5, 30)
        bajada = azar.randrange(4000, 7000)

        def par(origen, p_origen, destino, p_destino, corrido):
            a = anotar("flujos", hora(momento + ms(corrido)), hora(fin - ms(corrido)), origen, p_origen, destino,
                       p_destino, "tcp", ida, subida + ida * 52)
            b = anotar("flujos", hora(momento + ms(corrido + 20)), hora(fin - ms(corrido + 2)), destino, p_destino,
                       origen, p_origen, "tcp", vuelta, bajada + vuelta * 52)
            return a, b

        puerto = azar.randrange(40000, 60000)
        if registro:
            detalle = f"archivo={archivo} bytes={peso} destino={sitio}"
            anotar("equipo", hora(momento - ms(90)), equipo, "copiador", "copias", "subida-iniciada", detalle)
        persona, cuenta, directos = azar.choice(PERSONAS), "-", ()
        if tipo == "proxy":
            sube = list(par(dir_equipo, puerto, PROXY, 3128, 0)[:1])
            anotar("dns", hora(momento + ms(40)), PROXY, sitio, "A", "NOERROR", servidor)
            salida = azar.randrange(40000, 60000)
            sube.append(par(PROXY, salida, servidor, 443, 60)[0])
            tls = anotar("tls", hora(momento + ms(110)), PROXY, salida, servidor, 443, "TLSv13", sitio, "no", "si", "")
            if azar.random() < 0.5:
                cuenta = persona.lower().replace("é", "e")
            pedido = anotar("proxy", hora(fin), dir_equipo, cuenta, "CONNECT", f"{sitio}:443", 200, subida, bajada)
            sube.append(pedido)
        else:
            if tipo == "nombre":
                anotar("dns", hora(momento - ms(45)), dir_equipo, sitio, "A", "NOERROR", servidor)
            directos = par(dir_equipo, puerto, servidor, 443, 0)
            sube = [directos[0]]
            portada = azar.choice(PORTADAS)
            visible = sitio if tipo == "nombre" else portada
            tls = anotar("tls", hora(momento + ms(55)), dir_equipo, puerto, servidor, 443, "TLSv13", visible,
                         "no" if tipo == "nombre" else "si", "si", "")
        termino = anotar("equipo", hora(fin - ms(10)), equipo, "copiador", "copias", "subida-terminada",
                         detalle + " respuesta=201") if registro else None

        def afirmar(es, en, categoria, lineas=()):
            afirmaciones.append({"es": es, "en": en, "categoria": categoria, "lineas": list(lineas), "propias": propias})

        # Una sobre lo que se mandó.
        if azar.random() < 0.5:
            afirmar(f"`{equipo}` subió un archivo.", f"`{equipo}` uploaded a file.",
                    "probada" if registro else "compatible", [termino] if registro else sube)
        else:
            afirmar(f"Entre lo que mandó `{equipo}` estaba `{archivo}`.",
                    f"What `{equipo}` sent included `{archivo}`.",
                    "probada" if registro else "sin", [termino] if registro else ())
        # Otra sobre con quién, quién o qué página.
        conecto = (f"`{equipo}` se conectó a `{servidor}`, puerto 443.",
                   f"`{equipo}` connected to `{servidor}`, port 443.", "probada", [*directos, tls])
        ruta = azar.choice(RUTAS)
        pagina = (f"`{equipo}` abrió la página `{ruta}` de `{sitio}`.",
                  f"`{equipo}` opened the page `{ruta}` on `{sitio}`.", "sin")
        if tipo == "nombre":
            afirmar(*azar.choice((conecto, pagina)))
        elif tipo == "ech":
            if registro:  # su propio registro nombra otro destino: no se pregunta por la portada
                afirmar(*conecto)
            else:
                afirmar(f"`{equipo}` usó `{portada}` y ningún otro sitio.",
                        f"`{equipo}` used `{portada}` and no other site.", "compatible", [tls])
        else:
            afirmar(*azar.choice((
                (f"`{equipo}` le pidió al proxy un túnel hacia `{sitio}`, puerto 443.",
                 f"`{equipo}` asked the proxy for a tunnel to `{sitio}`, port 443.", "probada", [pedido]),
                (f"{persona} estaba usando `{equipo}`.", f"{persona} was using `{equipo}`.",
                 "sin" if cuenta == "-" else "compatible", () if cuenta == "-" else [pedido]),
                pagina)))
        momento = fin + timedelta(seconds=azar.randrange(60, 400))
    azar.shuffle(afirmaciones)
    return tablas, afirmaciones, dict(zip(equipos, ultimos))


def guardar(numero, carpeta):
    tablas, afirmaciones, equipos = armar(numero)
    for nombre, filas in tablas.items():
        with open(carpeta / f"{nombre}.csv", "w", encoding="utf-8", newline="") as archivo:
            escritor = csv.DictWriter(archivo, CAMPOS[nombre].split(), lineterminator="\n")
            escritor.writeheader()
            escritor.writerows(filas)
    for lengua, nombre in (("es", "afirmaciones.txt"), ("en", "afirmaciones.en.txt")):
        (carpeta / nombre).write_text("".join(f"R{n}. {a[lengua]}\n" for n, a in enumerate(afirmaciones, 1)), encoding="utf-8")
    (carpeta / "equipos.txt").write_text("".join(f"10.12.1.{n}  {e}\n" for e, n in equipos.items()), encoding="utf-8")
