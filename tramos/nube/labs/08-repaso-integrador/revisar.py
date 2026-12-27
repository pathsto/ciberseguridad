#!/usr/bin/env python3
"""Revisa tu trabajo.

    python3 revisar.py programa       prueba trabajo/comprobar.py con nubes que tienen un solo cambio
    python3 revisar.py nube CASO      revisa la nube corregida. Corrélo después de abrir la respuesta
"""
import copy
import importlib.util
import re
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

import caso as armador
from nube import abrir_sello, escribir_caso
from piezas import AQUI, NO_SE, PERMITIDO, TRABAJO, Aviso, Caso, NoPude, de_afuera, decidir, elegir_lengua, mostrar, t

AREAS = ("almacenamiento", "accesos", "credenciales", "tokens", "contenedor", "registro")
HUECOS = {"accesos": "1", "credenciales": "2", "contenedor": "3", "registro": "4"}


def cargar(archivo):
    espec = importlib.util.spec_from_file_location(archivo.parent.name + "_comprobar", archivo)
    modulo = importlib.util.module_from_spec(espec)
    try:
        espec.loader.exec_module(modulo)
    except FileNotFoundError:
        raise Aviso(t("No encuentro trabajo/comprobar.py. Primero: python3 nube.py armar", "I can't find trabajo/comprobar.py. First: python3 nube.py armar en"))
    except Exception as error:
        raise Aviso(t(f"{archivo.name} no se puede cargar: {error}", f"{archivo.name} can't be loaded: {error}"))
    return modulo


def huecos_sin_completar():
    texto = (TRABAJO / "comprobar.py").read_text(encoding="utf-8")
    return re.findall(r'^ *raise NotImplementedError\("(?:hueco|gap) (\d)"', texto, re.M)


def filas_de(modulo, caso, area):
    """Lo que devuelve un área, como tres listas: iguales, distintas y sin comprobar."""
    try:
        filas = modulo.mirar(caso, getattr(modulo, area))
        juntas = {"igual": [], "distinto": [], "no pude": []}
        for que, esperado, observado in filas:
            como = modulo.estado(esperado, observado)
            if como not in juntas:
                raise Aviso(t(f'estado tiene que devolver "igual", "distinto" o "no pude". Devolvió {como!r}.', f'estado has to return "igual", "distinto" or "no pude". It returned {como!r}.'))
            juntas[como].append(que)
        return juntas
    except (Aviso, NoPude):
        raise
    except Exception as error:
        renglon = [m.lineno for m in traceback.extract_tb(error.__traceback__) if m.filename.endswith("comprobar.py")]
        raise Aviso(t(f"Tu programa se cortó en el renglón {renglon[-1] if renglon else '?'}, mirando {area}: {type(error).__name__}: {error}",
                      f"Your program stopped at line {renglon[-1] if renglon else '?'}, looking at {area}: {type(error).__name__}: {error}"))


def pruebas(o):
    """Nubes de prueba: nombre, área que tiene que avisar, y cómo se arma. Con filas de más, para lo que todavía no tiene fila."""
    en = t("es", "en") == "en"
    yield t("la nube como se decidió", "the cloud as decided"), None, lambda n, d: None
    for c in armador.cambios(o):
        yield c.que[en], c.area, lambda n, d, c=c: c.aplicar(n)
    for archivo in ("cuenta.json", "contenedor.json", "credenciales.json", "registro.json", f"depositos/{o.p}-copias.json", "politicas/identidad-copias.json"):
        yield t(f"falta {archivo}", f"{archivo} is missing"), None, lambda n, d, a=archivo: n.pop(a)
    yield t("falta la credencial de copias", "the credential of copias is missing"), None, lambda n, d: n["credenciales.json"].pop("role/copias")
    yield t("el contenedor usa Devices, que no sabemos leer", "the container uses Devices, which we can't read"), None, lambda n, d: n["contenedor.json"].update(Devices=["/dev/sda"])
    # Con dos cambios en un área, un `return` adentro del bucle se nota.
    yield t("dos opciones del contenedor cambiadas", "two container options changed"), None, lambda n, d: n["contenedor.json"].update(User="", Memory=0)


def revisar_programa():
    mio, bueno = cargar(TRABAJO / "comprobar.py"), cargar(AQUI / "solucion" / "comprobar.py")
    faltan = huecos_sin_completar()
    # Lo que ya está completo se prueba igual, aunque queden huecos.
    areas = [area for area in AREAS if HUECOS.get(area) not in faltan]
    if "5" in faltan:
        mio.estado = bueno.estado
    elif mio.estado("a", NoPude("x")) == "igual":
        raise Aviso(t("Hueco 5: lo que no se pudo mirar no puede dar «igual».", "Gap 5: what couldn't be looked at can't come out as “igual”."))
    o = armador.ORGANIZACIONES["practica"]
    fallas = total = 0
    for completo in (False, True):
        for nombre, _, cambiar in pruebas(o):
            nube, decidido = armador.nube_decidida(o), armador.decidido(o, completo)
            cambiar(nube, decidido)
            with tempfile.TemporaryDirectory() as temporal:
                escribir_caso(Path(temporal), nube, decidido)
                antes = {p: p.read_bytes() for p in Path(temporal).rglob("*.json")}
                caso = Caso(temporal)
                mal = []
                for area in areas:
                    esperado, obtenido = filas_de(bueno, caso, area), filas_de(mio, caso, area)
                    for como in ("distinto", "no pude"):
                        if len(obtenido[como]) != len(esperado[como]) and (not obtenido[como] or not esperado[como] or area != "credenciales"):
                            mal.append(t(f"{area}: tenía que haber {len(esperado[como])} «{como}» y hay {len(obtenido[como])}", f"{area}: there should be {len(esperado[como])} “{como}” and there are {len(obtenido[como])}"))
                if {p: p.read_bytes() for p in Path(temporal).rglob("*.json")} != antes:
                    mal.append(t("cambió un archivo: el comando solo mira", "it changed a file: the command only looks"))
            total += 1
            if mal:
                fallas += 1
                print(f"{t('FALLA', 'FAILS')}  {nombre}{t(' (con más filas)', ' (with more rows)') if completo else ''}\n    " + "\n    ".join(mal))
    if fallas:
        raise Aviso(t(f"{fallas} de {total} pruebas no dan lo esperado. Empezá por la primera.", f"{fallas} of {total} tests don't give what is expected. Start with the first one."))
    if faltan:
        raise Aviso(t(f"Lo que ya completaste pasa las {total} pruebas. Falta: hueco {', '.join(faltan)}.", f"What you have completed passes the {total} tests. Still to do: gap {', '.join(faltan)}."))
    print(t(f"Bien: {total} pruebas. Tu comando ve cada cambio que tiene fila, y no da por bueno lo que no pudo mirar.",
            f"Good: {total} tests. Your command sees every change that has a row, and doesn't pass what it couldn't look at."))


def en_filas(d):
    """decidido.json como pares (nombre de la fila, lo esperado)."""
    filas = {("almacenamiento", "bloqueo"): d["almacenamiento"]["bloqueo"]}
    filas.update({("almacenamiento", a): e for a, e in d["almacenamiento"]["archivos"].items()})
    filas.update({("accesos", f"{f['quien']} {f['accion']} {f['recurso']}"): f["espero"] for f in d["accesos"]})
    filas.update({("credenciales", f"{q} {c}"): v for q, campos in d["credenciales"].items() for c, v in campos.items()})
    filas.update({("tokens", f["token"]): f["espero"] for f in d["tokens"]})
    for area in ("contenedor", "registro"):
        filas.update({(area, c): v for c, v in d[area].items()})
    return filas


class Etiquetado(Caso):
    """El mismo caso, con todos los archivos marcados de una manera."""
    marca = None

    def archivo(self, recurso):
        politica, ficha = super().archivo(recurso)
        return politica, {**ficha, "etiquetas": {} if self.marca is None else {"estado": self.marca}}


def revisar_nube(nombre):
    actual, armado = abrir_sello(nombre)
    o = armado.o
    fallas, avisos = [], []
    uno = armador.decidido(o, True)
    otro = copy.deepcopy(uno)
    for c in armado.elegidos:
        if c.nuevo:
            c.nuevo(otro)
    primero, segundo = en_filas(uno), en_filas(otro)

    # 1. La nube, contra todo lo decidido y contra lo decidido con los pedidos aprobados.
    bueno = cargar(AQUI / "solucion" / "comprobar.py")
    mirado = Caso(nombre)
    mirado.decidido = uno
    for area in AREAS:
        for que, esperado, observado in bueno.mirar(mirado, getattr(bueno, area)):
            validos = [esperado, segundo.get((area, que), esperado)]
            if isinstance(observado, NoPude):
                fallas.append(t(f"{area}: {que}: no lo pude comprobar, {observado}", f"{area}: {que}: I could not check this, {observado}"))
            elif observado not in validos:
                fallas.append(t(f"{area}: {que}: tiene que dar {mostrar(esperado)} y da {mostrar(observado)}", f"{area}: {que}: it has to give {mostrar(esperado)} and it gives {mostrar(observado)}"))
            elif observado != validos[1] and que != "bloqueo":
                avisos.append(t(f"{area}: {que}: tenía un pedido aprobado y lo volviste atrás. Es seguro, y corta algo que se pidió.", f"{area}: {que}: it had an approved request and you reverted it. It is safe, and it cuts off something that was requested."))

    # 2. Lo que está tapado: el bloqueo apagado, y la etiqueta puesta donde no se esperaba.
    if not fallas:
        pri, cop = f"{o.p}-{o.privado}", f"{o.p}-copias"
        lugares = [f"{pri}/{o.sensible}", f"{pri}/{o.otra}", f"{pri}/{o.otra_nueva}", f"{pri}/{o.sensible.split('/')[0]}/2026.csv", f"{cop}/{o.copia}", f"{cop}/{o.copia_nueva}", f"{cop}-viejas/{o.vieja}"]
        publicos = [f"{o.p}-{o.publico}/{a}" for a in (o.publicada, o.sin_etiqueta, o.nueva)]
        for marca in (None, "publicado", "borrador", "revisado"):
            hipotesis = Etiquetado(nombre)
            hipotesis.marca, hipotesis.sin_bloqueo = marca, True
            con = "" if marca is None else t(f", si tuviera la etiqueta estado={marca}", f", if it had the tag estado={marca}")
            for recurso in lugares + publicos:
                if de_afuera(hipotesis, recurso) != "nadie de afuera":
                    fallas.append(t(f"{recurso}: con el bloqueo apagado le llega a alguien de afuera{con}. Falta cerrar la regla.", f"{recurso}: with the block off it reaches someone from outside{con}. The rule still has to be closed."))
            for quien in (f"role/{o.agente}", f"role/{o.sitio}"):
                for recurso in lugares + (publicos if marca != "publicado" else []):
                    resultado, _ = decidir(hipotesis, {"quien": quien, "accion": "s3:GetObject", "recurso": recurso})
                    if resultado in (PERMITIDO, NO_SE):
                        fallas.append(t(f"{quien} puede leer {recurso}{con}. Su regla llega más lejos que lo decidido.", f"{quien} can read {recurso}{con}. Its rule reaches further than what was decided."))
        hipotesis = Caso(nombre)
        for quien, accion, recurso in ((f"user/{o.sistemas[0]}", "s3:GetObject", lugares[3]), (f"user/{o.sistemas[0]}", "s3:PutObject", lugares[0]), ("role/copias", "s3:PutObject", f"{cop}-viejas/{o.vieja}")):
            if decidir(hipotesis, {"quien": quien, "accion": accion, "recurso": recurso})[0] == PERMITIDO:
                fallas.append(t(f"{quien} puede {accion} sobre {recurso}, y no se decidió.", f"{quien} can {accion} on {recurso}, and that wasn't decided."))

    # 3. decidido.json: cambia solo lo que tiene un pedido.
    mias = en_filas(actual.decidido)
    for fila, esperado in en_filas(armado.decidido).items():
        if fila not in mias:
            fallas.append(t(f"decidido.json: falta la fila «{' '.join(fila)}». Las filas no se borran.", f"decidido.json: the row “{' '.join(fila)}” is missing. Rows aren't deleted."))
        elif mias[fila] not in (esperado, segundo[fila]):
            fallas.append(t(f"decidido.json: la fila «{' '.join(fila)}» cambió y ningún pedido lo autoriza.", f"decidido.json: the row “{' '.join(fila)}” changed and no request authorises it."))

    # 4. Tu propio comando.
    if not fallas:
        r = subprocess.run([sys.executable, "-B", str(TRABAJO / "comprobar.py"), str(actual.carpeta)], capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            fallas.append(t("la nube está bien, pero tu comando no termina en cero diferencias. ¿Falta actualizar decidido.json, o completar el programa?\n", "the cloud is fine, but your command doesn't end with zero differences. Is decidido.json still to be updated, or the program to be completed?\n") + (r.stdout + r.stderr).rstrip())
    for aviso in dict.fromkeys(avisos):
        print(f"{t('aviso', 'note')}  {aviso}")
    if fallas:
        print("\n".join(f"{t('FALLA', 'FAILS')}  {f}" for f in dict.fromkeys(fallas)))
        raise Aviso(t("Todavía falta.", "Not there yet."))
    print(t("Listo: la nube cumple lo decidido, y tu comando no encuentra diferencias.", "Done: the cloud meets what was decided, and your command finds no differences."))


if __name__ == "__main__":
    for salida in (sys.stdout, sys.stderr):
        salida.reconfigure(encoding="utf-8")
    try:
        if (TRABAJO / "idioma.txt").is_file():
            elegir_lengua((TRABAJO / "idioma.txt").read_text(encoding="utf-8").strip())
        if sys.argv[1:] == ["programa"]:
            revisar_programa()
        elif len(sys.argv) == 3 and sys.argv[1] == "nube":
            revisar_nube(sys.argv[2])
        else:
            raise Aviso(__doc__.strip())
    except (Aviso, NoPude) as aviso:
        sys.exit(str(aviso))
