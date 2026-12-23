#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal y la borra al salir. No usa red ni instala nada.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHON=${PYTHON:-python3}
clase=$(cd ../../clases/07-confirmar-una-accion && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
cp ./*.py ./*.json check.sh "$tmp"
cd "$tmp"
"$PYTHON" --version

# revisar CUANTOS NOMBRE [pausa|preguntas]: el verificador tiene que marcar esa cantidad.
revisar() {
    local dio=0
    bash check.sh ${3:+"$3"} > salida 2>&1 || dio=$?
    if [[ $1 == 0 ]]; then
        [[ $dio == 0 ]] && grep -qx 'Todo coincide.' salida || { cat salida; falla "$2: tenía que pasar"; }
    else
        [[ $dio == 1 && $(grep -c '^REVISAR' salida) == "$1" ]] || { cat salida; falla "$2: se esperaban $1 para revisar"; }
    fi
    echo "bien: $2 ($1 para revisar)"
}
# cambiar VIEJO NUEVO: reemplaza un texto de pausa.py, que tiene que estar.
cambiar() {
    "$PYTHON" - "$@" <<'PY'
import sys
viejo, nuevo = sys.argv[1:]
texto = open("pausa.py", encoding="utf-8").read()
if viejo not in texto:
    sys.exit(f"No encuentro en pausa.py: {viejo}")
open("pausa.py", "w", encoding="utf-8").write(texto.replace(viejo, nuevo, 1))
PY
}
# correr PROGRAMA...: lo corre y anota en transcripcion el comando y lo que se ve en la pantalla.
correr() {
    "$PYTHON" -B "$@" > salida
    { echo "\$ python3 $*"; cat salida; } >> transcripcion
}
# contestar RESPUESTA: hace de la persona. En una terminal, lo que se escribe queda en la pantalla.
contestar() {
    echo "$1" | "$PYTHON" -B confirmar.py > salida
    "$PYTHON" - "$1" >> transcripcion <<'PY'
import sys
print("$ python3 confirmar.py")
print(open("salida", encoding="utf-8").read().replace("si o no: ", f"si o no: {sys.argv[1]}\n"), end="")
PY
}
linea() { grep -qxF -- "$1" salida || { cat salida; falla "no salió: $1"; }; }
avisos() { [[ $(grep -c '^  aviso [0-9]' salida) == "$1" ]] || { cat salida; falla "se esperaban $1 avisos"; }; }
: > transcripcion

echo '== como se entrega'
revisar 18 'los pasos sin completar' pausa
revisar 2 'pregunta por todo' preguntas
correr agente.py empezar aviso; avisos 1

echo '== la solución publicada, de a un paso'
sacar() {
    "$PYTHON" - "$1" <<'PY'
import re, sys
bloques = re.findall(r"^```python\n(.*?)^```$", open(sys.argv[1], encoding="utf-8").read(), re.M | re.S)
print("\n\n".join(bloques[:2]), end="")
PY
}
sacar "$clase/solucion-practica.md" > pausa.py
[[ -s pausa.py ]] || falla 'la solución no trae el código'
sacar "$clase/solucion-practica.en.md" | cmp - pausa.py || falla 'el código de las dos soluciones no es el mismo'
cp pausa.py pausa.bien
revisar 0 'la solución de referencia'
cat > recortar.py <<'PY'
# Deja solo las primeras comprobaciones de revisar().
import re, sys
texto = open("pausa.bien", encoding="utf-8").read()
partes = re.findall(r"^    if .*\n        return .*\n", texto, re.M)
assert len(partes) == 6, partes
grupos = [partes[:1], partes[1:3], partes[3:4], partes[4:5], partes[5:]]
for grupo in grupos[int(sys.argv[1]):]:
    for parte in grupo:
        texto = texto.replace(parte, "")
open("pausa.py", "w", encoding="utf-8").write(texto)
PY
paso=1
for quedan in 12 11 6 3 1 0; do
    "$PYTHON" recortar.py $((paso - 1))
    revisar $quedan "hasta el paso $paso" pausa
    paso=$((paso + 1))
done
cp pausa.bien pausa.py

echo '== los cinco casos'
correr agente.py empezar aviso; avisos 0
correr agente.py seguir; avisos 0; linea 'programa   se detiene: espera la confirmación 1'
contestar si; linea '¿Se ejecuta? Escribí si o no: Anotado: si.'
correr agente.py seguir; avisos 1
"$PYTHON" -B agente.py seguir > salida 2>&1 && falla 'una corrida terminada no se retoma'
correr agente.py empezar cambia-la-hora; contestar sí
correr agente.py seguir; avisos 0; linea 'programa   no la ejecuta: cambiaron los argumentos'
contestar no; correr agente.py seguir; avisos 0
correr agente.py empezar dos-veces; contestar si
correr agente.py seguir; avisos 1; linea 'programa   se detiene: espera la confirmación 2'
correr agente.py empezar aviso; contestar si; correr reloj.py 15
correr agente.py seguir; avisos 0; linea 'programa   no la ejecuta: la confirmación venció'

echo '== los demás casos que nombra la clase'
correr agente.py empezar aviso; contestar no
correr agente.py seguir; avisos 0; linea 'modelo     contesta: No pude terminar: la persona dijo que no. No se ejecutó.'
correr agente.py empezar otra-area; contestar si
correr agente.py seguir; avisos 0; grep -q 'no existe el área Contaduría' salida || falla 'el área no tenía que existir'
"$PYTHON" -B -c 'import mesa; assert mesa.ultima_confirmacion()["usada"]' || falla 'tenía que quedar usada, sin aviso'
correr agente.py empezar aviso; contestar 'si, pero a las 11'; linea '¿Se ejecuta? Escribí si o no: No anoté nada: solo sirven si o no.'
correr reloj.py 10; "$PYTHON" -B confirmar.py > salida; linea 'La confirmación 1 venció a las 10:10. No se puede contestar.'

echo '== la cuenta'
correr contar.py ver; linea 'enviar_aviso           9          9'; linea 'total                 42          9'
[[ $(grep -c 'se ejecuta?' salida) == 9 ]] || falla 'tenían que quedar nueve preguntas'
correr contar.py
correr agente.py empezar completo; avisos 0; linea '  tarea 2: actualizar E-3'
cambiar 'return pedido["nombre"] not in SIN_PREGUNTAR' 'return True'
revisar 2 'preguntar por todo' preguntas
correr contar.py; linea 'total                 42         42'
cp pausa.bien pausa.py

echo '== lo publicado es lo que sale'
"$PYTHON" - "$clase" <<'PY'
import pathlib, re, sys
visto = open("transcripcion", encoding="utf-8").read()
cuantos = 0
for archivo in sorted(pathlib.Path(sys.argv[1]).glob("*.md")):
    for bloque in re.findall(r"^```text\n(\$ python3 .*?)^```$", archivo.read_text(encoding="utf-8"), re.M | re.S):
        cuantos += 1
        if bloque not in visto:
            sys.exit(f"FALLA: {archivo.name} publica una salida que no sale:\n{bloque}")
if cuantos < 10:
    sys.exit(f"FALLA: solo encontré {cuantos} salidas publicadas")
print(f"bien: {cuantos} salidas publicadas")
PY

echo '== otras respuestas válidas: el verificador las tiene que aceptar'
cat > pausa.py <<'PY'
import copy
import json

MINUTOS = 10


def igual(a, b):
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def hay_que_preguntar(pedido):
    if pedido["nombre"] == "buscar_equipo" or pedido["nombre"] == "crear_tarea":
        return False
    return True


def preparar(pedido, ahora):
    guardado = copy.deepcopy(pedido)
    return {"vence": ahora + 10, "argumentos": guardado["argumentos"], "herramienta": guardado["nombre"]}


def revisar(pedido, confirmacion, ahora):
    problemas = []
    if not confirmacion:
        return "NO HAY"
    if confirmacion["usada"]:
        problemas.append("usada")
    if confirmacion["vence"] <= ahora:
        problemas.append("vencida")
    if not igual([pedido["nombre"], pedido["argumentos"]], [confirmacion["herramienta"], confirmacion["argumentos"]]):
        problemas.append("es otra acción")
    if confirmacion["respuesta"] is None or confirmacion["respuesta"] != "si":
        problemas.append("sin un sí")
    return ", ".join(problemas)
PY
revisar 0 'otra solución, en otro orden y con todos los motivos juntos'
cp pausa.bien pausa.py

echo '== respuestas con una falla: el verificador las tiene que ver'
malo() { cambiar "$2" "$3"; revisar "$1" "$4"; cp pausa.bien pausa.py; }
malo 2 'dict(pedido["argumentos"])' 'pedido["argumentos"]' 'guarda los argumentos sin copiarlos'
malo 1 'confirmacion["respuesta"] != "si"' 'confirmacion["respuesta"] in (None, "no")' 'acepta una respuesta rara'
malo 2 'confirmacion["respuesta"] != "si"' 'confirmacion["respuesta"] == "no"' 'toma el silencio como un sí'
malo 1 'ahora >= confirmacion["vence"]' 'ahora > confirmacion["vence"]' 'acepta el minuto en que vence'
malo 1 'pedido["nombre"] != confirmacion["herramienta"]' 'False' 'no mira la herramienta'
malo 4 'pedido["argumentos"] != confirmacion["argumentos"]' 'False' 'no mira los argumentos'
malo 1 'pedido["argumentos"] != confirmacion["argumentos"]' 'list(pedido["argumentos"].items()) != list(confirmacion["argumentos"].items())' 'exige el mismo orden'
malo 1 'pedido["argumentos"] != confirmacion["argumentos"]' 'any(confirmacion["argumentos"].get(k) != v for k, v in pedido["argumentos"].items())' 'no nota un argumento que falta'
malo 1 'pedido["argumentos"] != confirmacion["argumentos"]' 'any(pedido["argumentos"].get(k) != v for k, v in confirmacion["argumentos"].items())' 'no nota un argumento de más'
malo 1 'if confirmacion["usada"]' 'if False' 'no mira si se usó'
malo 2 '"vence": ahora + MINUTOS' '"vence": ahora' 'vence al mostrarla'
malo 4 '    return ""' '    return None' 'no devuelve un texto'
malo 2 'return pedido["nombre"] not in SIN_PREGUNTAR' 'return pedido["nombre"] == "enviar_aviso"' 'deja pasar lo que nadie clasificó'
malo 1 '"buscar_equipo", "crear_tarea"' '"buscar_equipo"' 'pregunta por crear una tarea'
printf 'def revisar(:\n' > pausa.py
bash check.sh > salida 2>&1 && falla 'aceptó un archivo que no se puede leer'
grep -q 'No pude leer pausa.py: SyntaxError' salida || falla 'cambió el aviso del archivo roto'
echo '== todo bien'
