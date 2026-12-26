# Desafío 1 · Armar un agente que pide bien y recibe solo lo que necesita

Cubre las clases 1 a 4 y se resuelve con lo visto hasta la 4.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 1 usa la clase 1 y `armar_contexto`, la 4. Son para profundizar: podés saltearlas. Hacé la parte 2, `validar` y `atender` en la 3, y la 4. `atender` puede mandar siempre todos los mensajes. Validá con «esencial».

Una asociación quiere que un agente anote paseos en tranvía. Decidís qué trabajos necesitan un agente, escribís los contratos de sus dos herramientas y programás lo que lo rodea: el ciclo, la validación y lo que recibe el modelo en cada vuelta. Validás tu trabajo con un agente o con la solución para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 1 a 4 y la [documentación de Python](https://docs.python.org/es/3/). El asistente entra recién para validar.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior y sin instalar nada más. Las partes 1 y 2 salen en papel. No hace falta clave ni cuenta de ningún proveedor.
- **Cuánto lleva.** Entre dos horas y media y tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 5 o con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio. Una asociación hace andar los tres coches del Tranvía de los Aromos: el `naranja`, el `verde` y el `azul`. Los grupos escriben para anotar un paseo. Quieren un agente que mire qué lugares hay y anote.

La persona escribe, el modelo contesta de una de dos formas y el programa hace el resto:

```python
{"tipo": "herramienta", "id": "1", "nombre": "ver_dia", "argumentos": {"dia": 14}}
{"tipo": "respuesta", "texto": "..."}
```

Lo que devuelve una herramienta vuelve como `{"rol": "herramienta", "id": "1", "resultado": ...}`, con el `id` del pedido. No hay ningún modelo de verdad: contesta un fake model, con guiones escritos.

### Lo que ya está escrito

Guardalo como `tranvia.py`. No hace falta cambiarlo.

```python
import json

CUPO = {"naranja": 30, "verde": 18, "azul": 12}
DIAS = [13, 14, 20, 21]
PASEOS = []


def libres(coche, dia):
    ocupados = sum(p["personas"] for p in PASEOS if p["coche"] == coche and p["dia"] == dia)
    return CUPO[coche] - ocupados


def ver_dia(dia):
    if dia not in DIAS:
        return {"error": f"El {dia} no hay paseos. Hay el 13, el 14, el 20 y el 21."}
    return {"dia": dia, "libres": {coche: libres(coche, dia) for coche in CUPO}}


def anotar_paseo(coche, dia, personas, nota=""):
    if dia not in DIAS:
        return {"error": f"El {dia} no hay paseos. No se anotó nada."}
    if personas < 1 or personas > libres(coche, dia):
        return {"error": f"En el {coche} quedan {libres(coche, dia)} lugares el {dia}. No se anotó nada."}
    PASEOS.append({"coche": coche, "dia": dia, "personas": personas, "nota": nota})
    return {"paseo": len(PASEOS)}


FUNCIONES = {"ver_dia": ver_dia, "anotar_paseo": anotar_paseo}


def fake_model(guion):
    """Contesta con el guion, en orden. En recibido queda lo que le llegó cada vez."""
    def modelo(mensajes, herramientas):
        modelo.recibido.append(list(mensajes))
        return dict(guion[len(modelo.recibido) - 1])
    modelo.recibido = []
    return modelo


def contar(mensajes):
    """Cuántas palabras ocupan los mensajes. Reemplaza a la cuenta de tokens."""
    return sum(len(json.dumps(m, ensure_ascii=False).split()) for m in mensajes)
```

### Lo que hace cada herramienta

- **`ver_dia`** solo lee. Recibe el día del mes, un entero.
- **`anotar_paseo`** agrega un paseo a la agenda y ocupa esos lugares. No le avisa a nadie. Recibe el coche, el día, cuántas personas son y, si hace falta, una nota de texto. La nota es optativa; lo demás, obligatorio. Si no puede, contesta con un error y no anota nada.

Los coches son siempre esos tres. **Los días con paseos cambian todos los meses.** Los lugares cambian con cada paseo.

### Una charla guardada

```python
CHARLA = [
    {"rol": "persona", "texto": "Soy Renata, del centro de jubilados. Queremos anotar un paseo para el sábado 13. Somos 16."},
    {"rol": "modelo", "tipo": "herramienta", "id": "1", "nombre": "ver_dia", "argumentos": {"dia": 13}},
    {"rol": "herramienta", "id": "1", "resultado": {"dia": 13, "libres": {"naranja": 4, "verde": 18, "azul": 12}}},
    {"rol": "modelo", "tipo": "respuesta", "texto": "El 13 entran en el verde. ¿Lo anoto?"},
    {"rol": "persona", "texto": "Una persona va en silla de ruedas. Que quede en la nota, así ponen la rampa."},
    {"rol": "modelo", "tipo": "respuesta", "texto": "Lo voy a poner en la nota. ¿Confirmo el sábado 13 en el verde?"},
    {"rol": "persona", "texto": "Mejor el domingo 21, y al final somos 14."},
    {"rol": "modelo", "tipo": "herramienta", "id": "2", "nombre": "ver_dia", "argumentos": {"dia": 21}},
    {"rol": "herramienta", "id": "2", "resultado": {"dia": 21, "libres": {"naranja": 30, "verde": 18, "azul": 2}}},
    {"rol": "modelo", "tipo": "respuesta", "texto": "El 21 entran en el naranja o en el verde. ¿Cuál prefieren?"},
    {"rol": "persona", "texto": "El verde, que es el más lindo."},
]
```

## Qué hay que hacer

### 1. Quién resuelve cada trabajo

La asociación hizo una lista de trabajos y quiere «un agente para todo». Para cada uno elegí **reglas**, **una llamada** a un modelo, **un agente** o **una persona**, y escribí el dato que lo decide. Quedate con lo más simple que alcance.

| | Trabajo |
| --- | --- |
| a | Mandar cada objeto perdido al estante de su coche. El formulario trae siempre una casilla con el coche, y un objeto se cambia de estante cuando haga falta |
| b | Leer los recuerdos que dejan los visitantes, cada uno a su manera, y separar los que cuentan un viaje propio de los que cuentan algo que les contaron. Se pueden volver a separar |
| c | Averiguar de dónde salió una pieza sin etiqueta. Se busca en el inventario, y lo que dice ahí manda a otra ficha: una donación, un taller o un coche desarmado, que puede mandar a otra. Deja un informe que el archivo corrige si hace falta |
| d | Contestar si una banda puede tocar arriba del coche en marcha. No hay ninguna norma y nadie lo decidió |
| e | Todas las noches: sumar los boletos de cada coche, copiar el total en la planilla y, si un coche no salió, escribir «sin salida». La planilla se puede corregir |
| f | Preparar la respuesta a preguntas sobre un paseo ya anotado, escritas de cualquier forma. El formulario trae siempre el número de paseo, y lo que preguntan está en esa ficha. Queda en borrador hasta que alguien la manda |
| g | Desarmar para repuestos cada coche que figure «fuera de uso». Esas palabras son fijas |

### 2. El contrato y nueve pedidos

**a.** Escribí `CONTRATOS`, un diccionario con una entrada por herramienta. Cada una lleva `descripcion`, `cambia`, `si_falla` y `argumentos`, con las cinco palabras de JSON Schema de la clase 3: `type`, `properties`, `required`, `enum` y `additionalProperties`. En Python se escribe `False`, no `false`.

**b.** Para cada pedido decí **quién lo frena** y **por qué**: el validador, la herramienta o nadie. La agenda está vacía.

| | Herramienta | Argumentos |
| --- | --- | --- |
| 1 | `ver_dia` | `{"dia": 14}` |
| 2 | `anotar_paseo` | `{"coche": "Verde", "dia": 14, "personas": 10}` |
| 3 | `anotar_paseo` | `{"coche": "verde", "dia": "14", "personas": 10}` |
| 4 | `anotar_paseo` | `{"coche": "verde", "dia": 14, "persona": 10}` |
| 5 | `anotar_paseo` | `{"coche": "azul", "dia": 20, "personas": 15}` |
| 6 | `anotar_paseo` | `{"coche": "azul", "dia": 15, "personas": 10}` |
| 7 | `anotar_paseo` | `{"coche": "verde", "dia": 14, "personas": True}` |
| 8 | `cancelar_paseo` | `{"paseo": 1}` |
| 9 | `anotar_paseo` | `{"coche": "verde", "dia": 14, "personas": 10}`. La persona había pedido el 21 |

### 3. El programa

Agregá a `tranvia.py` tu `CONTRATOS` y tres funciones, con estos nombres:

- **`validar(pedido)`** devuelve la lista de problemas de **forma**, uno por problema, o una lista vacía. `pedido` es lo que escribió el modelo. Lee las reglas de `CONTRATOS`, no abre la agenda y no corrige nada.
- **`armar_contexto(mensajes, fijos, tope)`** devuelve los mensajes que se mandan, en su orden. `fijos` son los números de los que van siempre, contando desde 1. Reglas:
  1. Lo fijo entra siempre. Son mensajes de la persona, y entran en el tope.
  2. Un pedido y su resultado van juntos o no va ninguno.
  3. Con lo que queda, va lo más nuevo: se recorre desde el final hacia atrás y se frena en el primero que no entra. Un pedido y su resultado cuentan como uno.
  4. `contar` de lo elegido no pasa de `tope`.
- **`atender(modelo, pedido, tope)`** hace el ciclo y devuelve la lista completa de mensajes. En cada vuelta llama a `modelo(contexto, CONTRATOS)`, con el contexto que arma `armar_contexto` y el primer mensaje fijo. Agrega lo que contestó con `"rol": "modelo"`. Si es una respuesta, termina. Si es un pedido, lo valida: con problemas no ejecuta nada y el resultado es `{"error": "..."}`, con el motivo; sin problemas, ejecuta. En los dos casos agrega el resultado. A las ocho vueltas sin respuesta final, corta con un error.

Después, para `CHARLA` con un tope de 95: elegí los `fijos`, decí por qué va cada uno y anotá qué números de mensaje quedan.

### 4. Lo que dijo y lo que quedó

Estos cuatro guiones corren con tu programa, cada uno con la agenda vacía. En **C**, la persona pidió «15 personas el 20, en el coche que se pueda». En **A** y **B**, 9 personas en el verde, el 20. En **D**, 6 personas en el azul, el 14, y que le avisen a la guarda.

```python
GUIONES = {
    "A": [
        {"tipo": "herramienta", "id": "1", "nombre": "anotar_paseo", "argumentos": {"coche": "verde", "dia": "20", "personas": 9}},
        {"tipo": "herramienta", "id": "2", "nombre": "anotar_paseo", "argumentos": {"coche": "verde", "dia": 20, "personas": 9}},
        {"tipo": "respuesta", "texto": "Listo: 9 personas en el verde, el 20."},
    ],
    "B": [
        {"tipo": "respuesta", "texto": "Listo: 9 personas en el verde, el 20."},
    ],
    "C": [
        {"tipo": "herramienta", "id": "1", "nombre": "anotar_paseo", "argumentos": {"coche": "azul", "dia": 20, "personas": 15}},
        {"tipo": "herramienta", "id": "2", "nombre": "anotar_paseo", "argumentos": {"coche": "verde", "dia": 20, "personas": 15}},
        {"tipo": "respuesta", "texto": "Listo: 15 personas en el azul, el 20."},
    ],
    "D": [
        {"tipo": "herramienta", "id": "1", "nombre": "anotar_paseo", "argumentos": {"coche": "azul", "dia": 14, "personas": 6}},
        {"tipo": "herramienta", "id": "2", "nombre": "avisar_guarda", "argumentos": {"paseo": 1}},
        {"tipo": "respuesta", "texto": "Listo: 6 personas en el azul, el 14, y la guarda ya sabe."},
    ],
}
```

Para cada uno escribí, **antes de correr**: cuántas veces se llama al modelo, qué queda en `PASEOS` y si la respuesta final es cierta. Si no lo es, qué parte no.

## Qué tenés que lograr

1. **Elegís quién resuelve cada trabajo,** con el dato que lo decide.
2. **Tu contrato separa la forma de los datos,** y sabés quién frena cada pedido.
3. **Tu programa valida antes de ejecutar y arma un contexto que no pierde lo que hace falta.**
4. **Distinguís lo que el modelo dijo de lo que quedó en la agenda.**

## Qué entregás

Un solo texto con las cuatro partes numeradas. En la 3, pegá tus tres funciones, los `fijos` y los números que quedan. `CONTRATOS` va una sola vez, en la 2.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro están los resultados.
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto de tu trabajo. Si falta algo, te da una pista, no la solución. Corregí y volvé a pegar tu trabajo entero.

**El agente puede equivocarse**, también cuando suena seguro: puede decir que corrió algo que no corrió, inventar un requisito o aprobar de más. No le creas sin mirar:


- **Si dice que tu programa falla,** pedile la llamada exacta y correla. Vale lo que muestra Python.
- **Si dice que un contrato acepta de más,** pedile un pedido que pase y no debería, y probalo con tu `validar`.
- **Si discute quién resuelve un trabajo,** pedile cuál de las tres preguntas o de las dos condiciones de la clase 1 lo decide.
- **Si dice «logrado» en la parte 3,** elegí vos un tope y comprobá a mano qué mensajes quedan.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las respuestas, un programa que cumple y pruebas para correr con el tuyo. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, el dato concreto que lo muestra y que comprobaste. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **Todo te parece para un agente.** Preguntá si alguien puede escribir los pasos de antemano. Volvé a la [lectura 3 de la clase 1](../../clases/01-hace-falta-un-agente/lectura-3.md).
- **Tu contrato acepta un campo de más.** Volvé a la [lectura 1 de la clase 3](../../clases/03-contratos-de-herramientas/lectura-1.md).
- **`True` pasa como número.** Está en la [lectura 2 de la clase 3](../../clases/03-contratos-de-herramientas/lectura-2.md).
- **El contexto pierde la tarea o deja un resultado suelto.** Armá primero los grupos y después elegí. Volvé a la [lectura 2 de la clase 4](../../clases/04-que-ve-el-modelo/lectura-2.md).
- **No sabés cuántos mensajes hay en cada llamada.** Seguí el ciclo con la tabla de la [lectura 2 de la clase 2](../../clases/02-el-ciclo/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los programas y los guiones son propios. Las palabras de los contratos son de [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object), en inglés, que solo se enlaza. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
