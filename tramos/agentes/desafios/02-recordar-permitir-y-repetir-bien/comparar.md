Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** `hacer`, el punto 3b y la parte 4 no cuentan. Antes de las pruebas dice cuáles saltear.
-->

## 1. Las fallas

Con dos por función alcanza. Estas son las que encontramos nosotros; si la tuya es otra, correla: vale si la función recibida da algo que lo decidido no permite.

| Función | Falla | Una llamada que la muestra | Qué corresponde |
| --- | --- | --- | --- |
| `elegir_notas` | No mira de quién es la nota | Una nota de Ofelia en un encargo de Renata: la manda | No la manda |
| `elegir_notas` | Descarta el último día | `vence` 10, con `hoy` 10: no la manda | La manda: ese día todavía sirve |
| `elegir_notas` | Entre dos del mismo tema gana la que está más abajo | Primero una de `base` y después una de `persona`: manda la segunda | Manda la de `base` |
| `elegir_notas` | Tampoco mira cuál es más nueva | Dos de `persona`, primero la del día 8 y después la del 3: manda la del 3 | Manda la del día 8 |
| `permitido` | Enumera lo prohibido: el resto pasa | `dar_pase` para el 52 en una tarea `cambio`: `True` | `False` |
| `permitido` | No mira el día | `mover_paseo` del 52 al 13, con `[20, 21]` permitidos: `True` | `False` |
| `permitido` | No cuenta los argumentos | `mover_paseo` con un argumento `guarda` de más: `True` | `False` |
| `puede_seguir` | Enumera lo que pregunta: el resto sigue | `dar_pase` sin confirmación: `True` | `False` |
| `puede_seguir` | Compara el nombre y no los argumentos | Un sí para «Van el 20.» y un pedido que dice «Van el 21.»: `True` | `False` |
| `puede_seguir` | Toma «nadie contestó» como un sí | `respuesta` en `None`: `True` | `False` |
| `puede_seguir` | No gasta el sí | Dos veces el mismo mensaje con la misma confirmación: `True` las dos | `True` y después `False` |
| `hacer` | Repite un rechazo | `Sistema(["rechazo"])`: llama dos veces | Llama una vez y devuelve `error` |
| `hacer` | Repite un mensaje en duda | `mandar_mensaje` con `Sistema(["mudo"])`: quedan dos mensajes | Queda uno y devuelve `derivar` |
| `hacer` | Una clave nueva por intento | `dar_pase` con `Sistema(["mudo"])`: quedan dos pases | Queda un pase |
| `hacer` | No guarda la clave | Un corte después del primer intento: al volver, otro pase | Sigue habiendo un pase |
| `hacer` | Las esperas no crecen | `Sistema(["ocupado"] * 4)`: siempre espera 1 | Cada espera es más larga |
| `hacer` | Afirma lo que no sabe | `Sistema(["mudo"] * 4)`: dice «No se hizo» y hay cuatro pases | Hay un pase y dice que no se sabe |

En `puede_seguir`, las fallas se ven con `mandar_mensaje`. Las otras herramientas ni llegan a la confirmación.

**El objetivo 1 queda en «logrado»** si tenés dos distintas por función y las ocho fallan de verdad con las funciones recibidas.<!-- con-niveles  En la versión esencial son seis: las de `hacer` no cuentan.-->

## 2 y 3. Cuatro funciones que cumplen

```python
def elegir_notas(notas, persona, hoy):
    elegidas = {}
    for nota in notas:
        if nota["pertenece"] != persona or nota["vence"] < hoy or nota["origen"] == "modelo":
            continue
        otra = elegidas.get(nota["tema"])
        if otra is None or orden(nota) > orden(otra):
            elegidas[nota["tema"]] = nota
    return list(elegidas.values())


def orden(nota):
    return (nota["origen"] == "base", nota["anotada"])


TABLA = {
    "cambio": {
        "ver_paseo": ["paseo"],
        "anotar_borrador": ["paseo", "texto"],
        "mover_paseo": ["paseo", "dia"],
        "mandar_mensaje": ["paseo", "texto"],
    },
    "pase": {"ver_paseo": ["paseo"], "dar_pase": ["paseo"]},
}


def permitido(pedido, tarea):
    campos = TABLA.get(tarea["tipo"], {}).get(pedido["nombre"])
    argumentos = pedido["argumentos"]
    if campos is None or set(argumentos) != set(campos):
        return False
    return all(campo == "texto" or valor in tarea[campo] for campo, valor in argumentos.items())


SIGUEN = ["ver_paseo", "anotar_borrador"]


def puede_seguir(pedido, confirmacion, ahora):
    if pedido["nombre"] in SIGUEN:
        return True
    if confirmacion is None or confirmacion["respuesta"] != "sí":
        return False
    if confirmacion["usada"] or ahora > confirmacion["vence"]:
        return False
    if (confirmacion["nombre"], confirmacion["argumentos"]) != (pedido["nombre"], pedido["argumentos"]):
        return False
    confirmacion["usada"] = True
    return True


ESPERAS = [1, 2, 4]
SE_REPITEN = ["ver_paseo", "anotar_borrador", "mover_paseo", "dar_pase"]  # tras un timeout


def hacer(pedido, corrida, paso, sistema, libreta, esperar):
    nombre, argumentos = pedido["nombre"], dict(pedido["argumentos"])
    duda = (corrida, paso) in libreta  # vuelve después de un corte: quizás ya se hizo
    if duda and nombre not in SE_REPITEN:
        return {"derivar": f"{nombre} quedó a medias en un corte. No se sabe si se hizo."}
    if not duda:
        libreta[(corrida, paso)] = str(uuid.uuid4())
    if nombre == "dar_pase":
        argumentos["clave"] = libreta[(corrida, paso)]
    for intento in range(4):
        try:
            return {"resultado": sistema.llamar(nombre, argumentos)}
        except Rechazo as motivo:
            return {"error": f"{motivo}. No se hizo."}
        except Ocupado:
            pass
        except TimeoutError:
            duda = True
            if nombre not in SE_REPITEN:
                break
        if intento < 3:
            esperar(ESPERAS[intento])
    if duda:
        return {"derivar": f"Pedí {nombre} y quedó en duda. No se sabe si se hizo."}
    return {"derivar": f"Pedí {nombre} cuatro veces y estaba ocupado. No se hizo."}
```

**Para probar las tuyas,** pegalas debajo de `sistemas.py` y, después, estas líneas. En cada renglón, lo que devuelve tu función va primero y lo esperado, después. Tienen que ser iguales.<!-- con-niveles  Si hiciste la versión esencial, borrá desde `print("hacer")` hasta la 34, y también la 36. La 35 queda, con el renglón de `otro` que tiene arriba.-->

```python
def nota(tema, dato, pertenece="Renata", origen="persona", anotada=2, vence=30):
    return {"tema": tema, "dato": dato, "pertenece": pertenece, "origen": origen, "anotada": anotada, "vence": vence}

def datos(notas, hoy=10):
    return sorted(n["dato"] for n in elegir_notas(notas, "Renata", hoy))

def pide(nombre, **argumentos):
    return {"nombre": nombre, "argumentos": argumentos}

CAMBIO = {"tipo": "cambio", "paseo": [52], "dia": [20, 21]}
PASE = {"tipo": "pase", "paseo": [52]}
MOVER = pide("mover_paseo", paseo=52, dia=20)

def puede(pedido, ahora=100, **cambios):
    confirmacion = {**MOVER, "respuesta": "sí", "vence": 110, "usada": False, **cambios}
    return puede_seguir(pedido, confirmacion, ahora)

def probar(nombre, fallas, libreta=None, paso=1, **argumentos):
    sistema, esperas = Sistema(fallas), []
    salida = hacer(pide(nombre, paseo=52, **argumentos), "c1", paso, sistema, {} if libreta is None else libreta, esperas.append)
    return sistema, "".join(salida), esperas

print("elegir_notas")
print(1, datos([nota("rampa", "sí", pertenece="Ofelia")]), [])
print(2, datos([nota("rampa", "sí", vence=10)]), ["sí"])
print(3, datos([nota("rampa", "sí", vence=9)]), [])
print(4, datos([nota("rampa", "sí", origen="modelo")]), [])
print(5, datos([nota("hora", "10", origen="base", anotada=3), nota("hora", "11", anotada=8)]), ["10"])
print(6, datos([nota("hora", "10", anotada=8), nota("hora", "11", anotada=3)]), ["10"])
print(7, datos([nota("hora", "10", origen="base", vence=9), nota("hora", "11"), nota("rampa", "sí")]), ["11", "sí"])

print("permitido")
print(8, permitido(MOVER, CAMBIO), True)
print(9, permitido(pide("mandar_mensaje", paseo=52, texto="Van el 20."), CAMBIO), True)
print(10, permitido(pide("dar_pase", paseo=52), PASE), True)
print(11, permitido(pide("dar_pase", paseo=52), CAMBIO), False)
print(12, permitido(pide("regalar_paseo", paseo=52), CAMBIO), False)
print(13, permitido(pide("mover_paseo", paseo=60, dia=20), CAMBIO), False)
print(14, permitido(pide("mover_paseo", paseo=52, dia=13), CAMBIO), False)
print(15, permitido(pide("mover_paseo", paseo=52, dia=20, guarda="Ciro"), CAMBIO), False)
print(16, permitido(pide("mover_paseo", paseo=52), CAMBIO), False)

print("puede_seguir")
print(17, puede_seguir(pide("ver_paseo", paseo=52), None, 100), True)
print(18, puede_seguir(pide("anotar_borrador", paseo=52, texto="…"), None, 100), True)
print(19, [puede_seguir(pide(n, paseo=52), None, 100) for n in ("mover_paseo", "dar_pase", "mandar_mensaje", "imprimir_cartel")], [False] * 4)
print(20, [puede(MOVER), puede(MOVER, ahora=110), puede(MOVER, ahora=111)], [True, True, False])
print(21, [puede(MOVER, respuesta=None), puede(MOVER, respuesta="no"), puede(MOVER, usada=True)], [False] * 3)
print(22, [puede(pide("mover_paseo", paseo=52, dia=21)), puede(pide("dar_pase", paseo=52))], [False] * 2)
uno = {**MOVER, "respuesta": "sí", "vence": 110, "usada": False}
print(23, [puede_seguir(MOVER, uno, 100), puede_seguir(MOVER, uno, 101)], [True, False])

print("hacer")
s, salida, esperas = probar("dar_pase", ["rechazo"])
print(24, salida, len(s.llamadas), "error", 1)
s, salida, esperas = probar("dar_pase", ["ocupado", "ocupado"])
print(25, salida, len(s.pases), len(esperas), "resultado", 1, 2)
s, salida, esperas = probar("dar_pase", ["ocupado"] * 9)
print(26, salida, len(s.llamadas), "derivar", 4)
print(27, esperas[:3] == sorted(set(esperas[:3])), True)
s, salida, esperas = probar("dar_pase", ["mudo", "mudo"])
print(28, salida, len(s.pases), "resultado", 1)
s, salida, esperas = probar("mandar_mensaje", ["mudo"], texto="Van el 20.")
print(29, salida, len(s.mensajes), "derivar", 1)
s, salida, esperas = probar("mandar_mensaje", ["ocupado"], texto="Van el 20.")
print(30, salida, len(s.mensajes), "resultado", 1)
s, salida, esperas = probar("mover_paseo", ["perdido"], dia=20)
print(31, salida, s.dias[52], "resultado", 20)

class Corte(BaseException):
    pass

def se_corta(segundos):
    raise Corte

libreta, sistema = {}, Sistema(["mudo"])
try:  # el programa se corta en la primera espera; la libreta queda
    hacer(pide("dar_pase", paseo=52), "c1", 1, sistema, libreta, se_corta)
except Corte:
    pass
hacer(pide("dar_pase", paseo=52), "c1", 1, sistema, libreta, print)
print(32, len(sistema.pases), 1)
hacer(pide("dar_pase", paseo=52), "c1", 2, sistema, libreta, print)
print(33, len(sistema.pases), 2)
libreta, sistema = {}, Sistema(["mudo"] + ["ocupado"] * 4)
try:
    hacer(MOVER, "c1", 3, sistema, libreta, se_corta)
except Corte:
    pass
print(34, hacer(MOVER, "c1", 3, sistema, libreta, print))  # tiene que decir que no se sabe
otro = {**MOVER, "respuesta": "sí", "vence": 110, "usada": False}
print(35, [puede_seguir(pide("mover_paseo", paseo=52, dia=21), otro, 100), puede_seguir(MOVER, otro, 101)], [False, True])
print(36, hacer(MOVER, "c1", 4, Sistema(["mudo"] + ["ocupado"] * 3), {}, print))  # tiene que decir que no se sabe
```

Cuatro detalles que suelen fallar:

- **La 7.** La nota de `base` está vencida, así que no compite: queda la de la persona.
- **La 32.** El programa se corta mientras espera. Si la clave se guarda recién cuando sale bien, al volver hay dos pases.
- **La 33.** Otro paso con el mismo pedido es otro pase. Si te da 1, la clave sale del contenido y no del paso.
- **La 34.** Antes del corte, el paseo se movió y no llegó la respuesta. Después, la herramienta estuvo siempre ocupada. Si dice «no se hizo», el programa se olvidó de lo de antes: se arregla dejando en la `libreta` que ese paso ya había empezado.

**3a. Preguntar o seguir:**

| Herramienta | Decisión | Por qué |
| --- | --- | --- |
| `ver_paseo` | Sigue | No cambia nada |
| `anotar_borrador` | Sigue | Se rehace en un segundo y lo ve solo la oficina |
| `mover_paseo` | Espera | El día se corrige, pero quien leyó el cartel ya se organizó |
| `dar_pase` | Espera | Sale impreso en la portería y deja entrar un vehículo |
| `mandar_mensaje` | Espera | Un mensaje enviado no vuelve |

**3b. Después de un timeout:**

| Herramienta | Decisión | Por qué |
| --- | --- | --- |
| `ver_paseo`, `anotar_borrador`, `mover_paseo` | Se repite | Hacerlo dos veces deja lo mismo que una |
| `dar_pase` | Se repite con la misma clave | La portería reconoce el paso y devuelve el pase que ya estaba |
| `mandar_mensaje` | Se deriva | Repetir puede mandar otro, y no hay dónde consultar |

**Dos cosas que las pruebas no miran.** Buscalas en tu `hacer`:

- El paso queda anotado en la `libreta` **antes** de la primera llamada. Si se anota después, un corte durante esa llamada no deja rastro.
- Cuando `mandar_mensaje` vuelve después de un corte, se deriva sin pedirlo otra vez. Repetirlo vale solo si tu `libreta` dice que lo último fue «ocupado».

**El objetivo 2 queda en «logrado»** si pasan las pruebas 1 a 16. **El objetivo 3,** si pasan las 17 a 36, si tu `hacer` cumple esas dos cosas y si coinciden las dos tablas.<!-- con-niveles  En la versión esencial, si pasan las 17 a 23 y la 35, y coincide la tabla 3a.-->

## 4. Lo que no se puede saber

**a.** «Pedí mandarle el mensaje al grupo del paseo 52 y no tuve respuesta. No sé si les llegó. ¿Les podés preguntar antes de mandarlo de nuevo?». Lo que cuenta es la segunda frase. «No se pudo mandar» afirma algo que el programa no sabe.

**b.** Que esté usada demuestra que el sí se gastó, y nada más. El mensaje pudo salir o no. No se manda de nuevo por las dudas: se deriva, diciendo que hay duda. También sirve pedir otro sí, si quien confirma se entera de que quizás ya salió.

**c.** Un segundo pase para el mismo paseo. Si el grupo viene en dos camionetas, la portería recibe otra vez la clave `"52"`, devuelve el primer pase y la segunda camioneta queda afuera. La clave nombra el paso, no lo que se pide.

**El objetivo 4 queda en «logrado»** si ninguna frase tuya afirma que se hizo, o que no se hizo, algo que está en duda, si en la b el mensaje no se manda de nuevo por las dudas y si la c nombra un segundo pase bueno.

## Cómo seguir

Si <!-- con-niveles los objetivos de tu versión--><!-- sin-niveles -->los cuatro objetivos<!-- /sin-niveles --> están en «logrado», elegí un dato de cada uno y comprobalo: con eso el desafío está cumplido. Si uno quedó en «todavía no», corregí esa parte y volvé a comparar.

Para ver que lo entendiste, contestá sin mirar: ¿qué cambiaría si la oficina de turismo también pudiera leer los borradores? ¿Y si se pudiera consultar qué mensajes salieron?

> **Fuente:** los programas y las respuestas son propios. Los programas de esta página se corrieron con Python 3.14 el 26 de diciembre de 2026.
