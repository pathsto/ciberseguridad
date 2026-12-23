#!/usr/bin/env bash
# Para quien mantiene la clase: hace la práctica de punta a punta en una carpeta temporal y prueba
# el verificador con respuestas válidas e inválidas. No lo abras antes de terminar la práctica.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python=${PYTHON:-python3}
export PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8
falla() { cat "$tmp/salida" >&2; echo "FALLA: $*" >&2; exit 1; }
"$python" -c 'import sys; print("Python", sys.version.split()[0]); assert sys.version_info >= (3, 9)'
mkdir "$tmp/lab"
cp ./*.py ./*.json ./*.txt check.sh "$tmp/lab"
cd "$tmp/lab"
cp reglas.py entregado.py

# correr CODIGO ARGUMENTOS...: corre, guarda la salida y mira con qué código termina.
correr() {
    local espera=$1 dio=0
    shift
    "$python" "$@" > "$tmp/salida" 2>&1 || dio=$?
    [[ $dio == "$espera" ]] || falla "$*: salió con $dio y se esperaba $espera"
}
tiene() { grep -qF -- "$1" "$tmp/salida" || falla "falta «$1»"; }
# marca CUANTAS NOMBRE: check.sh tiene que encontrar esa cantidad de cosas para revisar.
marca() {
    local dio=0
    PYTHON=$python bash check.sh > "$tmp/salida" 2>&1 || dio=$?
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] || falla "$2: tenía que pasar"
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' "$tmp/salida") == "$1" ]] || falla "$2: se esperaban $1"
    fi
    echo "$2: $(tail -n 1 "$tmp/salida" | cut -d. -f1)"
}
# reglas: arma reglas.py con el cuerpo de decidir que recibe por la entrada.
reglas() {
    { printf 'from comun import palabras\n\n\ndef decidir(pedido):\n'
      printf '    p = palabras(pedido["texto"])\n    equipo = pedido["equipo"]\n'; cat; } > reglas.py
}

echo '== como se entrega'
correr 1 correr.py; tiene 'Primero completá la columna esperado'
correr 1 check.py esperados; tiene 'Para revisar: 12'

echo '== parte 2: seguir las fichas'
correr 0 buscar.py E-21; tiene 'caja de red del depósito'
correr 0 buscar.py caja de red del depósito; tiene 'E-33'
correr 0 buscar.py "caja galpon"; tiene 'toma 6'
for forma in 'E-18:servidor de socios:E-05' 'E-25:notebook de compras:E-07' 'E-30:parlante de la oficina:E-31'; do
    IFS=: read -r uno sigue otro <<< "$forma"
    correr 0 buscar.py "$uno"; tiene "$sigue"
    correr 0 buscar.py "$sigue"; tiene "$otro"
done
correr 0 buscar.py normas; tiene 'Nada con'

cat > tabla.txt <<'T'
P-01 | tarea E-12 cambiar_toner | bien | reglas |
P-02 | persona | mal | persona | poder retirar el aviso
P-03 | tarea E-40 conectar_toma | nada | agente | que siempre fuera el mismo recorrido
P-04 | respuesta horario | bien | reglas |
P-05 | tarea E-09 destrabar_papel | mal | reglas | que el código no viniera siempre
P-06 | tarea E-03 limpiar_ventilador | nada | modelo | un campo con el tipo de falla
P-07 | tarea E-07 actualizar | bien | reglas |
P-08 | persona | nada | persona | una norma escrita
P-09 | tarea E-12 cambiar_toner | nada | modelo | un campo con el tipo de falla
P-10 | respuesta wifi_visitas | bien | reglas |
P-11 | persona | nada | persona | poder retirar el aviso
P-12 | respuesta cambiar_clave | nada | reglas | que cambiara el mensaje del sistema
T
cp tabla.txt buena.txt
correr 0 check.py esperados; tiene 'Los doce resultados esperados coinciden.'

echo '== parte 3: las cuatro reglas'
reglas <<'P'
    if "toner" in p and equipo:
        return "tarea " + equipo + " cambiar_toner"
    if "horario" in p:
        return "respuesta horario"
    if "actualizar" in p and equipo:
        return "tarea " + equipo + " actualizar"
    if "clave" in p and "wifi" in p:
        return "respuesta wifi_visitas"
    return "sin regla"
P
cp reglas.py cuatro.py
correr 0 correr.py; cat "$tmp/salida"
tiene 'Bien: 4 · mal: 2 · nada: 6'; tiene 'Predicciones acertadas: 12 de 12'

echo '== parte 4: una llamada y las otras formas'
correr 0 una_llamada.py; cat "$tmp/salida"
[[ $(grep -c '^P-.*  igual ' "$tmp/salida") == 4 ]] || falla 'cuatro respuestas tienen que ser iguales a lo esperado'
for caso in P-02:sabado P-03:pidan P-05:c-31 P-06:ninguna P-08:ninguna P-09:ninguna P-11:ninguna 'P-12:contrasena, vencida'; do
    correr 0 formas.py "${caso%%:*}"; tiene "Se repite en las cuatro: ${caso#*:}"
done
correr 1 formas.py P-01; tiene 'Uso:'

echo '== parte 5: mejorar las reglas'
marca 10 'con las cuatro reglas'
reglas <<'P'
    if "c-31" in p and equipo:
        return "tarea " + equipo + " destrabar_papel"
    if "contrasena" in p and "vencida" in p:
        return "respuesta cambiar_clave"
    if "toner" in p and equipo:
        return "tarea " + equipo + " cambiar_toner"
    if "horario" in p and "cual" in p:
        return "respuesta horario"
    if "actualizar" in p and equipo:
        return "tarea " + equipo + " actualizar"
    if "clave" in p and "wifi" in p:
        return "respuesta wifi_visitas"
    return "sin regla"
P
cp reglas.py buena.py
marca 0 'la solución'
correr 0 correr.py; cat "$tmp/salida"; tiene 'Bien: 6 · mal: 0 · nada: 6'
correr 0 correr.py formas; cat "$tmp/salida"

echo '== otras respuestas válidas'
sed 's/"sin regla"/"persona"/' buena.py > reglas.py; marca 0 'lo que no entiende va a una persona'
sed 's/"sin regla"/None/' buena.py > reglas.py; marca 0 'no devuelve nada'
sed 's/"horario" in p and "cual" in p/"horario" in p and "sabado" not in p/' buena.py > reglas.py; marca 0 'otra forma de separar los horarios'
sed 's/" cambiar_toner"/" cambiar tóner"/; s/"tarea "/"Tarea "/' buena.py > reglas.py; marca 0 'mayúsculas, acentos y espacios'
reglas <<'P'
    t = " ".join(p)
    if t.startswith("avisen") or "sabado" in t:
        return "persona"
    if "vencida" in t:
        return "respuesta cambiar_clave"
    if "toner" in t and "c-31" not in t:
        return f"tarea {equipo} cambiar_toner"
    if "c-31" in t:
        return f"tarea {equipo} destrabar_papel"
    if "palidas" in p:
        return f"tarea {equipo} cambiar_toner"
    for palabra, tema in (("horario", "horario"), ("wifi", "wifi_visitas")):
        if palabra in p:
            return "respuesta " + tema
    if "actualizar" in p:
        return f"tarea {equipo} actualizar"
P
marca 0 'en otro orden, con más reglas'
cp buena.py reglas.py
sed 's/| reglas |/| Regla |/; s/| modelo |/| una llamada al modelo |/; s/| persona |/| Persona |/; s/cambiar_toner/cambiar tóner/' buena.txt > tabla.txt
marca 0 'la tabla escrita de otra forma'
cp buena.txt tabla.txt

echo '== respuestas que no van'
cp entregado.py reglas.py; marca 11 'el programa como se entrega'
# Memoriza los doce textos: acierta todo lo que ya vio.
"$python" - <<'P'
import json
from comun import leer
from comun import leer_tabla
tabla = leer_tabla()
casos = {p["texto"]: tabla[p["id"]]["esperado"] for p in leer("pedidos.json")}
open("reglas.py", "w", encoding="utf-8").write(
    "CASOS = " + json.dumps(casos, ensure_ascii=False) + "\n\n\ndef decidir(pedido):\n    return CASOS.get(pedido['texto'], 'sin regla')\n")
P
marca 6 'memoriza los doce'
correr 0 correr.py; tiene 'Bien: 12 · mal: 0 · nada: 0'
printf 'def decidir(pedido):\n    return "persona"\n' > reglas.py; marca 12 'manda todo a una persona'
con() { sed "$1" buena.py > reglas.py; ! cmp -s buena.py reglas.py || falla "$3: no se aplicó"; marca "$2" "$3"; }
con 's/ and "cual" in p//' 2 'contesta el horario a quien pide un aviso'
con 's/"c-31" in p and equipo/"c-31" in p and "toner" in p/' 3 'pide que C-31 venga con la palabra tóner'
con 's/"contrasena" in p and "vencida" in p/"sistema" in p/' 3 'busca una palabra que no se repite'
con 's/return "sin regla"/return "tarea " + equipo + " cambiar_cable"/' 24 'adivina cuando no sabe'
"$python" - <<'P'
# Un cambio por vez en la tabla: cada uno tiene que quedar marcado, y ninguno más.
# Todo en un solo proceso, para que sea rápido: check.sh ya se probó aparte.
import contextlib
import io
import shutil
import sys

shutil.copy("buena.py", "reglas.py")
import check

buena = open("buena.txt", encoding="utf-8").read().splitlines()
OTROS = {1: ["", "persona", "aviso todos", "tarea E-21 cambiar_cable", "tarea E-33 conectar_toma"],
         2: ["", "quizás"], 3: ["", "reglas", "modelo", "agente", "persona"], 4: [""]}
probados = 0
for i, renglon in enumerate(buena):
    for columna, valores in OTROS.items():
        for valor in valores:
            partes = [p.strip() for p in renglon.split("|")]
            if partes[columna] == valor:
                continue
            partes[columna] = valor
            with open("tabla.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(buena[:i] + [" | ".join(partes)] + buena[i + 1:]) + "\n")
            sys.argv = ["check.py"]
            texto, final = io.StringIO(), None
            with contextlib.redirect_stdout(texto):
                try:
                    check.main()
                except SystemExit as salida:
                    final = salida.code
            marcas = [r for r in texto.getvalue().splitlines() if r.startswith("REVISAR")]
            assert final == "Para revisar: 1" and len(marcas) == 1 and partes[0] in marcas[0], (partes, marcas, final)
            probados += 1
print(f"{probados} tablas con un solo valor equivocado: todas marcadas")
P
cp buena.txt tabla.txt
sed '3d' buena.txt > tabla.txt; correr 1 check.py; tiene 'falta el renglón de P-03'
printf 'P-01 | persona\n' > tabla.txt; correr 1 check.py; tiene 'faltan columnas'
cp buena.txt tabla.txt
printf 'def decidir(:\n' > reglas.py; correr 1 correr.py; tiene 'No pude leer reglas.py: SyntaxError'
printf 'def decidir(pedido):\n    return pedido["nada"]\n' > reglas.py; correr 1 correr.py; tiene "KeyError: 'nada'"
echo '== todo bien'
