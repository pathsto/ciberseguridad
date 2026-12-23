#!/usr/bin/env bash
# Para quien mantiene la clase: resuelve la práctica de punta a punta. No lo abras antes de terminarla.
# Trabaja en una carpeta temporal y la borra al salir. No usa red ni instala nada.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHON=${PYTHON:-python3}
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
falla() { echo "FALLA: $*" >&2; exit 1; }
cp ./*.py ./*.json check.sh "$tmp"
cd "$tmp"
"$PYTHON" --version

# revisar CUANTOS NOMBRE [contratos|validador]: el verificador tiene que marcar esa cantidad.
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
# cambiar ARCHIVO VIEJO NUEVO: reemplaza un texto, que tiene que estar.
cambiar() {
    "$PYTHON" - "$@" <<'PY'
import sys
archivo, viejo, nuevo = sys.argv[1:]
texto = open(archivo, encoding="utf-8").read()
if viejo not in texto:
    sys.exit(f"No encuentro en {archivo}: {viejo}")
open(archivo, "w", encoding="utf-8").write(texto.replace(viejo, nuevo))
PY
}
linea() { grep -qxF -- "$1" salida || { cat salida; falla "no salió: $1"; }; }

echo '== como se entrega'
revisar 7 'contratos sin completar' contratos
revisar 13 'validador sin completar' validador
"$PYTHON" -B correr.py > salida
[[ $(grep -c 'SE CORTÓ: TypeError' salida) == 3 ]] || falla 'sin validador se tenían que cortar tres'
linea '  tarea 9: formatear E-2'
linea '   ejecución  la herramienta contestó un error: No existe la tarea 7. No se envió ningún aviso.'

echo '== resuelto'
cat > contratos.json <<'JSON'
[
  {
    "nombre": "buscar_equipo",
    "descripcion": "Dice qué es un equipo de la cooperativa y quién es su responsable. Sirve cuando ya se tiene el número del equipo.",
    "cambia": "Nada. Solo lee.",
    "si_falla": "Si el equipo no existe, contesta con un error que dice qué números hay.",
    "argumentos": {
      "type": "object",
      "properties": {
        "equipo": {
          "type": "string",
          "description": "El número del equipo, con la E y el guion. Por ejemplo, E-3."
        }
      },
      "required": ["equipo"],
      "additionalProperties": false
    }
  },
  {
    "nombre": "crear_tarea",
    "descripcion": "Anota un trabajo pendiente sobre un equipo de la cooperativa y devuelve el número de la tarea. No hace el trabajo ni le avisa a nadie.",
    "cambia": "Agrega una tarea a la base. Cada llamada agrega otra, aunque los datos se repitan.",
    "si_falla": "Si el equipo no existe, contesta con un error y no crea la tarea.",
    "argumentos": {
      "type": "object",
      "properties": {
        "equipo": {
          "type": "string",
          "description": "El número del equipo, con la E y el guion. Por ejemplo, E-3."
        },
        "accion": {
          "type": "string",
          "enum": ["revisar", "actualizar", "reemplazar"],
          "description": "Qué hay que hacer. Si la persona no lo dijo, hay que preguntárselo."
        },
        "detalle": {
          "type": "string",
          "description": "Optativo. Lo que contó la persona, en una frase."
        }
      },
      "required": ["equipo", "accion"],
      "additionalProperties": false
    }
  },
  {
    "nombre": "enviar_aviso",
    "descripcion": "Le manda un mensaje corto al responsable del equipo de una tarea que ya existe. El destinatario no se elige.",
    "cambia": "Envía el mensaje. No se puede deshacer. Cada llamada envía otro.",
    "si_falla": "Si la tarea no existe, contesta con un error y no envía nada.",
    "argumentos": {
      "type": "object",
      "properties": {
        "tarea": {
          "type": "integer",
          "description": "El número que devolvió crear_tarea, sin comillas. Por ejemplo, 7."
        },
        "texto": {
          "type": "string",
          "description": "El mensaje completo, como lo va a leer la persona."
        }
      },
      "required": ["tarea", "texto"],
      "additionalProperties": false
    }
  }
]
JSON
cat > validador.py <<'PY'
# Revisa la forma de un pedido contra los contratos. No mira la base ni ejecuta nada.
# Los pasos 1 y 2 están hechos. Completá del 3 al 6.


def es_del_tipo(valor, tipo):
    """Dice si un valor es del tipo que pide el contrato: "string" o "integer"."""
    if tipo == "string":
        return isinstance(valor, str)
    if tipo == "integer":
        return isinstance(valor, int) and not isinstance(valor, bool)
    return True


def revisar(pedido, contratos):
    """Devuelve una lista con todos los problemas. Si está vacía, la forma está bien."""
    # 1. ¿Existe una herramienta con ese nombre?
    contrato = None
    for uno in contratos:
        if uno["nombre"] == pedido.get("nombre"):
            contrato = uno
    if contrato is None:
        return [f"no hay una herramienta llamada {pedido.get('nombre')}"]

    # 2. ¿Los argumentos son un objeto, con nombres y valores?
    argumentos = pedido.get("argumentos")
    if not isinstance(argumentos, dict):
        return ["argumentos tiene que ser un objeto"]

    esquema = contrato["argumentos"]
    propiedades = esquema.get("properties", {})
    obligatorios = esquema.get("required", [])
    problemas = []

    for campo in obligatorios:
        if campo not in argumentos:
            problemas.append(f"falta {campo}")

    if esquema.get("additionalProperties") is False:
        for campo in argumentos:
            if campo not in propiedades:
                problemas.append(f"{campo} no está en el contrato")

    for campo, valor in argumentos.items():
        if campo in propiedades:
            regla = propiedades[campo]
            if "type" in regla and not es_del_tipo(valor, regla["type"]):
                problemas.append(f"{campo} tiene que ser {regla['type']}")
            elif "enum" in regla and valor not in regla["enum"]:
                problemas.append(f"{campo} tiene que ser uno de estos: {', '.join(map(str, regla['enum']))}")

    return problemas
PY
cp contratos.json contratos.bien; cp validador.py validador.bien
revisar 0 'la solución de referencia'
"$PYTHON" -B correr.py | tee salida
[[ $(grep -c 'no se ejecutó' salida) == 6 && $(grep -c 'la forma está bien' salida) == 4 ]] || falla 'se rechazan seis y pasan cuatro'
[[ $(sed -n '/^Cómo quedó/,$p' salida | wc -l) -eq 5 ]] || falla 'la base no quedó como dice la clase'
linea '  tarea 8: actualizar E-1 (Pide reiniciar.)'
linea '  tarea 9: revisar E-3'
linea '  avisos: ninguno'
"$PYTHON" -B ciclo.py | tee salida
linea 'herramienta 1  No se ejecutó: falta accion.'
[[ $(grep -c '^  tarea' salida) == 1 ]] || falla 'el ciclo no tenía que crear tareas'

echo '== los casos que piden escribir la práctica y el error plantado'
cat > mios.json <<'JSON'
[
  {"caso": "un aviso bien pedido", "pedido": {"tipo": "herramienta", "id": "11", "nombre": "enviar_aviso", "argumentos": {"tarea": 7, "texto": "Pasamos mañana a las 10."}}},
  {"caso": "un aviso vacío", "pedido": {"tipo": "herramienta", "id": "12", "nombre": "enviar_aviso", "argumentos": {"tarea": 7, "texto": ""}}}
]
JSON
"$PYTHON" -B correr.py mios.json | tee salida
[[ $(grep -c 'aviso para Raúl' salida) == 2 ]] || falla 'los dos avisos tenían que salir'
cambiar contratos.json '"description": "El mensaje completo' '"minLength": 1, "description": "El mensaje completo'
"$PYTHON" -B correr.py mios.json > salida
[[ $(grep -c 'aviso para Raúl' salida) == 2 ]] || falla 'minLength sin un paso en el validador no tenía que frenar nada'
revisar 0 'un contrato con minLength'
cambiar validador.py '            elif "enum" in regla' '            elif len(str(valor)) < regla.get("minLength", 0):
                problemas.append(f"{campo} es demasiado corto")
            elif "enum" in regla'
"$PYTHON" -B correr.py mios.json > salida
[[ $(grep -c 'aviso para Raúl' salida) == 1 ]] || falla 'con el paso nuevo, el aviso vacío no tenía que salir'
revisar 0 'un validador que además mira minLength'
cp contratos.bien contratos.json; cp validador.bien validador.py

echo '== otras respuestas válidas: el verificador las tiene que aceptar'
cambiar contratos.json '"type": "string",
          "description": "El número del equipo' '"type": "string", "pattern": "^E-[0-9]+$",
          "description": "El número del equipo'
cambiar contratos.json '"type": "integer"' '"type": "integer", "minimum": 1'
revisar 0 'contratos con pattern y minimum' contratos
cp contratos.bien contratos.json
cambiar contratos.json '"type": "string",
          "enum"' '"enum"'
revisar 0 'un enum sin type' contratos
cp contratos.bien contratos.json
cat > validador.py <<'PY'
def revisar(pedido, contratos):
    por_nombre = {c["nombre"]: c["argumentos"] for c in contratos}
    if pedido["nombre"] not in por_nombre:
        return ["HERRAMIENTA_DESCONOCIDA"]
    esquema, datos = por_nombre[pedido["nombre"]], pedido["argumentos"]
    if type(datos) is not dict:
        return ["los argumentos no son un objeto"]
    campos = esquema["properties"]
    sobran = set() if esquema.get("additionalProperties", True) else set(datos) - set(campos)
    mal = [f"CAMPO_DE_MAS_{c}" for c in sorted(sobran)]
    mal += [f"FALTA_{c}" for c in esquema.get("required", ()) if c not in datos]
    for c in campos.keys() & datos.keys():
        esperado = {"string": str, "integer": int}.get(campos[c].get("type"))
        if esperado and type(datos[c]) is not esperado:
            mal.append(f"El campo '{c}' no es del tipo pedido")
        if datos[c] not in campos[c].get("enum", [datos[c]]):
            mal.append(f"El campo '{c}' no está entre los valores permitidos")
    return mal
PY
revisar 0 'otro validador, con otros textos y otro orden'
cp validador.bien validador.py

echo '== respuestas con una falla: el verificador las tiene que ver'
contrato_malo() { cambiar contratos.json "$2" "$3"; revisar "$1" "$4" contratos; cp contratos.bien contratos.json; }
contrato_malo 3 '"additionalProperties": false' '"additionalProperties": true' 'contratos que aceptan campos de más'
contrato_malo 1 '"required": ["tarea", "texto"]' '"required": ["tarea"]' 'el texto del aviso optativo'
contrato_malo 3 '"required": ["equipo", "accion"]' '"required": ["equipo", "accion", "detalle"]' 'el detalle obligatorio'
contrato_malo 1 '"enum": ["revisar", "actualizar", "reemplazar"],' '' 'la acción sin enum'
contrato_malo 1 '"type": "integer"' '"type": "number"' 'la tarea con decimales'
contrato_malo 3 '"type": "integer"' '"type": "string"' 'la tarea como texto'
contrato_malo 1 '"cambia": "Nada. Solo lee."' '"cambia": " "' 'un texto vacío'
contrato_malo 1 '"additionalProperties": false
    }
  },
  {
    "nombre": "crear_tarea"' '"additionalProperties": "false"
    }
  },
  {
    "nombre": "crear_tarea"' 'false entre comillas'
contrato_malo 3 '"type": "string",
          "description": "El número del equipo' '"type": "string", "enum": ["E-1", "E-2", "E-3", "E-4"],
          "description": "El número del equipo' 'la lista de equipos escrita en el contrato'
validador_malo() { cambiar validador.py "$2" "$3"; revisar "$1" "$4" validador; cp validador.bien validador.py; }
validador_malo 1 ' and not isinstance(valor, bool)' '' 'toma true como entero'
validador_malo 1 'esquema.get("additionalProperties") is False' 'True' 'rechaza campos de más aunque el contrato los acepte'
validador_malo 2 'esquema.get("required", [])' 'esquema["required"]' 'se corta si no hay required'
validador_malo 1 'not in regla["enum"]' 'not in regla["enum"] and str(valor).lower() not in regla["enum"]' 'no distingue mayúsculas en el enum'
validador_malo 1 '    if not isinstance(argumentos, dict):
        return ["argumentos tiene que ser un objeto"]
' '' 'no mira que los argumentos sean un objeto'
cambiar validador.py '    return problemas' '    return problemas[:1]'
revisar 3 'se queda con el primer problema' validador
cp validador.bien validador.py
printf 'def revisar(:\n' > validador.py
revisar 1 'un validador que no se puede leer' validador
cp validador.bien validador.py
echo 'nada' > contratos.json
bash check.sh > salida 2>&1 && falla 'aceptó un JSON roto'
grep -q 'contratos.json no es un JSON válido' salida || falla 'cambió el aviso del JSON roto'
echo '== todo bien'
