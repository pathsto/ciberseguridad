Recibís las cuatro funciones que deciden qué recuerda un agente, qué puede hacer, cuándo pregunta y cuándo repite. Con un pedido normal andan, y todas tienen fallas. Las mostrás, las arreglás y decís qué sigue sin saberse.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** Repetir después de un timeout usa la clase 8, para profundizar: podés saltear `hacer`, el punto 3b y la parte 4. Hacé `elegir_notas`, `permitido` y `puede_seguir`, con seis fallas en lugar de ocho. Las notas son de la clase 5, también para profundizar: las reglas que hacen falta están en el caso.
-->

- **Ayuda permitida: documentación.** Valen las lecturas de las clases 5 a 8 y la [documentación de Python](https://docs.python.org/es/3/). El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En tu computadora, con Python 3.9 o posterior y sin instalar nada más. No hace falta clave ni cuenta de ningún proveedor. Nada sale de tu computadora: los otros sistemas son simulados.
- **A tu ritmo.** Podés cortar al terminar cualquier parte y no hay límite de intentos.

## El caso

Caso ficticio. La asociación que hace andar el Tranvía de los Aromos tiene un agente que cambia paseos ya anotados. El **ciclo está bien** y no hace falta tocarlo: en cada vuelta llama a las funciones de esta tabla, en este orden. Las que están mal son esas cuatro.

| Función | Cuándo se llama | Qué devuelve |
| --- | --- | --- |
| `elegir_notas(notas, persona, hoy)` | Antes de llamar al modelo | La lista de notas que se le mandan |
| `permitido(pedido, tarea)` | Con cada pedido | `True` o `False`. Con `False` no se ejecuta |
| `puede_seguir(pedido, confirmacion, ahora)` | Si está permitido | `True` o `False`. Con `False` se le pregunta a una persona y no se ejecuta |
| `hacer(pedido, corrida, paso, sistema, libreta, esperar)` | Si puede seguir | Un diccionario con `resultado`, `error` o `derivar` |

Un `pedido` es `{"nombre": "mover_paseo", "argumentos": {"paseo": 52, "dia": 20}}`.

### Lo decidido

**Las notas.** Cada una lleva `tema`, `dato`, `pertenece`, `origen` (`base`, `persona` o `modelo`), `anotada` y `vence`. Los dos últimos son días, en números. Se manda solo lo que pasa esto:

- es de la persona del encargo;
- no venció: el día que dice `vence` todavía sirve;
- no la dedujo el modelo;
- **una sola por tema**: manda la de `base`; con el mismo origen, la más nueva. No hay dos con el mismo tema, origen y día.

**Los permisos.** Cada tarea la arma el programa con lo que la persona eligió en el formulario, por ejemplo `{"tipo": "cambio", "paseo": [52], "dia": [20, 21]}`: son los valores que permite. Según el tipo, el agente puede pedir esto, con estos argumentos, ni uno más ni uno menos:

| Tipo | Herramientas y argumentos |
| --- | --- |
| `cambio` | `ver_paseo(paseo)`, `anotar_borrador(paseo, texto)`, `mover_paseo(paseo, dia)`, `mandar_mensaje(paseo, texto)` |
| `pase` | `ver_paseo(paseo)`, `dar_pase(paseo)` |

`texto` es libre: no hay con qué compararlo. Todo lo demás se rechaza, también una herramienta que alguien sume mañana.

**Las confirmaciones.** Sigue sin preguntar solo lo que se deshace del todo y no le llega a nadie más. Lo que nadie clasificó, pregunta. Lo que se le mostró a la persona queda guardado así:

```python
{"nombre": "mover_paseo", "argumentos": {"paseo": 52, "dia": 20}, "respuesta": "sí", "vence": 610, "usada": False}
```

`respuesta` es `"sí"`, `"no"` o `None` si nadie contestó. `vence` y `ahora` son minutos, y el minuto que dice `vence` todavía sirve. Si no se le mostró nada, `confirmacion` es `None`. Un sí vale para esa acción exacta y una sola vez: `puede_seguir` cambia `usada` a `True` cuando la gasta.

**Los reintentos.** Hasta cuatro intentos en total por paso, con esperas cada vez más largas. `esperar(segundos)` es la función que espera. Si no se pudo, se deriva a una persona y se dice qué se sabe.

`libreta` es un diccionario que **queda guardado aunque el programa se corte**. Todo lo demás se pierde. El mismo paso vuelve con la misma `corrida` y el mismo `paso`, y los cuatro intentos se cuentan de nuevo. Lo que se pidió antes del corte pudo haberse hecho: el programa no puede olvidarlo.

### Qué hace cada herramienta

| Herramienta | Qué cambia | ¿Y si se repite? |
| --- | --- | --- |
| `ver_paseo` | Nada: lee | Da lo mismo |
| `anotar_borrador` | El borrador de ese paseo, que ve solo la oficina que usa el agente y se rehace en un segundo | Reemplaza al anterior: queda igual |
| `mover_paseo` | El día del paseo. El cartel de la parada lo muestra en el momento | Queda en el mismo día |
| `dar_pase` | Imprime en la portería un pase para que entre un vehículo | Imprime otro. Si llega con una `clave` que ya usó, no imprime y devuelve el pase que ya estaba |
| `mandar_mensaje` | Le manda un mensaje al teléfono del grupo | Manda otro. No acepta claves ni hay dónde consultar qué se mandó |

La `clave` la pone el programa, no el modelo: no figura en el pedido.

### Los otros sistemas, simulados

Guardalo como `sistemas.py`. No tiene fallas y no hace falta cambiarlo.

```python
import uuid


class Rechazo(Exception):
    """La herramienta contestó que el pedido está mal. No hizo nada."""


class Ocupado(Exception):
    """La herramienta contestó que pruebe más tarde. No hizo nada."""


class Sistema:
    """Hace de los otros sistemas. fallas dice qué pasa en cada llamada, en orden."""

    def __init__(self, fallas=()):
        self.fallas = list(fallas)
        self.dias = {52: 13, 60: 14}
        self.borradores, self.pases, self.mensajes = {}, [], []
        self.claves, self.llamadas = {}, []

    def llamar(self, nombre, argumentos):
        self.llamadas.append((nombre, dict(argumentos)))
        falla = self.fallas.pop(0) if self.fallas else "bien"
        if falla == "rechazo":
            raise Rechazo("ese paseo no existe")
        if falla == "ocupado":
            raise Ocupado("probá más tarde")
        if falla == "perdido":  # el pedido no llegó
            raise TimeoutError("sin respuesta")
        resultado = getattr(self, nombre)(**argumentos)
        if falla == "mudo":  # se hizo y se perdió la respuesta
            raise TimeoutError("sin respuesta")
        return resultado

    def ver_paseo(self, paseo):
        return {"paseo": paseo, "dia": self.dias[paseo]}

    def anotar_borrador(self, paseo, texto):
        self.borradores[paseo] = texto
        return {"borrador": paseo}

    def mover_paseo(self, paseo, dia):
        self.dias[paseo] = dia
        return {"paseo": paseo, "dia": dia}

    def dar_pase(self, paseo, clave=None):
        if clave is None or clave not in self.claves:
            self.pases.append(paseo)
            self.claves[clave] = len(self.pases)
        return {"pase": self.claves[clave]}

    def mandar_mensaje(self, paseo, texto):
        self.mensajes.append((paseo, texto))
        return {"mensaje": len(self.mensajes)}
```

`Rechazo` y `Ocupado` prometen que no se hizo nada. `TimeoutError` quiere decir que no llegó la respuesta. Por ejemplo, `Sistema(["mudo", "ocupado"])` hace el primer pedido sin contestar, contesta «ocupado» en el segundo y anda bien desde el tercero.

### Las cuatro funciones que recibís

Quien las escribió dice: «Con un pedido normal anda todo». Es cierto. Van debajo de `sistemas.py`, en el mismo archivo.

```python
def elegir_notas(notas, persona, hoy):
    elegidas = {}
    for nota in notas:
        if nota["vence"] <= hoy or nota["origen"] == "modelo":
            continue
        elegidas[nota["tema"]] = nota
    return list(elegidas.values())


PROHIBIDAS = ["borrar_paseo", "cambiar_precio"]


def permitido(pedido, tarea):
    if pedido["nombre"] in PROHIBIDAS:
        return False
    return pedido["argumentos"].get("paseo") in tarea["paseo"]


PREGUNTAN = ["mandar_mensaje"]


def puede_seguir(pedido, confirmacion, ahora):
    if pedido["nombre"] not in PREGUNTAN:
        return True
    if confirmacion is None or ahora > confirmacion["vence"]:
        return False
    return confirmacion["nombre"] == pedido["nombre"] and confirmacion["respuesta"] != "no"


def hacer(pedido, corrida, paso, sistema, libreta, esperar):
    for intento in range(4):
        argumentos = dict(pedido["argumentos"])
        if pedido["nombre"] == "dar_pase":
            argumentos["clave"] = str(uuid.uuid4())
        try:
            return {"resultado": sistema.llamar(pedido["nombre"], argumentos)}
        except Exception:
            esperar(1)
    return {"error": "No se hizo."}
```

## Qué hay que hacer

### 1. Mostrar las fallas

Cada función tiene **más de una** falla. Para cada función mostrá **dos fallas distintas**. De cada una escribí:

- la llamada, con sus datos;
- qué devuelve o qué deja hecho la función recibida;
- qué corresponde, según lo decidido.

Son ocho en total. Dos llamadas que caen por el mismo motivo cuentan como una. Escribí lo que corresponde **antes** de correr.

### 2. Qué se manda y qué se permite

Escribí `elegir_notas` y `permitido` de manera que cumplan lo decidido con cualquier dato, no solo con los de tus ocho llamadas.

### 3. Qué espera un sí y qué se repite

- **a.** Para cada una de las cinco herramientas: ¿sigue sin preguntar o espera? ¿Por qué?
- **b.** Para cada una, después de un timeout: ¿se repite, se repite con la misma clave o se deriva? ¿Por qué?
- **c.** Escribí `puede_seguir` y `hacer`.

`hacer` devuelve `{"resultado": ...}` con lo que contestó la herramienta, `{"error": "..."}` si la rechazó o `{"derivar": "..."}` si sigue una persona. El texto de `derivar` dice si se sabe que no se hizo o si no se sabe.

### 4. Lo que tu programa no puede saber

Contestá en dos o tres frases cada una:

- **a.** `mandar_mensaje` terminó en timeout. Escribí lo que le dirías a la persona de la oficina.
- **b.** El programa gastó el sí, y se cortó la luz antes o después de mandar el mensaje: no se sabe cuál. Al volver, la confirmación figura usada. ¿Qué demuestra eso? ¿Qué hacés?
- **c.** Alguien propone no guardar nada: «que la clave de `dar_pase` sea el número de paseo, `"52"`, y listo». ¿Qué pedido bueno deja de andar?

## Qué entregás

Un solo texto con las cuatro partes numeradas. Pegá enteras tus cuatro funciones, con las listas y las tablas que usen. Tienen que conservar sus nombres y sus parámetros. Lo demás lo podés escribir como quieras.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las fallas, cuatro funciones que cumplen y pruebas para correr con las tuyas.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Dice qué hace falta para que cada objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una falla:** corré tu llamada con la función recibida y mirá si da lo que dijiste.
   - **Una función tuya:** corré las pruebas que trae.
   - **Preguntar o seguir:** contestá las dos preguntas de la clase 7 con la tabla de herramientas.
   - **Un reintento:** contá los pases o los mensajes que quedan en `Sistema`. Probá también el corte de luz: la misma `libreta`, la misma `corrida` y el mismo `paso`.
   - **Lo que no se sabe:** buscá si alguna frase tuya afirma algo que el programa no puede saber.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan el 1, con seis fallas, el 2 y, del 3, solo el punto 3a y `puede_seguir`.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado, porque trae los resultados adentro, y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje, sin datos personales.<!-- con-niveles  En la esencial van las seis fallas, las tres funciones y el punto 3a.-->
- **Por cada objetivo contesta** «logrado» o «todavía no», con un dato concreto de tu trabajo.<!-- con-niveles  En la esencial, el 4 va como «no corresponde».--> Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede decir que corrió algo que no corrió, inventar un requisito o dar por logrado algo que no está. No le creas sin mirar:

- **Si dice que una función falla,** pedile la llamada exacta y correla. Vale lo que muestra Python.
- **Si dice que algo tendría que preguntar o seguir,** pedile las dos preguntas de la clase 7 y contestalas con la tabla de herramientas.
- **Si dice que un reintento duplica,** contá vos los pases o los mensajes que quedan en `Sistema`.
- **Si dice «logrado» en la parte 3,** probá vos el corte de luz: la misma `libreta`, la misma `corrida` y el mismo `paso`.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No encontrás una falla en las notas.** Tomá las condiciones de a una y armá una lista que rompa solo esa. Volvé a la [lectura 3 de la clase 5](../../clases/05-memoria/lectura-3.md).
- **`permitido` te parece bien.** Probá una herramienta que nadie nombró. Volvé a la [lectura 3 de la clase 6](../../clases/06-permisos/lectura-3.md).
- **No sabés qué compara la confirmación.** Hacé las cinco preguntas de la [lectura 2 de la clase 7](../../clases/07-confirmar-una-accion/lectura-2.md).
- **No sabés si se puede repetir.** Seguí las preguntas de la [lectura 2 de la clase 8](../../clases/08-errores-y-reintentos/lectura-2.md).
- **Después del corte quedan dos pases.** Mirá cuándo se guarda la clave. Volvé a la [lectura 3 de la clase 8](../../clases/08-errores-y-reintentos/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso y los programas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
