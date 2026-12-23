"""Calcula qué se alcanza en una red escrita en un archivo. No abre conexiones ni mira tu red.

  python3 alcance.py recorrer RED EQUIPO          qué se alcanza desde un equipo, y por dónde
  python3 alcance.py tareas RED [TAREAS]          qué tareas andan y si las copias quedan fuera
  python3 alcance.py preparar                     arma trabajo/ con una ronda nueva y tu plan
  python3 alcance.py comprobar [ronda | plan]     revisa lo que escribiste en trabajo/

Un equipo alcanza a otro si están en la misma zona o si una regla lo permite.
"""
import random
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
TRABAJO = AQUI / "trabajo"
NOMBRE = r"[a-z0-9_-]+"


class Falla(Exception):
    pass


def lineas(ruta):
    """Devuelve (número, texto) de cada línea con contenido, sin comentarios."""
    try:
        texto = Path(ruta).read_text(encoding="utf-8-sig")
    except OSError as error:
        raise Falla(f"No pude leer {ruta}: {error.strerror}")
    except UnicodeDecodeError:
        raise Falla(f"No pude leer {ruta}: guardalo como texto en UTF-8")
    for numero, linea in enumerate(texto.splitlines(), 1):
        linea = linea.split("#")[0].strip().lower().replace("→", "->")
        if linea:
            yield numero, linea


def nombres(texto, donde):
    lista = [n for n in re.split(r"[,\s]+", texto.strip()) if n]
    for nombre in lista:
        if not re.fullmatch(NOMBRE, nombre):
            raise Falla(f"{donde}: no entiendo el nombre «{nombre}». Van en minúsculas y sin acentos")
    if not lista:
        raise Falla(f"{donde}: falta un nombre")
    return lista


def conexion(texto, donde):
    """ORIGEN -> DESTINO PUERTO. El puerto es un número o «todo»."""
    partes = re.fullmatch(r"(.+?)\s*->\s*(.+?)\s+(?:tcp\s+)?(\d+|todo)", texto)
    if not partes:
        raise Falla(f"{donde}: no entiendo la línea. La forma es ORIGEN -> DESTINO PUERTO")
    puerto = partes[3]
    if puerto != "todo":
        puerto = int(puerto)
        if not 1 <= puerto <= 65535:
            raise Falla(f"{donde}: el puerto va de 1 a 65535")
    return nombres(partes[1], donde), nombres(partes[2], donde), puerto


class Red:
    def __init__(self, ruta):
        self.zonas = {}
        self.zona_de = {}
        self.reglas = []  # (orígenes, destinos, puerto, número de línea)
        self.nombre = Path(ruta).name
        pendientes = []
        for numero, linea in lineas(ruta):
            donde = f"{self.nombre}, línea {numero}"
            if linea.startswith("zona "):
                partes = re.fullmatch(rf"zona\s+({NOMBRE})\s*:\s*(.*)", linea)
                if not partes:
                    raise Falla(f"{donde}: no entiendo la zona. La forma es zona NOMBRE: EQUIPO, EQUIPO")
                if partes[1] in self.zonas:
                    raise Falla(f"{donde}: la zona {partes[1]} ya está más arriba")
                # Una zona vacía no molesta: no tiene a nadie adentro.
                self.zonas[partes[1]] = nombres(partes[2], donde) if partes[2] else []
                for equipo in self.zonas[partes[1]]:
                    if equipo in self.zona_de:
                        raise Falla(f"{donde}: {equipo} ya está en una zona. Va en una sola")
                    self.zona_de[equipo] = partes[1]
            elif linea.startswith("permite "):
                pendientes.append((numero, donde, conexion(linea[8:].strip(), donde)))
            else:
                raise Falla(f"{donde}: cada línea empieza con «zona» o con «permite»")
        for numero, donde, (origen, destino, puerto) in pendientes:
            self.reglas.append((self.abrir(origen, donde), self.abrir(destino, donde), puerto, numero))

    def abrir(self, lista, donde):
        """Cambia cada nombre de zona por sus equipos."""
        equipos = []
        for nombre in lista:
            if nombre in self.zona_de:
                if nombre in self.zonas and self.zonas[nombre] != [nombre]:
                    raise Falla(f"{donde}: {nombre} es un equipo y también una zona con otros equipos. Cambiá el nombre de la zona")
                equipos.append(nombre)
            elif nombre in self.zonas:
                equipos += self.zonas[nombre]
            else:
                raise Falla(f"{donde}: {nombre} no es un equipo ni una zona de este archivo")
        return equipos

    def motivo(self, a, b, puerto=None):
        """Por qué a puede abrir una conexión con b. Sin puerto, alcanza con cualquiera."""
        if a == b:
            return None
        if self.zona_de[a] == self.zona_de[b]:
            return "misma zona"
        for origen, destino, permitido, numero in self.reglas:
            if a in origen and b in destino and (puerto is None or permitido in ("todo", puerto)):
                return f"regla de la línea {numero}"
        return None

    def recorrer(self, desde):
        """Por cada equipo alcanzado, todos los caminos más cortos."""
        caminos = {desde: [[desde]]}
        frente = [desde]
        while frente:
            nuevos = {}
            for a in frente:
                for b in self.zona_de:
                    if b not in caminos and self.motivo(a, b):
                        nuevos.setdefault(b, []).extend(c + [b] for c in caminos[a])
            caminos.update(nuevos)
            frente = list(nuevos)
        del caminos[desde]
        return caminos

    def sin_efecto(self):
        """Reglas que solo hablan de equipos de una misma zona: el router no ve ese tráfico."""
        return [numero for origen, destino, _, numero in self.reglas
                if origen and destino and all(self.zona_de[a] == self.zona_de[b] for a in origen for b in destino)]


class Tareas:
    def __init__(self, ruta):
        self.equipos, self.lista = [], []
        self.desde = self.proteger = None
        for numero, linea in lineas(ruta):
            donde = f"{Path(ruta).name}, línea {numero}"
            linea, _, texto = (p.strip() for p in linea.partition("|"))
            clave, _, resto = linea.partition(" ")
            if clave == "equipos":
                self.equipos = nombres(resto, donde)
            elif clave in ("desde", "proteger"):
                setattr(self, clave, resto.strip())
            elif clave == "copia":
                equipo, puerto = resto.split()
                self.lista.append(("copia", equipo, None, int(puerto), texto))
            else:
                origen, destino, puerto = conexion(linea, donde)
                self.lista.append(("conexion", origen[0], destino[0], puerto, texto))
        if not (self.equipos and self.desde and self.proteger):
            raise Falla(f"{Path(ruta).name} no es un archivo de tareas")

    def anda(self, red, tarea):
        tipo, a, b, puerto, _ = tarea
        if tipo == "conexion":
            return bool(red.motivo(a, b, puerto))
        return bool(red.motivo(a, self.proteger, puerto) or red.motivo(self.proteger, a, puerto))

    def nombre(self, tarea):
        tipo, a, b, puerto, texto = tarea
        que = f"{a} -> {b} {puerto}" if tipo == "conexion" else f"copia de {a}, puerto {puerto}, en cualquiera de los dos sentidos"
        return f"{que} ({texto})"

    def minimo(self):
        """Lo que se alcanza aunque no haya nada de más: solo las conexiones necesarias."""
        alcanzados, frente = [], [self.desde]
        while frente:
            a = frente.pop(0)
            for tipo, origen, destino, _, _ in self.lista:
                if tipo == "conexion" and origen == a and destino not in alcanzados + [self.desde]:
                    alcanzados.append(destino)
                    frente.append(destino)
        return alcanzados


def mostrar_alcance(red, desde):
    caminos = red.recorrer(desde)
    print(f"Desde {desde} se alcanzan {len(caminos)} de los otros {len(red.zona_de) - 1} equipos, con {sum(map(bool, red.zonas.values()))} zonas")
    for equipo, lista in caminos.items():
        if len(lista[0]) == 2:
            print(f"  {equipo:<10} directo: {red.motivo(desde, equipo)}")
        else:
            print(f"  {equipo:<10} pasando por otro: " + "; ".join(" -> ".join(c) for c in lista))
    fuera = [e for e in red.zona_de if e != desde and e not in caminos]
    print("  No se alcanzan: " + (", ".join(fuera) or "ninguno"))
    for numero in red.sin_efecto():
        print(f"  Aviso: la regla de la línea {numero} no decide nada. Origen y destino están en la misma zona")
    return caminos


def revisar_tareas(red, tareas):
    sobran = [e for e in red.zona_de if e not in tareas.equipos]
    faltan = [e for e in tareas.equipos if e not in red.zona_de]
    if sobran:
        raise Falla(f"{red.nombre}: no están en el inventario: {', '.join(sobran)}")
    if faltan:
        raise Falla(f"{red.nombre}: no están en ninguna zona: {', '.join(faltan)}")
    bien = True
    for tarea in tareas.lista:
        anda = tareas.anda(red, tarea)
        bien &= anda
        print(("bien     " if anda else "REVISAR  ") + tareas.nombre(tarea))
    caminos = mostrar_alcance(red, tareas.desde)
    if tareas.proteger in caminos:
        bien = False
        for camino in caminos[tareas.proteger]:
            print(f"REVISAR  {tareas.proteger} se alcanza: " + " -> ".join(camino))
    else:
        print(f"bien     {tareas.proteger} no se alcanza desde {tareas.desde}, ni directo ni pasando por otros")
    minimo = tareas.minimo()
    print(f"Con estas tareas no se puede bajar de {len(minimo)}: {', '.join(minimo)}")
    return bien


# ---- La ronda al azar ----

EQUIPOS = ["agente", "boleteria", "deposito", "taller", "tablero", "sonido", "luces", "reservas"]


def sortear():
    """Una red al azar con los casos que conviene practicar."""
    while True:
        otros = EQUIPOS[1:]
        random.shuffle(otros)
        cortes = [["agente"] + otros[:1], otros[1:3], otros[3:5], otros[5:]]
        renglones = [f"zona z{i}: {', '.join(random.sample(z, len(z)))}" for i, z in enumerate(cortes, 1)]
        for _ in range(4):
            a, b = random.sample(EQUIPOS, 2)
            renglones.append(f"permite {a} -> {b} {random.choice([22, 443, 445, 8080])}")
        texto = "\n".join(renglones) + "\n"
        yield texto


def buena(red):
    caminos = red.recorrer("agente")
    largos = [len(c[0]) - 1 for c in caminos.values()]
    vuelve = any("agente" in destino for _, destino, _, _ in red.reglas)
    reglas = {(tuple(o), tuple(d)) for o, d, _, _ in red.reglas}
    return (2 <= largos.count(1) <= 3 and max(largos) >= 3 and 1 <= len(caminos) <= 6
            and vuelve and len(reglas) == 4 and len(red.sin_efecto()) <= 1)


def preparar():
    if TRABAJO.exists():
        raise Falla("Ya hay una carpeta trabajo/ con tus respuestas. Para empezar de nuevo, cambiale el nombre")
    TRABAJO.mkdir()
    ronda = TRABAJO / "ronda.txt"
    for texto in sortear():
        ronda.write_text("# Una red al azar. El puerto no cambia la cuenta.\n" + texto, encoding="utf-8")
        if buena(Red(ronda)):
            break
    renglones = ["# Desde agente: directo, indirecto (pasando por otro) o no."]
    renglones += [f"{equipo}: " for equipo in sorted(EQUIPOS[1:])]
    (TRABAJO / "respuestas.txt").write_text("\n".join(renglones) + "\n", encoding="utf-8")
    (TRABAJO / "plan.txt").write_text((AQUI / "plantilla.txt").read_text(encoding="utf-8"), encoding="utf-8")
    print("Listo: trabajo/ronda.txt, trabajo/respuestas.txt y trabajo/plan.txt")


def comprobar_ronda():
    red = Red(TRABAJO / "ronda.txt")
    caminos = red.recorrer("agente")
    dadas = {}
    for numero, linea in lineas(TRABAJO / "respuestas.txt"):
        equipo, _, respuesta = (p.strip() for p in linea.partition(":"))
        if equipo not in red.zona_de or equipo == "agente":
            raise Falla(f"respuestas.txt, línea {numero}: {equipo} no es un equipo para contestar")
        dadas[equipo] = respuesta
    bien = 0
    for equipo in sorted(e for e in red.zona_de if e != "agente"):
        correcta = "no" if equipo not in caminos else "directo" if len(caminos[equipo][0]) == 2 else "indirecto"
        if dadas.get(equipo) == correcta:
            bien += 1
        elif not dadas.get(equipo):
            print(f"REVISAR  {equipo}: sin contestar")
        elif dadas[equipo] not in ("directo", "indirecto", "no"):
            print(f"REVISAR  {equipo}: «{dadas[equipo]}» no es directo, indirecto ni no")
        else:
            print(f"REVISAR  {equipo}: no es «{dadas[equipo]}»")
    print(f"Ronda: {bien} de {len(red.zona_de) - 1}")
    return bien == len(red.zona_de) - 1


def comprobar_plan():
    print("Plan:")
    return revisar_tareas(Red(TRABAJO / "plan.txt"), Tareas(AQUI / "tareas.txt"))


def main(args):
    if len(args) == 3 and args[0] == "recorrer":
        red = Red(args[1])
        if args[2] not in red.zona_de:
            raise Falla(f"{args[2]} no es un equipo de {red.nombre}")
        mostrar_alcance(red, args[2])
        return True
    if len(args) in (2, 3) and args[0] == "tareas":
        return revisar_tareas(Red(args[1]), Tareas(args[2] if len(args) == 3 else AQUI / "tareas.txt"))
    if args == ["preparar"]:
        preparar()
        return True
    if args and args[0] == "comprobar" and args[1:] in ([], ["ronda"], ["plan"]):
        if not TRABAJO.exists():
            raise Falla("Falta la carpeta trabajo/. Corré primero: python3 alcance.py preparar")
        bien = True
        if args[1:] != ["plan"]:
            bien = comprobar_ronda()
        if args[1:] != ["ronda"]:
            bien = comprobar_plan() and bien
        print("Todo bien" if bien else "Quedan casos para revisar")
        return bien
    print(__doc__.strip())
    return not args


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        sys.exit(0 if main(sys.argv[1:]) else 1)
    except Falla as falla:
        print(falla, file=sys.stderr)
        sys.exit(2)
