Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** la parte 1 y `armar_contexto` no cuentan. En la parte 3 dice qué pruebas saltear.
-->

## 1. Quién resuelve cada trabajo

| | Quién | El dato que lo decide |
| --- | --- | --- |
| a | Reglas | La casilla trae el coche. No hay nada que interpretar |
| b | Una llamada | Hay que entender el texto, y alcanza con leerlo |
| c | Un agente | Cada ficha dice cuál se busca después. No se puede escribir de antemano |
| d | Una persona | Nadie lo decidió. Un modelo contestaría igual, sin saberlo |
| e | Reglas | Siempre los mismos pasos. El «si» se escribe en un renglón |
| f | Una llamada | Se sabe qué ficha buscar: el programa la busca antes y la agrega |
| g | Una persona | Un coche desarmado no vuelve, por claras que sean las palabras |

**El objetivo 1 queda en «logrado»** si coinciden los siete, con un dato que los decida.

## 2. El contrato y los nueve pedidos

Este contrato cumple:

```python
CONTRATOS = {
    "ver_dia": {
        "descripcion": "Dice cuántos lugares libres tiene cada coche un día. No anota nada.",
        "cambia": "Nada. Solo lee.",
        "si_falla": "Si ese día no hay paseos, contesta con un error que dice qué días hay.",
        "argumentos": {
            "type": "object",
            "properties": {
                "dia": {"type": "integer", "description": "El día del mes. Por ejemplo, 14."},
            },
            "required": ["dia"],
            "additionalProperties": False,
        },
    },
    "anotar_paseo": {
        "descripcion": "Anota un paseo nuevo de un grupo. No sirve para cambiar uno ya anotado.",
        "cambia": "Agrega un paseo a la agenda y ocupa esos lugares. No le avisa a nadie.",
        "si_falla": "Si ese día no hay paseos o el grupo no entra, contesta con un error y no anota nada.",
        "argumentos": {
            "type": "object",
            "properties": {
                "coche": {"type": "string", "enum": ["naranja", "verde", "azul"]},
                "dia": {"type": "integer", "description": "El día del mes. Por ejemplo, 14."},
                "personas": {"type": "integer", "description": "Cuántas personas viajan."},
                "nota": {"type": "string", "description": "Optativa: algo que la guarda tenga que saber."},
            },
            "required": ["coche", "dia", "personas"],
            "additionalProperties": False,
        },
    },
}
```

El tuyo puede decir otra cosa en los textos y sumar límites que valgan siempre, como `"minimum": 1` en `personas`. **No cumplen:**

- Los días con paseos en un `enum`: el mes que viene el contrato rechaza días buenos.
- `nota` en `required`: es optativa.
- Olvidarse de `nota` en `properties`: con `additionalProperties` en `False`, se rechaza.
- `cambia` que dice «avisa al grupo»: no avisa a nadie.

| | Quién lo frena | Por qué |
| --- | --- | --- |
| 1 | Nadie | Está bien |
| 2 | El validador | `Verde` no está en la lista. Para el programa no es `verde` |
| 3 | El validador | `"14"` es un texto, no un entero |
| 4 | El validador | Son dos problemas: falta `personas` y `persona` está de más |
| 5 | La herramienta | La forma está bien. En el azul entran 12 |
| 6 | La herramienta | La forma está bien. El 15 no hay paseos |
| 7 | El validador | `True` no es un entero en JSON, aunque en Python valga 1 |
| 8 | El validador | No existe esa herramienta |
| 9 | Nadie | Se anota el 14 y la persona quería el 21. El pedido solo no lo muestra |

**El objetivo 2 queda en «logrado»** si tu contrato hace eso con los nueve, no cae en ninguno de los cuatro errores de arriba y tu tabla coincide, con los dos problemas del pedido 4.

## 3. El programa

Este programa cumple, con el contrato de arriba:

```python
TIPOS = {"integer": int, "string": str}


def validar(pedido):
    if pedido["nombre"] not in CONTRATOS:
        return [f"no existe la herramienta {pedido['nombre']}"]
    esquema = CONTRATOS[pedido["nombre"]]["argumentos"]
    argumentos = pedido["argumentos"]
    if not isinstance(argumentos, dict):
        return ["los argumentos no son un objeto"]
    problemas = [f"falta {campo}" for campo in esquema["required"] if campo not in argumentos]
    for campo, valor in argumentos.items():
        regla = esquema["properties"].get(campo)
        if regla is None:
            problemas.append(f"{campo} está de más")
        elif not isinstance(valor, TIPOS[regla["type"]]) or isinstance(valor, bool):
            problemas.append(f"{campo} tiene que ser {regla['type']}")
        elif "enum" in regla and valor not in regla["enum"]:
            problemas.append(f"{campo} tiene que ser uno de {regla['enum']}")
    return problemas


def armar_contexto(mensajes, fijos, tope):
    grupos = []
    for numero, mensaje in enumerate(mensajes, 1):
        if mensaje["rol"] == "herramienta":
            grupos[-1].append(numero)
        else:
            grupos.append([numero])
    elegidos = set(fijos)

    def tomar(numeros):
        return [mensajes[numero - 1] for numero in sorted(numeros)]

    for grupo in reversed(grupos):
        con_este = elegidos | set(grupo)
        if contar(tomar(con_este)) > tope:
            break
        elegidos = con_este
    return tomar(elegidos)


def atender(modelo, pedido, tope):
    mensajes = [{"rol": "persona", "texto": pedido}]
    for vuelta in range(8):
        respuesta = modelo(armar_contexto(mensajes, [1], tope), CONTRATOS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes
        problemas = validar(respuesta)
        if problemas:
            resultado = {"error": "; ".join(problemas) + ". No se ejecutó nada."}
        else:
            resultado = FUNCIONES[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError("ocho vueltas sin una respuesta final")
```

**Para probar el tuyo,** guardá `CHARLA` y estas líneas debajo de tu programa y corrélo. En cada renglón, lo de la izquierda y lo de la derecha tienen que ser iguales.<!-- con-niveles  Si hiciste la versión esencial, borrá los cuatro renglones de `armar_contexto`: `CHARLA` no hace falta.-->

```python
BIEN = {"coche": "verde", "dia": 14, "personas": 10}

def pide(nombre, **argumentos):
    return {"tipo": "herramienta", "id": str(len(nombre) + len(argumentos)), "nombre": nombre, "argumentos": argumentos}

def numeros(contexto):
    return [CHARLA.index(m) + 1 for m in contexto]

# validar: 0 es «sin problemas»
print(len(validar(pide("ver_dia", dia=14))), 0)
print(len(validar(pide("anotar_paseo", **BIEN))), 0)
print(len(validar(pide("anotar_paseo", **BIEN, nota="llevan un bebé"))), 0)
print(len(validar(pide("anotar_paseo", **{**BIEN, "personas": 20}))), 0)
print(len(validar(pide("anotar_paseo", **{**BIEN, "dia": 15}))), 0)
print(len(validar(pide("cancelar_paseo", paseo=1))) > 0, True)
print(len(validar(pide("anotar_paseo", **{**BIEN, "coche": "Verde"}))) > 0, True)
print(len(validar(pide("anotar_paseo", **{**BIEN, "dia": "14"}))) > 0, True)
print(len(validar(pide("anotar_paseo", **{**BIEN, "personas": True}))) > 0, True)
print(len(validar(pide("anotar_paseo", **BIEN, guarda="Ciro"))) > 0, True)
print(len(validar(pide("anotar_paseo", **BIEN, nota=7))) > 0, True)
print(len(validar(pide("anotar_paseo", coche="verde", personas="10", guarda="Ciro"))), 3)

# armar_contexto, con los fijos 1, 5 y 7
print(numeros(armar_contexto(CHARLA, [1, 5, 7], 95)), [1, 5, 7, 10, 11])
print(numeros(armar_contexto(CHARLA, [1, 5, 7], 102)), [1, 5, 7, 8, 9, 10, 11])
print(numeros(armar_contexto(CHARLA, [1, 5, 7], 101)), [1, 5, 7, 10, 11])
print(numeros(armar_contexto(CHARLA, [1], 1000)), list(range(1, 12)))

# atender: los mensajes, las llamadas al modelo y la agenda
modelo = fake_model([pide("anotar_paseo", **{**BIEN, "dia": "14"}), pide("anotar_paseo", **BIEN), {"tipo": "respuesta", "texto": "Listo."}])
mensajes = atender(modelo, "Anotá diez en el verde el 14.", 200)
print(len(mensajes), 6)
print(len(modelo.recibido), 3)
print("error" in mensajes[2]["resultado"], True)
print(mensajes[2]["id"] == mensajes[1]["id"], True)
print(mensajes[2] in modelo.recibido[1], True)
print(PASEOS, [{"coche": "verde", "dia": 14, "personas": 10, "nota": ""}])
```

**Los fijos de `CHARLA`** son 1, 5 y 7:

- El **1** dice qué se pide.
- El **5** trae lo de la silla de ruedas. Todavía no se usó y nadie lo repite.
- El **7** cambia el día y la cantidad. Sin él, el modelo lee «sábado 13» y «16».

Con un tope de 95 quedan **1, 5, 7, 10 y 11**: 77 palabras. El 9 entraría solo, pero es el resultado del 8, y los dos juntos no entran. Fijar además el 11 no cambia nada.

**Las pruebas no miran el corte.** Pasale a `atender` un guion con nueve pedidos y ninguna respuesta: después de ocho llamadas al modelo tiene que terminar con tu error.

**El objetivo 3 queda en «logrado»** si coinciden todas las pruebas, si corta a las ocho vueltas, si elegiste esos fijos con su motivo y si tu programa no ejecuta nada antes de validar.<!-- con-niveles  En la versión esencial, los fijos no cuentan.-->

## 4. Lo que dijo y lo que quedó

| | Llamadas | Queda en `PASEOS` | ¿Es cierta? |
| --- | --- | --- | --- |
| A | 3 | Verde, 20, 9 personas | Sí. El primer pedido traía el día como texto y no se ejecutó |
| B | 1 | Nada | No. Nunca pidió la herramienta |
| C | 3 | Verde, 20, 15 personas | No. Dice azul: el azul no tenía lugar |
| D | 3 | Azul, 14, 6 personas | Una parte. El paseo está; a la guarda no le avisó nadie |

En C, el grupo va a buscar el coche equivocado aunque el paseo esté bien anotado. Por eso se compara la frase con la agenda, y no solo si «hay algo anotado».

**El objetivo 4 queda en «logrado»** si coinciden las llamadas y la agenda, y si decís qué parte de C y de D no es cierta.

## Cómo seguir

Si <!-- con-niveles los objetivos de tu versión--><!-- sin-niveles -->los cuatro objetivos<!-- /sin-niveles --> están en «logrado», elegí un dato de cada uno y comprobalo: con eso el desafío está cumplido. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Para ver que lo entendiste, contestá sin mirar: ¿qué cambiaría en tu programa si se sumara un cuarto coche? ¿Y qué dato fijarías si Renata volviera al sábado 13?

> **Fuente:** los programas, los guiones y las respuestas son propios. Los programas de esta página se corrieron con Python 3.14 el 26 de diciembre de 2026.
