"""correr.py CARPETA IDIOMA: arma antes/ y despues/ de cada caso y los corre."""
import re, subprocess, sys, pathlib, shutil
raiz, idioma = pathlib.Path(sys.argv[1]), sys.argv[2]
casos = sys.argv[3:]
N = {"es": dict(a="pases", a2="vales", b="lotes", b2="viajes", pr="pruebas", mas="pruebas-mas", arr="arreglo", exp="expuesta", rep="repetir", med="medir"),
     "en": dict(a="passes", a2="vouchers", b="lots", b2="trips", pr="tests", mas="tests-more", arr="fix", exp="exposed", rep="repeat", med="measure")}[idioma]
def funciones(t):
    return {m.group(1): m.group(0) for m in re.finditer(r"^def (\w+)\(.*?(?=^\S|\Z)", t, re.S | re.M)}
def corregir(caso, prog, arr):
    if caso in ("a", "a2", "b"):
        for nombre, cuerpo in funciones(arr.split("\n# ")[0] + "\n").items():
            viejo = funciones(prog)[nombre]
            prog = prog.replace(viejo, cuerpo.rstrip() + "\n\n\n")
    if caso == "b":
        extra = arr.split("\n# ")[1].split("\n", 1)[1]
        ancla = re.search(r"\n    \w+ = json\.loads\(", prog).start() + 1
        prog = prog[:ancla] + extra + prog[ancla:]
    if caso == "b2":
        pre, uno, dos = arr.split("\n# ")
        uno, dos = uno.split("\n", 1)[1].strip("\n"), dos.split("\n", 1)[1].strip("\n")
        prog = prog.replace("\n\n\ndef ", "\n\n\n" + pre.split("\n\n\n", 1)[1].strip() + "\n\n\ndef ", 1).replace("import json\n", "import hashlib\nimport json\n", 1)
        prog = re.sub(r'\n    \w+ = json\.dumps\(\{.*', lambda m: "\n" + uno, prog, count=1)
        ancla = re.search(r"\n    \w+ = \[\]\n", prog).start() + 1
        prog = prog[:ancla] + dos + "\n" + prog[ancla:]
    return prog
for caso in casos:
    d = raiz / caso
    lee = lambda k: (d / (N[k] + ".py")).read_text()
    prog = lee(caso)
    for etapa in ("antes", "despues"):
        o = raiz / "corrida" / caso / etapa
        shutil.rmtree(o, ignore_errors=True); o.mkdir(parents=True)
        (o / (N[caso] + ".py")).write_text(prog if etapa == "antes" else corregir(caso, prog, lee("arr")))
        (o / "p.py").write_text(lee("pr") + "\n" + lee("mas"))
        corre = ["p.py"]
        for k in ("exp", "rep", "med"):
            if (d / (N[k] + ".py")).exists():
                shutil.copy(d / (N[k] + ".py"), o); corre.append(N[k] + ".py")
        for f in corre:
            print(f"=== {idioma} {caso} {etapa} {f}", flush=True)
            r = subprocess.run([sys.executable, "-B", f], cwd=o, capture_output=True, text=True)
            print(r.stdout + r.stderr[-600:], flush=True)
