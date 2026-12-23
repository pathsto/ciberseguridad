"""Para quien mantiene la clase: arma mirar.py y decidido.json resueltos con lo que publica la solución
(tramos/seguridad-sistemas/clases/15-volver-a-comprobar/solucion-practica.md), así la solución se prueba tal cual.
No lo abras antes de terminar.
"""
import json
import pathlib
import re

AQUI = pathlib.Path(__file__).resolve().parent
SOLUCION = AQUI.parents[1] / "clases/15-volver-a-comprobar/solucion-practica.md"


def funciones(texto):
    return dict(re.findall(r"^def (\w+)\(e\):\n((?:[ \t].*\n|\n(?=[ \t]|\n))+)", texto, re.M))


def armar(destino, texto=None):
    texto = texto or SOLUCION.read_text(encoding="utf-8")
    codigo = next(b for b in re.findall(r"```python\n(.*?)```", texto, re.S) if "def claves(e):" in b)
    filas = next(json.loads(b) for b in re.findall(r"```json\n(.*?)```", texto, re.S))
    mirar = (AQUI / "mirar.py").read_text(encoding="utf-8")
    nuevas = funciones(codigo)
    assert set(nuevas) == {"claves", "servicios", "tareas", "registros"}, set(nuevas)
    for nombre, cuerpo in nuevas.items():
        viejo = funciones(mirar)[nombre]
        mirar = mirar.replace(f"def {nombre}(e):\n{viejo}", f"def {nombre}(e):\n{cuerpo.rstrip()}\n\n\n")
    decidido = json.loads((AQUI / "decidido.json").read_text(encoding="utf-8"))
    for area, valores in filas.items():
        decidido[area].update(valores)
    destino = pathlib.Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    (destino / "mirar.py").write_text(mirar, encoding="utf-8")
    (destino / "decidido.json").write_text(json.dumps(decidido, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    import sys
    armar(sys.argv[1])
