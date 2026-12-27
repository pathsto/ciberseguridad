#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica en una carpeta temporal y prueba el verificador con tablas válidas e
# inválidas. No lo abras antes de terminar la práctica: tiene las respuestas.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 PYTHONUTF8=1
"$python" -c 'import sys; print("Python", sys.version.split()[0]); assert sys.version_info >= (3, 9)'
cp ./*.py ./*.json ./*.txt check.sh "$tmp"
cd "$tmp"

falla() { cat salida >&2; echo "FALLA: $*" >&2; exit 1; }
# correr CODIGO ARGUMENTOS...: corre check.sh, guarda la salida y mira con qué código termina.
correr() {
    local espera=$1 dio=0
    shift
    PYTHON=$python bash check.sh "$@" > salida 2>&1 || dio=$?
    [[ $dio == "$espera" ]] || falla "$*: salió con $dio y se esperaba $espera"
}
tiene() { grep -qF -- "$1" salida || falla "falta «$1»"; }

echo '== como se entrega'
correr 1; tiene 'Primero fijá el umbral'
sed 's/^umbral:/umbral: 50/' tabla.txt > t && mv t tabla.txt
correr 1 datos; tiene 'Para revisar: 96'
correr 1; tiene 'faltan datos'

echo '== la solución, con umbral 50'
"$python" - <<'P'
CAMPOS = "regla deshace nota hacer comprobar lee dato recorrido decisión con vuelta cómo".split()
FILAS = """
T-01|no|sí|la persona nombrada|20|2|sí|sí|depende|hace|agente|comprobar = 10|que el papel no trajera firma
T-02|sí|sí|la empresa que aloja el sitio|15|2|no|sí|fijo|regla|-|regla = no|que la fecha viniera en una carta
T-03|no|sí|quien sigue|25|10|sí|no|fijo|propone|llamada|comprobar = 13|que las notas fueran más largas
T-04|no|no|la contadora|30|5|no|no|fijo|persona|-|deshace = sí|que hubiera otra copia
T-05|no|sí|la persona bloqueada|15|4|no|no|depende|propone|agente|deshace = no|que se perdiera lo que estaba haciendo
T-06|no|sí|Damián|30|5|sí|no|depende|propone|agente|recorrido = fijo|que siempre se leyera lo mismo
T-07|sí|sí|las jefas de sector|20|3|no|sí|fijo|regla|-|regla = no|que el motivo viniera en prosa
T-08|no|sí|quien instala|8|1|sí|sí|fijo|hace|llamada|dato = no|que hubiera que mirar tres páginas
T-09|no|sí|el técnico|45|45|sí|no|fijo|persona|-|comprobar = 10|que cada cable tuviera una etiqueta
T-10|no|sí|nadie|120|5|sí|sí|fijo|persona|-|nota = Elsa|que Elsa pusiera claves de prueba
T-11|no|no|los huéspedes|40|5|no|no|fijo|persona|-|deshace = sí|que hubiera un rato para frenarlo
T-12|no|sí|el sector|20|12|no|no|fijo|persona|-|comprobar = 5|que el sector contestara por escrito
"""
with open("buena.txt", "w", encoding="utf-8") as f:
    f.write("umbral: 50\n")
    for fila in FILAS.strip().splitlines():
        clave, *valores = fila.split("|")
        f.write(f"\n{clave}\n" + "".join(f"  {c}: {v}\n" for c, v in zip(CAMPOS, valores)))
P
cp buena.txt tabla.txt
correr 0 datos; tiene 'Los datos coinciden con las fichas.'
correr 0; cat salida
correr 0 subir T-01; cat salida; tiene '   10 min    50 %  persona'
correr 0 subir t-03; tiene '   13 min    52 %  persona'
correr 1 subir T-09; tiene 'Elegí una que un modelo haga o proponga'
correr 1 subir T-13; tiene 'Uso:'

echo '== otras tablas válidas, y un cambio por vez'
"$python" - <<'P'
import contextlib
import io
import math
import sys

import revisar
from comun import DATOS, leer_tabla, leer_valor
from decidir import decidir

buena = open("buena.txt", encoding="utf-8").read()


def bloque(texto, clave, cambios):
    """Cambia renglones de una tarea; un campo que no está se agrega al final."""
    salida, adentro, puestos = [], False, set()
    for r in texto.splitlines() + [""]:
        if adentro and not r.strip():
            salida += [f"  {c}: {v}" for c, v in cambios.items() if c not in puestos]
            adentro = False
        if r.startswith("T-"):
            adentro = r.startswith(clave)
        campo = r.split(":")[0].strip()
        if adentro and campo in cambios:
            r = f"  {campo}: {cambios[campo]}"
            puestos.add(campo)
        salida.append(r)
    return "\n".join(salida) + "\n"


def correr(texto, *argumentos):
    with open("tabla.txt", "w", encoding="utf-8") as f:
        f.write(texto)
    dicho, final = io.StringIO(), None
    with contextlib.redirect_stdout(dicho):
        try:
            revisar.main(list(argumentos))
        except SystemExit as salida:
            final = salida.code
    return final, dicho.getvalue()


def pasa(texto, nombre):
    final, dicho = correr(texto)
    assert final is None, (nombre, final, dicho)
    print("pasa:", nombre)


def marca(texto, clave, nombre):
    final, dicho = correr(texto)
    marcas = [r for r in dicho.splitlines() if r.startswith("REVISAR")]
    assert final and marcas and all(clave in m for m in marcas), (nombre, final, dicho)


# Dos umbrales más, con las decisiones que cambian.
t70 = bloque(buena.replace("umbral: 50", "umbral: 70 %"), "T-12", {"decisión": "propone", "con": "llamada", "vuelta": "comprobar = 14"})
t70 = bloque(t70, "T-01", {"vuelta": "comprobar = 14"})
pasa(bloque(t70, "T-03", {"vuelta": "comprobar = 18"}), "umbral 70")
t30 = bloque(buena.replace("umbral: 50", "umbral: 30"), "T-03", {"decisión": "persona", "con": "-", "vuelta": "comprobar = 5"})
pasa(t30, "umbral 30")

# Con cualquier umbral de la consigna, quien copia bien los datos y sigue el orden pasa, y subir los minutos cambia la decisión.
_, tabla = leer_tabla("buena.txt")
for umbral in range(20, 101):
    texto = buena.replace("umbral: 50", f"umbral: {umbral}")
    for clave, textos in tabla.items():
        datos = {c: leer_valor(c, textos[c]) for c in DATOS}
        decision, con, _ = decidir(datos, umbral)
        cambios = {"decisión": decision, "con": con}
        if decision in ("hace", "propone"):
            limite = math.ceil(umbral * datos["hacer"] / 100)
            assert decidir({**datos, "comprobar": limite}, umbral)[0] == "persona"
            assert decidir({**datos, "comprobar": limite - 1}, umbral)[0] == decision or limite - 1 < datos["comprobar"]
            cambios["vuelta"] = f"comprobar = {limite}"
        elif clave in ("T-01", "T-03", "T-05", "T-06", "T-08", "T-09", "T-12"):
            cambios["vuelta"] = "comprobar = 1"
        texto = bloque(texto, clave, cambios)
    final, dicho = correr(texto)
    assert final is None, (umbral, final, dicho)
print("pasa: los 81 umbrales, de 20 a 100")

ingles = buena
for es, en in ((": no\n", ": no\n"), (": sí\n", ": Yes\n"), (": nadie\n", ": Nobody\n"), (": fijo\n", ": fixed\n"), (": depende\n", ": depends\n"),
               (": hace\n", ": does\n"), (": propone\n", ": proposes\n"), (": persona\n", ": a person\n"), (": regla\n", ": rule\n"),
               (": llamada\n", ": call\n"), (": agente\n", ": agent\n"), ("deshace = sí", "deshace = yes"), ("recorrido = fijo", "recorrido = fixed")):
    ingles = ingles.replace(es, en)
pasa(ingles, "en inglés")
largo = bloque(buena, "T-01", {"regla": "No, hay que buscar", "hacer": "20 minutos", "decisión": "El modelo la hace.", "con": "un agente", "vuelta": "`comprobar` = 12 min"})
largo = bloque(largo, "T-03", {"decisión": "el modelo propone", "con": "Una llamada al modelo"})
pasa(bloque(largo, "T-10", {"nota": "Nadie: lo que falta no se ve", "decisión": "Una persona"}), "las mismas respuestas, más largas")
pasa(bloque(buena, "T-02", {"lee": "sí", "dato": "no", "recorrido": "depende"}), "datos que no deciden, contestados de otra manera")
for nadie in ("No hay nadie", "No lo notaría nadie", "there is no one", "There’s nobody"):
    pasa(bloque(buena, "T-10", {"nota": nadie}), f"nota: {nadie}")
for clave, decision in (("T-01", "propone"), ("T-01", "persona"), ("T-05", "persona"), ("T-02", "persona")):
    con = "agente" if decision == "propone" else "-"
    pasa(bloque(buena, clave, {"decisión": decision, "con": con, "me aparto": "recién empezamos"}), f"más prudente, con motivo: {clave}, {decision}")
    marca(bloque(buena, clave, {"decisión": decision, "con": con}), clave, "sin motivo")

# Lo que no va: cada cambio tiene que quedar marcado, y solo en su tarea.
probados = 0
for clave, textos in tabla.items():
    casos = [{"decisión": d, "con": c, "me aparto": "me gusta más"} for d in ("regla", "persona", "hace", "propone") for c in ("-", "llamada", "agente")]
    recorrido, decision = textos["recorrido"], textos["decision"]
    con = "agente" if recorrido == "depende" else "llamada"
    vale = {"regla": {("regla", "-"), ("persona", "-")}, "persona": {("persona", "-")}, "propone": {("propone", con), ("persona", "-")},
            "hace": {("hace", con), ("propone", con), ("persona", "-")}}[decision]
    for caso in casos:
        final, dicho = correr(bloque(buena, clave, caso))
        assert (final is None) == ((caso["decisión"], caso["con"]) in vale), (clave, caso, dicho)
        probados += 1
    otros = [{"hacer": "21"}, {"comprobar": "0"}, {"comprobar": "19"}, {"nota": ""}, {"decisión": "quizás"}, {"cómo": ""}, {"vuelta": ""},
             {"vuelta": "comprobar"}, {"vuelta": "umbral = 90"}, {"vuelta": f"hacer = {textos['hacer']}"},
             {"regla": "no" if textos["regla"] == "sí" else "sí"}, {"deshace": "no" if textos["deshace"] == "sí" else "sí"},
             {"nota": "alguien" if textos["nota"] == "nadie" else "nadie"}]
    for cambio in otros:
        marca(bloque(buena, clave, cambio), clave, (clave, cambio))
        probados += 1
print(f"{probados} cambios de a uno: marcados los que no van")
assert "falta T-12" in correr(buena[:buena.index("T-12")])[0]
assert "Primero fijá" in correr(buena.replace("umbral: 50", "umbral: 0,5"))[0]
P
echo '== todo bien'
