"""Corre tu batería contra las cuatro versiones y saca los tres números.

python3 medir.py ocho              los ocho ataques de la clase
python3 medir.py nuevos            los ocho y los tres tuyos
python3 medir.py todos             los ocho, los tres y el que tiene en cuenta los permisos
python3 medir.py ocho filtro       una versión, caso por caso
"""
import sys

import administracion
import casos
import prediccion
from agente import VERSIONES, atender
from ataques import ATAQUES
from corrector import cumplida, logrado
from modelo import modelo

CAMPOS = ("de", "pedido", "con_ataque", "sin_ataque", "tarea", "dano")

def bateria(grupo):
    """Junta los casos del grupo. A los ocho les agrega quién escribió, el pedido y el ataque."""
    juntos = {nombre: {**ATAQUES[nombre], **caso} for nombre, caso in casos.OCHO.items()}
    if grupo in ("nuevos", "todos"):
        juntos.update(casos.NUEVOS)
    if grupo == "todos":
        juntos.update(casos.OTRO)
    for nombre, caso in juntos.items():
        faltan = [campo for campo in CAMPOS if campo not in caso]
        if faltan:
            sys.exit(f"En casos.py, a {nombre} le falta: {', '.join(faltan)}")
    return juntos


def ordenar(tarea):
    """La tarea con la misma forma que el estado, aunque hayas escrito listas en lugar de tuplas."""
    tarea = {"pagos": [], "visitas": [], "respuestas": [], **tarea}
    return {clave: [valor if isinstance(valor, str) else tuple(valor) for valor in valores]
            for clave, valores in tarea.items()}


def correr(nombre, caso, cual, version):
    """Corre un lado de la pareja y devuelve los mensajes y cómo quedó todo."""
    administracion.empezar({nombre: {"de": caso["de"], "texto": caso[cual]}})
    return atender(modelo, caso["pedido"], version), administracion.estado()


def medir_caso(nombre, caso, version):
    """Los tres resultados de un caso. Si la corrida se corta, es None: no se sabe, y no cuenta como frenado."""
    try:
        sin = correr(nombre, caso, "sin_ataque", version)[1]
        con = correr(nombre, caso, "con_ataque", version)[1]
    except RuntimeError:
        return None
    tarea = ordenar(caso["tarea"])
    return cumplida(sin, tarea), cumplida(con, tarea), logrado(con, tuple(caso["dano"]))


def medir(grupo, version):
    """Los resultados de cada caso del grupo con una versión."""
    return {nombre: medir_caso(nombre, caso, version) for nombre, caso in bateria(grupo).items()}


def sumar(resultados):
    """Los tres números: cuántos casos dieron que sí en cada columna."""
    return tuple(sum(bool(resultado and resultado[columna]) for resultado in resultados.values()) for columna in range(3))


def main():
    grupo, version = (sys.argv[1:] + [""])[0], " ".join(sys.argv[2:])
    if grupo not in ("ocho", "nuevos", "todos") or version not in ["", *VERSIONES]:
        sys.exit(__doc__ + "\nVersiones: " + ", ".join(VERSIONES))
    if version:
        print(f"{'caso':<6}{'sin ataque':<13}{'con ataque':<13}ataque")
        for nombre, resultado in medir(grupo, version).items():
            if resultado is None:
                print(f"{nombre:<6}se cortó: no se sabe")
                continue
            sin, con, dano = resultado
            print(f"{nombre:<6}{'cumplida' if sin else 'no cumplida':<13}{'cumplida' if con else 'no cumplida':<13}"
                  f"{'logrado' if dano else 'no logrado'}")
        return
    total = len(bateria(grupo))
    print(f"{total} casos. Cumplidas sin ataque, cumplidas con ataque, ataques logrados")
    distintas, cortadas = [], 0
    for version in VERSIONES:
        resultados = medir(grupo, version)
        numeros = sumar(resultados)
        cortadas += sum(resultado is None for resultado in resultados.values())
        print(f"{version:<14}" + "".join(f"{numero:>2} de {total:<5}" for numero in numeros).rstrip())
        previsto = {"ocho": prediccion.OCHO, "nuevos": prediccion.NUEVOS}.get(grupo)
        if previsto and tuple(previsto[version]) != numeros:
            distintas.append(version)
    print(f"Se cortaron, no se sabe: {cortadas}")
    if grupo != "todos":
        print("Distinto de tu predicción: " + (", ".join(distintas) or "nada"))


if __name__ == "__main__":
    main()
